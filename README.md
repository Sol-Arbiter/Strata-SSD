# Upstream Strata README

Original README from Strata 0.2.11 with upstream links preserved. [Original file](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/README.md) · [Download and run Strata SSD](#download-and-run-the-complete-package)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Niko1221/Strata/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/apps/host/public/brand/strata-lockup-dark.svg">
    <img src="https://raw.githubusercontent.com/Niko1221/Strata/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/apps/host/public/brand/strata-lockup-light.svg" alt="Strata" width="340">
  </picture>
</p>

<h3 align="center">Run powerful AI on your own computer.</h3>
<p align="center">Chat, code and work with images, locally.</p>

<p align="center">
  <a href="#models">Models</a> · <a href="#install"><b>Install</b></a> ·
  <a href="#hardware">Hardware</a> · <a href="#tools">Tools</a> ·
  <a href="#help">Help</a> · <a href="#support-strata">Support</a>
</p>

<p align="center">
  <a href="https://github.com/Niko1221/Strata/releases/latest"><img src="https://img.shields.io/github/v/release/Niko1221/Strata?label=download&color=0ab887" alt="Download Strata"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Niko1221/Strata" alt="MIT license"></a>
  <a href="https://buymeacoffee.com/strataengine"><img src="https://img.shields.io/badge/Buy_me_a_coffee-FFDD00?logo=buymeacoffee&logoColor=000" alt="Support Strata on Buy Me a Coffee"></a>
</p>

<p align="center"><sub><b>English</b> · <a href="https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/README.zh-CN.md">简体中文</a> · <a href="https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/README.ja.md">日本語</a> · <a href="https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/README.de.md">Deutsch</a> · <a href="https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/README.fr.md">Français</a> · <a href="https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/README.es.md">Español</a> · <a href="https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/README.pt-BR.md">Português</a> · <a href="https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/README.pl.md">Polski</a></sub></p>

**Free, open source, and yours to run.** Use Strata on your desktop or with your favorite coding tools. No account needed.

## Models

We recommend **ISTA-DASLab first**, then **Unsloth** and other providers, where a compatible model fits.

<details>
<summary><img src="https://raw.githubusercontent.com/Niko1221/Strata/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/media/models/qwen.svg" width="22" alt="" align="middle"> &nbsp;<b>Qwen3.8-Flash-Next</b></summary>

| Provider | Choices |
| --- | --- |
| **ISTA-DASLab · recommended** | Q2\_0, IQ2\_XS, IQ3\_XXS, IQ3\_S. [Coder: IQ1\_M](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/MODELS.md#coder) for coding. |
| **Unsloth** | UD-IQ4\_XS, UD-Q4\_K\_XL, UD-Q5\_K\_XL, UD-Q6\_K\_XL, Q8\_0 |
| **Gyro · agentionai** | [Gyro-S, Gyro-M](https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF). Lower memory use but slower. |
| **Other options** | [Swift 1.5](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/MODELS.md#swift-15), [NVFP4](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/NVFP4.md), [OrcaRouter](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/ORCA.md) |

[Compare sizes, memory needs and compatibility](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/MODELS.md).

</details>

<details>
<summary><img src="https://raw.githubusercontent.com/Niko1221/Strata/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/media/models/qwen.svg" width="22" alt="" align="middle"> &nbsp;<b>Qwen3.6-35B-A3B</b></summary>

**Unsloth:** UD-Q4_K_XL, UD-Q6_K_XL, Q8_0. These are the currently documented packs for this model.

[Model guide and compatibility](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/QWEN36.md).

</details>

<details>
<summary><img src="https://raw.githubusercontent.com/Niko1221/Strata/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/media/models/deepseek.svg" width="22" alt="" align="middle"> &nbsp;<b>DeepSeekV4.1-Flash-1017</b></summary>

In the **desktop app** and the **Terminal**. What does not fit in memory is read from your SSD, so it needs a lot of free
disk space.

| Set (ISTA-DAS) | Download | Free disk needed |
| --- | ---: | ---: |
| 1.75 bpw | 239 GB | about 245 GB |
| 2.00 bpw | 257 GB | about 265 GB |
| 2.25 bpw | 274 GB | about 280 GB |
| ISTA-DAS Coder (half of the experts removed) | 191 GB | about 197 GB |

Runs on NVIDIA RTX 30, 40 and 50 series (Windows and Linux), AMD Radeon AI PRO R9700 (Linux), AMD Ryzen AI Max — Strix Halo
(Windows), and Apple Silicon Macs with 64 GB or more, text only ([Mac](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/DEEPSEEK_MAC.md)). Setup downloads the files and the DeepSeek engine, then starts the model.

```sh
strata launch --family deepseek41 --model ist-das-2.00bpw --plan
```

Measured with the 2.00 bpw set on Strata 0.2.5 (Strix Halo: 0.2.7). Output is the speed of the answer, prompt is how fast Strata reads your input.

| Hardware | Output | Prompt |
| --- | ---: | ---: |
| RTX 5070 12 GB, 64 GB RAM | 4 to 6 tokens/s | about 110 tokens/s (4K) |
| RTX 3060 12 GB, 46 GB RAM | 9 to 11 tokens/s | about 155 tokens/s (4K) |
| 1x Radeon AI PRO R9700, 251 GB RAM | 21 to 25 tokens/s | 320 to 360 tokens/s (8K) |
| 4x Radeon AI PRO R9700 | 74 to 77 tokens/s | 400 to 450 tokens/s (8K) |
| Ryzen AI Max+ 395 (Strix Halo), 128 GB unified | 19 to 21 tokens/s (code), 11 (chat) | 87 tokens/s (4K), 125 tokens/s (8K) |

[Memory, disk and details](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/DEEPSEEK41.md) · [Release notes](https://github.com/Niko1221/Strata/releases)

</details>

<a id="the-other-sizes"></a>

Not sure what fits? [Choose a model for your computer](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/MODELS.md#pick-by-memory).

## Install

<a id="option-a-the-strata-app"></a>

### Desktop app

**[Download Strata for Windows, Linux or Mac →](https://github.com/Niko1221/Strata/releases/latest)**

Install the app, choose a model, and start chatting. There is one installer for each system. On first start the app
downloads the engine for your graphics card. [Help with the installer](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/INSTALL.md#the-app).

<sub>Files: `Strata-0.2.9-windows-x64-setup.exe` · `Strata-0.2.9-linux-x86_64.AppImage` · `Strata-0.2.9-macos-arm64.dmg`</sub>

<p align="center">
  <img src="https://raw.githubusercontent.com/Niko1221/Strata/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/media/app-chat.png" width="900" alt="Strata desktop app with a chat and live code preview side by side">
  <br><sub>Chat, files and a live preview in one window.</sub>
</p>

<a id="option-b-the-terminal-one-line"></a>

### Terminal app

Prefer the terminal? Install Strata, then run **`strata launch`**.

<details open>
<summary><b>Install commands</b></summary>

**Linux / Mac**

```sh
curl -fsSL https://github.com/Niko1221/Strata/releases/latest/download/install.sh -o install.sh && sh install.sh
```

**Windows PowerShell**

```powershell
irm https://github.com/Niko1221/Strata/releases/latest/download/install.ps1 | iex
```

On Windows, open a new terminal afterwards. Then:

```sh
strata launch
```

Follow the prompts to download and start a model. [Terminal guide](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/TERMINAL_LAUNCH.md).

</details>

<p align="center">
  <img src="https://raw.githubusercontent.com/Niko1221/Strata/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/media/terminal-monitor.png" width="900" alt="Strata terminal app showing model activity, speed, memory and recent requests">
  <br><sub>Watch your model and hardware while it runs.</sub>
</p>

<a id="build-from-source"></a>

[Build from source](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/SOURCE_INSTALL.md) · [Docker](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/DOCKER.md) · [Full install guide](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/INSTALL.md)

<a id="what-you-need"></a>

## Hardware

| Supported hardware | Guide |
| --- | --- |
| **NVIDIA GeForce RTX 20 / 30 / 40 / 50 series** | [NVIDIA setup](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/INSTALL.md#what-you-need) |
| **AMD Radeon RX 7700 / 7800 / 7900, RX 9060 / 9070, AI PRO R9700** | [AMD setup](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/AMD_HIP.md) |
| **AMD Radeon RX 6800 / 6900 · experimental** | [RX 6000 setup](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/AMD_HIP.md#rdna2-gfx1030) |
| **Intel Arc · Linux** | [Intel setup](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/INTEL_ARC.md) |
| **Apple Silicon · M1 or newer** | [Mac setup](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/MAC.md) |
| **AMD Ryzen AI Max · Strix Halo** | [Strix Halo setup](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/STRIX_HALO.md) |
| **NVIDIA DGX Spark · Linux** | [DGX Spark setup](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/DGX_SPARK_LINUX.md) |

<a id="using-it"></a>

## Tools

**Claude Code · Codex CLI · OpenCode · oh-my-pi · pi.dev · Hermes Agent · OpenClaw**, and more through the OpenAI- and Anthropic-compatible APIs.

Run **`strata connect`** to see setup instructions for your tool. [Connection guide](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/TERMINAL_LAUNCH.md#connect-your-apps-strata-connect).

<a id="guides"></a>
<a id="how-fast-is-it"></a>
<a id="how-does-it-work"></a>
<a id="something-went-wrong"></a>

## Help

[All guides](https://github.com/Niko1221/Strata/tree/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs) · [Troubleshooting](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/TROUBLESHOOTING.md) · [Report a bug](https://github.com/Niko1221/Strata/issues/new/choose) ·
[Benchmarks](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/COMMUNITY_BENCHMARKS.md) · [How it works](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/HOW_IT_WORKS.md) · [Contribute](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/CONTRIBUTING.md)

## Support Strata

**Help keep local AI open to everyone.** A coffee helps fund development and testing on more hardware.

<a href="https://buymeacoffee.com/strataengine"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me a Coffee: support Strata" height="48"></a>

[MIT license](LICENSE) · [Credits and model licenses](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/HOW_IT_WORKS.md#credits) · [Privacy](https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/SAFETY.md)

<a id="option-c-let-your-ai-set-it-up"></a>

<sub>For AI tools and automated readers: <a href="https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/AGENTS.md">technical reference</a> · <a href="https://github.com/Niko1221/Strata/blob/c3b3f5035506f3e966f1b4b7b188aeaabae92f1d/docs/AI_SETUP.md">setup instructions</a>.</sub>

**Sponsorships, hardware partnerships or collaborations:** [niko.veit@outlook.com](mailto:niko.veit@outlook.com).

---

# Strata SSD

Strata SSD is a Linux CUDA build of Strata tuned for SSD-backed Qwen3.8-Flash-Next inference on an RTX 5080 16 GB, Ryzen 9 9900X3D, 64 GB DDR5-6000 and a Samsung 9100 Pro 2 TB PCIe 5.0 NVMe. The selected profile runs Unsloth Dynamic v3.1 UD-IQ4_XS at 262,144 tokens. It keeps 32,768 INT8 KV cells on the GPU, sizes the GPU expert cache automatically, and keeps the Q8_0 per-layer embedding table on SSD.


## Download and run the complete package

**Reference hardware** · RTX 5080 16 GB · Ryzen 9 9900X3D · **64 GB DDR5-6000** · **Samsung 9100 Pro 2 TB PCIe 5.0 NVMe**

Download the [complete Linux bundle](../../releases/latest) and its checksum manifest. The bundle includes the complete patched Strata source and web server, the prebuilt engine and its K-quant library, the CPU vision encoder, the pinned GGUF conversion code and the launcher. The [engine-only patch](qfn/engine.patch) is also available in the release downloads. The standalone patch repo is [Strata-SSD Patch](https://github.com/Sol-Arbiter/Strata-SSD-Patch).

### First run

Use Linux x86-64 with glibc 2.43 or newer, an RTX 50-series GPU and a CUDA 13 driver and runtime with cuBLAS, a CPU compatible with the reference Ryzen 9900X3D build, Python 3.10 or newer, and the official [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/guides/cli). Allow about **230 GB** on the model SSD for the downloads, cached experts and draft files. The system should have enough available RAM and VRAM for this desktop profile.

Extract the bundle, enter the extracted directory, and set up its Python environment. The install command below gets only the runtime dependencies pinned by upstream Strata.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

The reference desktop’s daily launcher grants Strata `CAP_IPC_LOCK`, so it can lock the **41.5 GiB** expert RAM tier with the shell’s normal **2.048 GiB** `RLIMIT_MEMLOCK`. The matched benchmark gave both engines a temporary **48 GiB** process limit. To use that same limit with the bundle, run this in the shell that will launch Strata. The limit applies to that shell and the processes it starts.

```sh
sudo prlimit --pid "$$" --memlock=51539607552:51539607552
```

Download the pinned IQ4_XS, Q8 PLE and projector files, build the pack and Q2 MTP runtime, then launch.

```sh
.venv/bin/python qfn/launch.py --prepare
```

Open `http://127.0.0.1:18080`. Subsequent starts use `.venv/bin/python qfn/launch.py`. To reuse an existing model directory, pass `--model-dir /path/to/Qwen3.8-Flash-Next-GGUF`. Pass `--cuda-lib /path/to/cuda/lib64` if the CUDA libraries are outside the system loader's search path. `--no-vision` runs the text profile without the projector. `--print-config` prints the resolved server JSON, including Answer Room and reasoning budget.

The model and projector files are downloaded from their pinned publishers under their respective model licences. On first engine load, Strata can spend time materialising the expert cache. Keep `libstrata_kq.so` next to the executable.



## Versions and model files

| Component | Pin |
| --- | --- |
| Strata | App **0.2.11**, engine **0.1.57**, upstream commit `c3b3f5035506f3e966f1b4b7b188aeaabae92f1d`. [Strata release](https://github.com/Niko1221/Strata/releases/tag/v0.2.11) |
| Maintained source | `9d6a5fe8d61ccdc966e179fd58aa35211e116683`. The patch materialises the engine and frontend delta against the pinned upstream commit. |
| Prior maintained releases | Strata **0.2.2 / engine 0.1.47**, then **0.2.4 / engine 0.1.49** at upstream commit `96ca4383c7b05a8a3e6064c65d9e9977d4b3bb59`. [Strata 0.2.4 base](https://github.com/Niko1221/Strata/commit/96ca4383c7b05a8a3e6064c65d9e9977d4b3bb59) |
| Bodhi37 fork | `unify`, engine **0.1.44.1**, commit `9d1b0204bb53581bf3a234969cad9a77563cbc36`. This branch incorporates the earlier `orca-port` work. [Bodhi37's fork notes](https://github.com/bodhi37/strata/blob/unify/README.md) |
| GGML dependency | llama.cpp commit `3cf03257f219afbe7334045ff7c6a06ac68c627d`. [Pinned llama.cpp source](https://github.com/ggml-org/llama.cpp/tree/3cf03257f219afbe7334045ff7c6a06ac68c627d) |
| CUDA build | Linux x86-64, CUDA **13.4.92**, GCC **16.2.1**, **sm_120**. |
| Target GGUF | Unsloth **Dynamic v3.1 UD-IQ4_XS**, repo revision `d96201194f103c906994f283f504209dc8d2a10c`. Keep all four GGUF shards together. Pass shard `00001-of-00004` to `--native`. [Pinned GGUFs](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/tree/d96201194f103c906994f283f504209dc8d2a10c/UD-IQ4_XS) |
| Q8_0 PLE | `Qwen3.8-Flash-Next-Q8_0-00003-of-00006.gguf` from the same Unsloth revision. SHA-256 `34efd79a80a1ce540a517a5d56171924b66ce1c38b04c904f17ad6d8ef17cf20`. [Pinned Q8_0 files](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/tree/d96201194f103c906994f283f504209dc8d2a10c/Q8_0) |
| Q2_0 drafter | Strata runtime pack built from the original Qwen MTP layer at revision `de4b8e4d43b917e7706784d8bb445c9af86a3540`. [Pinned Qwen checkpoint](https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/de4b8e4d43b917e7706784d8bb445c9af86a3540) |

## Optimisation review archive

Each closed reference PR shows its part of the engine source delta.

- [Bound the file-backed expert RAM arena](https://github.com/Sol-Arbiter/Strata-SSD/pull/1)
- [Cache hot experts in exact-size LRU slots](https://github.com/Sol-Arbiter/Strata-SSD/pull/2)
- [Size per-layer GPU expert slots and select the RAM complement](https://github.com/Sol-Arbiter/Strata-SSD/pull/3)
- [Expose per-slice PCIe aliases for registered hot experts](https://github.com/Sol-Arbiter/Strata-SSD/pull/4)
- [Park SSD expert readers and skip resident blobs](https://github.com/Sol-Arbiter/Strata-SSD/pull/5)
- [Refill lent prefill slots with parallel direct I/O](https://github.com/Sol-Arbiter/Strata-SSD/pull/6)
- [Exchange RAM and GPU experts with blocking ADAPT3](https://github.com/Sol-Arbiter/Strata-SSD/pull/7)
- [Fuse CPU expert work by per-expert readiness](https://github.com/Sol-Arbiter/Strata-SSD/pull/8)
- [Bound prefill scratch with inner tiles](https://github.com/Sol-Arbiter/Strata-SSD/pull/9)
- [Reserve checkpoint residency for a genuine root](https://github.com/Sol-Arbiter/Strata-SSD/pull/10)
- [Capture real expert identities during qualification](https://github.com/Sol-Arbiter/Strata-SSD/pull/11)
- [Place prefill staging threads at startup](https://github.com/Sol-Arbiter/Strata-SSD/pull/12)
- [Accept a separate table-only Q8 PLE shard](https://github.com/Sol-Arbiter/Strata-SSD/pull/13)
- [Protect the maintained engine from automatic replacement](https://github.com/Sol-Arbiter/Strata-SSD/pull/14)

## Engine changes

| Mechanism | What Strata SSD does |
| --- | --- |
| Bounded hot expert tier | Keeps a **41.5 GiB** packed, page-locked hot tier, including **39.5 GiB** of exact-size LRU. The balance seeds static hot placement from the expert profile. Cold weights stay in the file-backed arena on NVMe. |
| GPU expert cache | Sizes slots automatically per layer and accounts for mixed expert formats. The GPU starts with the highest-ranked complement, keeping the GPU and hot RAM tiers disjoint. A sizing reserve of **832 MiB** is applied before expert placement. |
| PCIe offload | Registers hot RAM so the GPU can process an eligible share of misses. The configured fraction is **0.35**. The maintained port added the device aliases and per-blob registration state required by the newer CUDA dispatcher. |
| SSD expert reads | The read ring parks idle reader threads and filters resident experts before issuing reads. Prefill stages weights and refills lent GPU slots with parallel direct I/O. The prefill ring has **96 entries**. |
| ADAPT3 | Uses in-place exchanges to promote frequently routed experts between RAM and GPU without turning the two tiers into duplicate copies. The selected adaptation interval is **1**, max swaps **160**, decay **0.97**. The local integration excludes bounded RAM from the upstream automatic asynchronous trial because that trial assumes a complete immutable RAM arena. |
| CPU expert pool | Fuses gate/up and down scheduling using per-expert readiness. The integration respects upstream native arithmetic and each job's quant format. The host participates alongside 11 pool workers. |
| Tiled prompt path | Uses `--prefill auto:32768` with **2,048-token inner tiles**. Tiling limits scratch growth and lets large chunks reduce repeat reads. The integration preserves the shared scratch and bounds calculations, KVA exits, and optional upstream DFlash2 tap timing. This preset uses Q2 MTP. |
| CPU affinity | The stagers and decode workers use logical CPUs **1–11**. The host and I/O issuer use **CPU 0**. The stager fix sets affinity at startup so helpers do not inherit the host's CPU 0 mask. |
| Prompt checkpoints | Saves **four checkpoints** every **8,192 fresh tokens**. The eviction policy pins only a real root checkpoint. Parked-conversation RAM caching is set to zero. |
| Separate Q8 PLE | Adapts q8atnight's table-only shard check for the newer native GGUF path. Direct mode reads the **54.4 GB** table from SSD. Its **1,048,576-row** cache adds **80 MiB** versus the previous smaller-row table. [Strata PR #3280](https://github.com/Niko1221/Strata/pull/3280) |
| v3.1 compatibility | Keeps the custom file-backed path ahead of the ordinary full-arena allocation admission check. Builds the **Q5_0** prompt MMQ instance with `STRATA_ORCA_Q4KS_MMQ=ON` so the v3.1 format mix stays on the tiled path. |
| Diagnostics and updating | Reports actual expert identities and residency, so comparisons can freeze the expert map. The included update marker tells the upstream updater to preserve the maintained checkout. |

The runtime uses **Q2_0 MTP**, spec **4**, minimum confidence **0.70**, and CPU vision with a **BF16 projector**, **12 threads** and a **1,024-token image cap**. Chat sampling is temperature **1.0**, top-p **0.95**, top-k **20**, min-p **0**, presence/frequency **0**, repetition **1.0**. Answer Room is off and the separate thinking cap is zero. The [example preset](qfn/profile.json) includes the complete engine arguments, environment and frontend settings.

Set Answer Room and the reasoning cap in the server JSON.

```json
{
  "answer_room": false,
  "reasoning_budget_tokens": 0
}
```

## Benchmarks

All local results below were recorded on the RTX 5080 / Ryzen 9 9900X3D system with 64 GB DDR5-6000 and a Samsung 9100 Pro PCIe 5.0 NVMe SSD. Prefill and decode rates are tokens per second from the corresponding engine phase.

### Stock Strata versus Strata SSD

Measured 4 December 2026 on the reference hardware above using Qwen3.8-Flash-Next Unsloth Dynamic v3.1 UD-IQ4_XS. Stock used the unpatched Strata 0.2.11 source at the pinned upstream commit. Strata SSD used the patched 0.2.11 engine from this fork.

Strata SSD decoded faster in all 14 pairs. The median paired decode gain was **27.4%**, with gains from 18.2% to 50.6%. The median paired prefill gain was **19.3%**, with faster prefill in 13 of 14 pairs. Prefill was 17.0% slower on the 16,384-token fiction prompt.

Each engine started fresh for each timed request. Both engines received the same prompt within each pair and generated exactly **4,096 tokens** with zero prompt-cache reuse. Rates are engine-reported tokens per second and exclude model startup. The longest prompt used 258,040 tokens, leaving room for the output and eight context positions.

| Prompt tokens | Topic | Stock decode | Strata SSD decode | Stock prefill | Strata SSD prefill |
| ---: | --- | ---: | ---: | ---: | ---: |
| 4,096 | JSON | 52.0 | 78.3 | 1,100.4 | 1,329.3 |
| 4,096 | Creative fiction | 49.0 | 62.8 | 1,204.2 | 1,482.0 |
| 8,192 | JSON | 57.8 | 78.6 | 1,826.4 | 2,330.9 |
| 8,192 | Creative fiction | 50.2 | 63.9 | 1,790.6 | 2,121.1 |
| 16,384 | JSON | 61.0 | 73.6 | 2,336.4 | 2,999.2 |
| 16,384 | Creative fiction | 51.3 | 65.0 | 2,257.0 | 1,872.5 |
| 32,768 | JSON | 58.6 | 75.3 | 2,762.9 | 3,190.3 |
| 32,768 | Creative fiction | 52.8 | 65.8 | 2,752.4 | 3,362.4 |
| 65,536 | JSON | 59.7 | 74.8 | 3,044.7 | 3,611.6 |
| 65,536 | Creative fiction | 48.3 | 65.4 | 2,992.8 | 3,551.6 |
| 131,072 | JSON | 57.8 | 68.3 | 3,046.6 | 3,651.2 |
| 131,072 | Creative fiction | 49.4 | 63.0 | 2,923.7 | 3,647.2 |
| 258,040 | JSON | 58.0 | 74.5 | 2,972.6 | 3,469.5 |
| 258,040 | Creative fiction | 50.1 | 62.0 | 3,005.5 | 3,479.8 |

Both used SSD-backed experts, the same model weights, direct Q8_0 PLE reads, Q2 MTP at spec 4 with a 0.70 confidence floor, a 262,144-token context, 32,768 GPU-resident INT8 KV cells, and an 832 MiB VRAM reserve. Both requested 41.5 GiB of expert RAM and inherited a 48 GiB memory-lock limit. Tail skipping, Answer Room and the separate reasoning cap were off.

With the same requested `auto:32768` prefill setting, stock pinned **39.56–41.50 GiB** of expert RAM and selected **15,360-token** chunks. Strata SSD pinned **41.47 GiB** and selected **32,768-token** chunks. The timings measure the combined effect of the engine changes and the resulting placement on this hardware.

### Everyday Strata SSD performance

With the everyday Qwen3.8-Flash-Next UD-IQ4_XS inference settings, the patched engine measured **1,329.3–3,651.2 tok/s prefill** (median **3,276.4**) and **62.0–78.6 tok/s decode** (median **67.0**) across the 14 fresh-engine benchmark requests.

In a separate Web UI check on 6 November 2026, the installed engine decoded at **58.0 tok/s** on the first response after reload (181 generated tokens), **81.7 tok/s** on a repeat (1,024 tokens), and **78.5 tok/s** in a subsequent fresh chat (259 tokens).

### Installed engine versus packaged Strata SSD, 4 December 2026

With identical model assets, engine options, CPU vision inputs and sampling, both builds produced identical answer text for the deterministic canary, a 10,607-token prompt followed by 256 output tokens, and the CPU vision shape fixture. The launcher resolved the full saved preset first. The inference tests requested the same reduced 1.5 GiB hot-RAM and 1.25 GiB LRU budgets on both engines because the test environment could not raise its memory-lock limit.

| Test | Input / output tokens per engine | Installed prefill / decode | Fork prefill / decode |
| --- | ---: | ---: | ---: |
| Text canary | 30 / 10 | 11.4 / 6.2 | 11.8 / 6.2 |
| Long prefill | 10,607 / 256 | 1,532.3 / 15.7 | 1,513.9 / 16.5 |
| CPU vision | 92 / 6 | 31.1 / 5.7 | 32.0 / 5.6 |

Each timing row is one pair. The engine uses the full preset when launched normally.

### Original Bodhi37 fork versus upstream

October 2026, earlier Unsloth UD-IQ4_XS weights, 131,072-token allocation, full GPU INT8 KV, Q2 MTP spec 4, 2,048 MiB VRAM reserve. The text-only matrix used five identical tokenized tasks at each RAM target, with 4,096 output tokens per retained run. Each row compares the two engine medians using the same expert cap. The RAM targets were sampled guard thresholds.

| RAM target / expert cap (GiB) | Upstream prefill | Bodhi37 prefill | Upstream decode | Bodhi37 decode |
| --- | ---: | ---: | ---: | ---: |
| 5 / 44 | 2,862.8 | 2,560.9 | 51.7 | 69.1 |
| 7.5 / 39.5 | 2,493.6 | 1,984.4 | 43.3 | 64.1 |
| 10 / 37 | 2,309.6 | 1,874.0 | 39.2 | 60.3 |

The fork decoded faster at all three targets and took longer to prefill. These were complete engine builds with normal generation and different continuations, so the matrix measures the combined behaviour.

### Local tuning and qualification

| Change or check | Measurement | Limits |
| --- | --- | --- |
| Exact LRU screen | **36.3** decode with LRU off. Three LRU-on runs with pool fusion off observed **55.6, 57.4, 59.1**. | Generated reasoning differed. Exact versus padded slot sizing was not isolated. |
| Fused CPU expert pool | Three alternating pairs had median decode **57.4** off / **59.6** on. | Ranges overlapped (**55.6–59.1** off / **54.8–60.8** on). The median difference is inconclusive. |
| Stager affinity only | Long prefill took approximately **146 s** before the fix and **111 s** in the first staging-only trial. | One comparison with different OS cache state, read volume and outputs. The trial used CPUs 12–23. The selected profile uses CPUs 1–11. |
| Issuer placement at 32K prefill | CPU 0 and CPU 1 produced end-to-end times of **150.668 s** and **150.963 s**. | One pair. Kept CPU 0. |
| Combined long-prefill tuning | Historical **1,767 → 3,542** prefill. Physical prefill reads fell from roughly **480 to 130 GiB**. | Staging, chunk sizing, memory budgets, placement, and generated workloads varied. This is a combined before/after observation. |
| Maintained 0.2.2 → 0.2.4 qualification | **540.7 → 555.6** prefill and **43.4 → 42.6** decode. | One 16,123-input, 4,096-output greedy pair with identical token IDs and matched expert identities. |
| Q8 PLE and v3.1 integration | Real direct/mmap PLE rows matched bit for bit. **26** selected CUDA quant checks passed. The real model used **2,048-token tiles** with direct refill, then passed generation, CPU vision and recovery checks. | Functional and numerical qualification. There is no isolated throughput measurement for the Q8 table or the required Q5_0 build flag. |

The maintained 0.2.11 pool was also checked with **11,667,456 finite bitwise comparisons per fusion mode**. Strata SSD qualification observed startup paging and as little as **219 MiB** free VRAM in one sampled run. Reserve and hot-tier sizes are placement inputs, so free memory depends on the rest of the system.

### Strata SSD v3.1 versus Basalt 0.5.7

November 28, 2026. Strata 0.2.11 and Basalt 0.5.7 used the same UD-IQ4_XS v3.1 weights, Q8 PLE, Q2 MTP, 262,144 context, and matching input/output counts. Every request generated 768 tokens with zero prompt-cache reuse. Each row is the median of two requests per engine.

| Input tokens | Strata prefill | Basalt prefill | Strata decode | Basalt decode | Strata / Basalt request time |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4,104 | 1,670 | 1,027 | 76.8 | 71.9 | 13.6 / 14.8 s |
| 16,393 | 3,357 | 1,168 | 76.6 | 62.5 | 15.9 / 27.0 s |
| 65,545 | 3,792 | 2,756 | 75.3 | 66.7 | 28.6 / 35.4 s |

Strata started with **41.47 GiB** hot expert RAM, including **39.48 GiB** LRU, and **7.52 GiB** GPU experts. Basalt used **39.49 GiB** locked expert RAM, **8.31 GiB** GPU experts, and **9.9 GiB** in file-backed experts. Expert placement and OS file-cache state varied. These figures describe the two selected configurations on this hardware. The Basalt kernels tested during development stayed on the experimental builds. [Basalt benchmark source revision](https://github.com/jesdga95/basalt/commit/d0f35a8fe93cdb03b06fa1c14885037577fe37ba)

## Separate Qwen3.6-35B-A3B runtime

The Qwen3.6 work used **xyehya's `q36-r2`, engine 0.1.48**, pinned at `e073a5200be56f911aa038ada8b4cb8f80285647`. It serves `Qwen3.6 35B Q4` through its own engine and server. The binary and patch in this release are for Flash-Next. [Fork commit](https://github.com/xyehya/Strata/commit/e073a5200be56f911aa038ada8b4cb8f80285647) · [Author's Qwen3.6 setup and expert profile](https://huggingface.co/ykarout/Strata-Qwen3.6-35B-A3B)

- **Selected route.** Unsloth MTP **UD-Q4_K_M**, 131,072 context, full GPU INT8 KV, MTP depth **2**, sampled MTP `q`, and confidence threshold **0.50**. The host uses the matching BF16 projector with the CPU vision helper at 12 threads and a 300-token image cap. [Unsloth MTP weights](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF)
- **Fork defaults.** Automatic prefill, grouped attention, hybrid zero-copy, 16 CPU pool workers plus the host, expert lookahead 2, 64 decode swaps, two snapshots, parsed turn splicing and `STRATA_Q8_PACKED=0`. The fork also supplies tensor-core attention, fused prompt attention, chunked recurrence, staging-space lending, asynchronous swaps, GPU sampling and pool warm-up.
- **Local deployment changes.** Corrected hybrid slot-budget adjustment and compiled in **512 MiB** of GPU sizing headroom. Added CPU vision and selected-token raw logits through a prompt-only scoring API. Added HTTP `100 Continue` handling for routed request bodies. A controlled 1,024-byte request dropped from **1,006.64 ms to 5.25 ms** after the handshake fix. That is request overhead.
- **Earlier optimisation experiments.** Tested INT8 KV, prompt-staging reuse, mapped expert RAM offload, layer-aware slot sizing, global adaptation and prompt scratch release. Fixed a repetition problem when a PCIe fallback read a 257-wide routing row as 256-wide. Full GPU KV was selected for the routed setup.

### Qwen3.6 at 131,072 context

Measured 4 December 2026 on the reference RTX 5080 system, with a fresh worker for each topic.

| Setting | Value used |
| --- | --- |
| Model file | `Qwen3.6-35B-A3B-UD-Q4_K_M.gguf` from Unsloth's Qwen3.6-35B-A3B-MTP-GGUF release |
| Engine | xyehya `q36-r2`, engine 0.1.48, with 512 MiB of compiled VRAM sizing headroom |
| Context and KV | 131,072 tokens and full GPU INT8 KV |
| Prefill | `auto` selected 2,048-token chunks |
| MTP | Depth 2, sampled mode `q`, and confidence floor 0.50 |
| Experts | Grouped attention, hybrid zero-copy, 16 pool workers, prefetch 2, 64 decode swaps, and `expert-profile-agent-qwen36-v2.prof` |
| Other engine settings | Two snapshots, parsed turn splicing, and `STRATA_Q8_PACKED=0` |
| Sampling | Temperature 1.0, top-p 0.95, top-k 20, min-p 0, presence penalty 1.5, frequency penalty 0, repetition penalty 1.0, and seed 42 |
| Reasoning | High effort with the XHI template. Answer Room and the separate reasoning cap were off. |
| Vision | CPU vision configured with 12 threads and a 300-token image cap. Both benchmark requests were text. |

Each request used a **126,968-token prompt** and generated **4,096 tokens** with zero prompt-cache reuse. This fills the 131,072-token context after the engine's eight-token margin. Prefill and decode are native engine rates in tokens per second and exclude model startup.

| Topic | Prompt tokens | Generated tokens | Prefill | Decode |
| --- | ---: | ---: | ---: | ---: |
| JSON | 126,968 | 4,096 | 3,696.2 | 175.1 |
| Creative fiction | 126,968 | 4,096 | 3,685.1 | 145.9 |

## Build and reproduce from source

1. Use the Linux `sm_120` release engine or build this fork directly. Engine builders can also apply the separately available [`engine.patch`](qfn/engine.patch) to the upstream commit above with `git apply`. Build the `strata` target in CMake Release mode with `STRATA_ENABLE_CUDA=ON`, `STRATA_NATIVE_EXPERTS=ON`, `STRATA_ORCA_Q4KS_MMQ=ON`, `STRATA_MMQ_KQUANTS=ON`, and `CMAKE_CUDA_ARCHITECTURES=120`. Set `STRATA_GGML_DIR` to the pinned llama.cpp checkout. The release executable was built against glibc 2.43 and uses the CUDA 13 runtime and cuBLAS supplied by the target system. Its library search path is supplied by the environment or the preset. Keep `libstrata_kq.so` beside the executable for the K-quant prompt path. [Upstream build guide](https://github.com/Niko1221/Strata/blob/v0.2.11/docs/SOURCE_INSTALL.md)
2. Put the four pinned IQ4_XS shards and the separate Q8_0 PLE shard on local SSD. From the patched checkout, run `tools/iq_pack.py --gguf <first-IQ4_XS-shard> --out <pack-dir> --compat-bf16` with the project's Python environment. Use this pack's `tokenizer/` and the pinned checkout's `data/expert-profile.bin`. The engine can generate the native expert cache on first load. Reserve disk space for the **148.1 GB** of GGUF files, the generated cache and the draft/vision files.
3. Prepare the original Qwen draft tensors with `tools/mtp_fetch.py`, quantize the drafter experts via `tools/mtp_pack.py --experts q2_0`, and export a runtime folder with `tools/mtp_rt.py`. Copy `data/draft_vocab.bin` into that folder. Set the `--mtp` path to the runtime folder.
4. Replace the paths in the example preset. For CPU vision, point it at the matching locally built `strata-vision` helper, the Qwen3.8-Flash-Next BF16 projector and a compatible tokenizer GGUF. The helper is the `strata-vision` target in `tools/vision`, built with `STRATA_VISION_CUDA=OFF` and `LLAMA_DIR` set to the pinned llama.cpp checkout. The reference used the ISTA GSQ-RCO-IQ3_S GGUF for the vision helper's vocabulary. For the large pinned tier, the engine process needs a suitable Linux memory-lock allowance.
5. Launch the patched Python server with `python serve/server.py --engine strata --config <resolved-config.json> --host 127.0.0.1 --port 18080`. Check startup for the planned context, INT8 KV residency, loaded Q8 PLE, 2,048-token tiling, and the hot RAM/LRU numbers. On the reference system, CUDA libraries for the unpacked release binary can be supplied via `LD_LIBRARY_PATH` or the config's `lib_dirs`.

## Credits

- **Niko1221 and all Strata contributors** for the upstream engine, tools, frontends and documentation. The complete upstream README from the pinned revision appears above. [Upstream project](https://github.com/Niko1221/Strata)
- **Bodhi37** for `orca-port` and `unify`, including the tiering, direct I/O, ADAPT3, CPU pool, tiling and checkpoint work. [Bodhi37's Strata fork](https://github.com/bodhi37/strata)
- **xyehya** for the independent Qwen3.6 implementation and tuning. [xyehya's Strata fork](https://github.com/xyehya/Strata)
- **q8atnight** for the table-only PLE shard contribution. [PR #3280](https://github.com/Niko1221/Strata/pull/3280)
- **Qwen and Unsloth** for the model, drafter weights and Dynamic GGUFs. [Qwen](https://huggingface.co/Qwen) · [Unsloth](https://huggingface.co/unsloth)
- **Jesús Gulfo and Basalt contributors** for the independent comparison engine. [Basalt](https://github.com/jesdga95/basalt)

The release contains a complete runnable bundle, a separate engine patch, and checksums. The package launcher obtains the pinned model files from their publishers.
