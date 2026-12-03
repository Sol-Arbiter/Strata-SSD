// Placement seam for the prefill staging threads; no model/runtime allocation.
#pragma once
#include "strata/platform/aux_cpus.hpp"
#include <cstdlib>
#include <cstdio>
namespace strata::prefill {
inline bool place_stager_thread(bool off_host) {
    static const bool keep = [] { const char* v=std::getenv("STRATA_AUX_STAGER");return v && std::atoi(v)==0; }();
    if (keep) {
        strata::aux_cpus::note_owned_thread();
        return false;
    }
    // Matrix-only explicit staging mask. The original process affinity bounds it.
    if (!strata::aux_cpus::enabled()) {
        const char* spec = std::getenv("STRATA_STAGER_CPUS");
        if (spec && *spec) {
            std::vector<int> cpus;
            if (!strata::aux_cpus::parse_cpu_list(spec, cpus) || !strata::aux_cpus::place_current_thread_on(cpus)) {
                std::fprintf(stderr, "strata: could not apply requested staging CPU mask %s\n", spec);
                return false;
            }
            return true;
        }
    }
    // An explicit auxiliary policy retains precedence. Off by default; changes only this caller.
    if (off_host && !strata::aux_cpus::enabled()) return strata::aux_cpus::place_off_host();
    strata::aux_cpus::pin_current_thread();
    return false;
}
}
