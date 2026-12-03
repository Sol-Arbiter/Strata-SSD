#!/usr/bin/env python3
"""Prepare the pinned Flash-Next assets and run the maintained Strata preset."""
from __future__ import annotations

import argparse
import json
import os
import resource
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVISION = "d96201194f103c906994f283f504209dc8d2a10c"
MODEL = "unsloth/Qwen3.8-Flash-Next-GGUF"
IQ4_NAMES = [f"Qwen3.8-Flash-Next-UD-IQ4_XS-{i:05d}-of-00004.gguf" for i in range(1, 5)]
PLE_NAME = "Qwen3.8-Flash-Next-Q8_0-00003-of-00006.gguf"
PROJECTOR = "mmproj-BF16.gguf"
LOCAL_PROJECTOR = "mmproj-Qwen3.8-Flash-Next-BF16.gguf"
IQ3_NAME = "Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf"
GIB = 1024**3


def assets_at(directory: Path) -> dict[str, Path]:
    iq4 = directory / "UD-IQ4_XS"
    ple = directory / "Q8_0" / PLE_NAME
    if not ple.is_file() and (directory / "Q8-PLE" / PLE_NAME).is_file():
        ple = directory / "Q8-PLE" / PLE_NAME
    projector = directory / PROJECTOR
    if not projector.is_file() and (directory / LOCAL_PROJECTOR).is_file():
        projector = directory / LOCAL_PROJECTOR
    return {
        "native": iq4 / IQ4_NAMES[0],
        "pack": iq4 / "strata-pack",
        "ple": ple,
        "mtp": directory / "MTP" / "strata-q2-runtime",
        "projector": projector,
    }


def need_files(paths: list[Path], hint: str) -> None:
    missing = [path for path in paths if not path.is_file()]
    if missing:
        raise SystemExit("Missing files:\n" + "\n".join(str(path) for path in missing) + "\n" + hint)


def prepare(directory: Path, vision: bool) -> None:
    assets = assets_at(directory)
    shards = [assets["native"].with_name(name) for name in IQ4_NAMES]
    downloads = []
    for path in [*shards, assets["ple"], *([assets["projector"]] if vision else [])]:
        if not path.is_file():
            downloads.append(path.relative_to(directory).as_posix())
    if downloads:
        if shutil.which("hf") is None:
            raise SystemExit("Install the official Hugging Face CLI or place the pinned files in the model directory.")
        subprocess.run(["hf", "download", MODEL, *downloads, "--revision", REVISION,
                        "--local-dir", str(directory)], check=True)
    need_files([*shards, assets["ple"]], "Check the Hugging Face downloads for the pinned model revision.")
    gguf_py = Path(os.environ.get("STRATA_GGUF_PY", ROOT / "bin" / "gguf-py"))
    if not (gguf_py / "gguf").is_dir():
        gguf_py = ROOT / "third_party" / "llama.cpp" / "gguf-py"
    if not (gguf_py / "gguf").is_dir():
        raise SystemExit("Use the complete release bundle, or set STRATA_GGUF_PY to the pinned llama.cpp gguf-py directory.")
    env = {**os.environ, "STRATA_GGUF_PY": str(gguf_py)}

    def tool(filename: str, *args: str | Path) -> None:
        subprocess.run([sys.executable, str(ROOT / "tools" / filename), *map(str, args)],
                       cwd=ROOT, env=env, check=True)

    pack = assets["pack"]
    if not all((pack / name).is_file() for name in ("native_experts.txt", "dense.bin", "tokenizer/vocab.json")):
        tool("iq_pack.py", "--gguf", assets["native"], "--out", pack, "--compat-bf16")
    mtp = assets["mtp"]
    if not all((mtp / name).is_file() for name in ("dense.bin", "dense.txt", "experts.bin")):
        tensors = mtp.parent / "source"
        draft = mtp.parent / "mtp-q2_0.gguf"
        tool("mtp_fetch.py", "fetch", "--out", tensors)
        tool("mtp_fetch.py", "verify", "--out", tensors)
        tool("mtp_pack.py", "--src", tensors, "--experts", "q2_0", "--out", draft)
        tool("mtp_rt.py", "--gguf", draft, "--out", mtp)
    if not (mtp / "draft_vocab.bin").is_file():
        shutil.copyfile(ROOT / "data" / "draft_vocab.bin", mtp / "draft_vocab.bin")


def config_for(args: argparse.Namespace) -> dict:
    directory = args.model_dir.resolve()
    files = assets_at(directory)
    cfg = json.loads((ROOT / "qfn" / "profile.json").read_text())
    pack = files["pack"]
    need_files([*(files["native"].with_name(name) for name in IQ4_NAMES),
                files["ple"], pack / "native_experts.txt", pack / "dense.bin", pack / "tokenizer" / "vocab.json",
                *(files["mtp"] / name for name in ("dense.bin", "dense.txt", "experts.bin", "draft_vocab.bin"))],
               "Run this launcher with --prepare to create the pinned model assets.")
    need_files([args.engine], "Download the complete release or use --engine with a compatible Strata binary.")
    cfg.update(exe=str(args.engine.resolve()), cwd=str(ROOT), tokenizer=str(pack / "tokenizer"),
               log=str((args.run_dir / "engine.log").resolve()), port=args.port)
    cfg["lib_dirs"] = [str(path.resolve()) for path in args.cuda_lib]
    for flag, value in {"--pack": pack, "--native": files["native"], "--ple-gguf": files["ple"],
                        "--expert-profile": ROOT / "data" / "expert-profile.bin", "--mtp": files["mtp"]}.items():
        cfg["args"][cfg["args"].index(flag) + 1] = str(value)
    if args.no_vision:
        cfg.pop("vision")
        cfg["args"].remove("--vision")
    else:
        existing_iq3 = directory / "GSQ-RCO-IQ3_S" / IQ3_NAME
        vocab = existing_iq3 if existing_iq3.is_file() else files["native"]
        need_files([args.vision_engine, files["projector"], vocab],
                   "Run with --prepare for the projector, or --no-vision for text only.")
        cfg["vision"].update(exe=str(args.vision_engine.resolve()), mmproj=str(files["projector"]), model=str(vocab))
    return cfg


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-dir", type=Path, default=ROOT / "models" / "qfn-iq4-xs")
    parser.add_argument("--engine", type=Path, default=ROOT / "bin" / "strata")
    parser.add_argument("--vision-engine", type=Path, default=ROOT / "bin" / "strata-vision")
    parser.add_argument("--run-dir", type=Path, default=ROOT / "qfn-runtime")
    parser.add_argument("--port", type=int, default=18080)
    parser.add_argument("--cuda-lib", type=Path, action="append", default=[], help="CUDA 13 library directory")
    parser.add_argument("--no-vision", action="store_true")
    parser.add_argument("--prepare", action="store_true", help="download missing pinned model files and prepare their packs")
    parser.add_argument("--print-config", action="store_true", help="print the resolved config and exit")
    args = parser.parse_args()
    if args.prepare:
        prepare(args.model_dir.resolve(), not args.no_vision)
    cfg = config_for(args)
    if args.print_config:
        print(json.dumps(cfg, indent=2))
        return
    soft, _ = resource.getrlimit(resource.RLIMIT_MEMLOCK)
    if 0 <= soft < 48 * GIB:
        raise SystemExit("The reference profile uses page-locked expert RAM. Raise this process's memlock limit "
                         "to 48 GiB as documented in the quick start, then run again.")
    args.run_dir.mkdir(parents=True, exist_ok=True)
    path = args.run_dir.resolve() / "strata.json"
    temp = path.with_suffix(".writing")
    temp.write_text(json.dumps(cfg, indent=2) + "\n")
    temp.replace(path)
    os.execv(sys.executable, [sys.executable, str(ROOT / "serve" / "server.py"), "--engine", "strata",
                             "--config", str(path), "--host", "127.0.0.1", "--port", str(args.port)])


if __name__ == "__main__":
    main()
