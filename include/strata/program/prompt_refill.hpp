// Local opt-in direct refill for native experts lent to prompt scratch.
// Own all staging buffers until their uploads land; never retain a process-static device pool.
#pragma once

#include "strata/core/expert_cache.hpp"
#include "strata/core/on_device.hpp"
#include "strata/kernels/cpu/expert_layout.hpp"
#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cstdio>
#include <cstring>
#include <thread>
#include <vector>

namespace strata::program {

// Returns false after a read/copy failure. If staging allocation fails before any copy, return true with
// completed empty: the caller uses upstream's ordinary refill. The caller publishes ownership only on success.
inline bool refill_direct(core::ExpertSource& src, core::ExpertCache& cache, int device, int64_t n_expert,
                          const std::vector<std::pair<int32_t, int32_t>>& lent,
                          std::vector<int32_t>& completed, bool verify, std::string& err) {
    constexpr int threads = 4, halves = 2, run = 4;
    const core::OnDevice on(device);
    const auto& layout = kernels::cpu::expert_layout();
    std::vector<std::pair<int32_t, int32_t>> bulk;
    for (const auto& pair : lent)
        if (src.transient(pair.first / n_expert, pair.first % n_expert)) bulk.push_back(pair);
    if (bulk.empty()) return true;
    std::sort(bulk.begin(), bulk.end());
    // Allocate result storage before starting transfers, so allocation failure cannot strand an upload.
    completed.clear();
    completed.reserve(bulk.size());
    struct Buffers {
        uint8_t* data[threads][halves][run] = {};
        cudaStream_t streams[threads] = {};
        cudaEvent_t events[threads][halves] = {};
        std::array<std::thread, threads> workers;
        ~Buffers() {
            for (auto& w : workers) if (w.joinable()) w.join();
            for (int t = 0; t < threads; ++t) {
                // Also drain partial uploads on any failure, before their pinned source storage is freed.
                if (streams[t]) cudaStreamSynchronize(streams[t]);
                for (int h = 0; h < halves; ++h) {
                    if (events[t][h]) cudaEventDestroy(events[t][h]);
                    for (auto* p : data[t][h]) if (p) cudaFreeHost(p);
                }
                if (streams[t]) cudaStreamDestroy(streams[t]);
            }
        }
    } buffers;
    const auto start = std::chrono::steady_clock::now();
    const size_t max_blob = (size_t) layout.max_blob;
    bool allocated = true;
    for (int t = 0; t < threads && allocated; ++t) {
        allocated = cudaStreamCreateWithFlags(&buffers.streams[t], cudaStreamNonBlocking) == cudaSuccess;
        for (int h = 0; h < halves && allocated; ++h) {
            allocated = cudaEventCreateWithFlags(&buffers.events[t][h], cudaEventDisableTiming) == cudaSuccess;
            for (int k = 0; k < run && allocated; ++k)
                allocated = cudaHostAlloc((void**) &buffers.data[t][h][k], max_blob, cudaHostAllocDefault) == cudaSuccess;
        }
    }
    if (!allocated) {
        (void) cudaGetLastError();
        std::fprintf(stderr, "strata: direct prompt refill staging unavailable; using ordinary refill\n");
        return true;
    }
    std::atomic<size_t> next{0};
    std::atomic<bool> failed{false};
    std::atomic<uint64_t> bytes{0};
    auto work = [&](int t) {
        const core::OnDevice on_thread(device);
        bool in_flight[halves] = {};
        int h = 0;
        try {
            for (;;) {
                const size_t first = next.fetch_add(run);
                if (first >= bulk.size() || failed.load()) break;
                const size_t last = std::min(bulk.size(), first + run);
                if (in_flight[h] && cudaEventSynchronize(buffers.events[t][h]) != cudaSuccess) {
                    failed = true; break;
                }
                int32_t layers[run], experts[run];
                uint8_t* dst[run];
                for (size_t r = first; r < last; ++r) {
                    layers[r - first] = (int32_t) (bulk[r].first / n_expert);
                    experts[r - first] = (int32_t) (bulk[r].first % n_expert);
                    dst[r - first] = buffers.data[t][h][r - first];
                }
                if (!src.copy_blobs(layers, experts, dst, last - first)) { failed = true; break; }
                for (size_t r = first; r < last; ++r) {
                    const size_t nb = (size_t) layout.blob_bytes(layers[r - first]);
                    uint8_t* slot = cache.device_slot(bulk[r].second);
                    if (!slot || nb > max_blob || cudaMemcpyAsync(slot, dst[r - first], nb, cudaMemcpyHostToDevice,
                                                                 buffers.streams[t]) != cudaSuccess) { failed = true; break; }
                    bytes.fetch_add(nb, std::memory_order_relaxed);
                }
                if (cudaEventRecord(buffers.events[t][h], buffers.streams[t]) != cudaSuccess) { failed = true; break; }
                in_flight[h] = true;
                if (verify) {
                    if (cudaEventSynchronize(buffers.events[t][h]) != cudaSuccess) { failed = true; break; }
                    for (size_t r = first; r < last && !failed.load(); ++r) {
                        const size_t nb = (size_t) layout.blob_bytes(layers[r - first]);
                        std::vector<uint8_t> actual(nb);
                        if (cudaMemcpy(actual.data(), cache.device_slot(bulk[r].second), nb, cudaMemcpyDeviceToHost) != cudaSuccess ||
                            std::memcmp(actual.data(), dst[r - first], nb) != 0) failed = true;
                    }
                }
                h ^= 1;
            }
        } catch (...) { failed = true; }
        if (cudaStreamSynchronize(buffers.streams[t]) != cudaSuccess) failed = true;
    };
    try {
        for (int t = 0; t < threads; ++t) buffers.workers[t] = std::thread(work, t);
    } catch (...) { failed = true; }
    for (auto& w : buffers.workers) if (w.joinable()) w.join();
    if (failed.load()) { err = "direct prompt refill could not read, upload or verify a lent expert slot"; return false; }
    // The source is our owned pinned copy, not a borrowed blob_stable page: no source note_async_read lease is needed.
    for (const auto& pair : bulk) completed.push_back(pair.first);
    std::fprintf(stderr, "strata: direct prompt refill: %zu slots, %llu bytes, %.1f ms%s\n", bulk.size(),
                 (unsigned long long) bytes.load(), std::chrono::duration<double, std::milli>(
                     std::chrono::steady_clock::now() - start).count(), verify ? ", full slot bytes verified" : "");
    return true;
}
}  // namespace strata::program
