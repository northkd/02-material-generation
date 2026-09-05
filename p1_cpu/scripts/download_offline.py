"""Run on a networked Linux host; never called by a PBS compute job."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
PYTHON_NAME = "cpython-3.10.21+20260825-x86_64-unknown-linux-gnu-install_only_stripped.tar.gz"
PYTHON_URL = "https://github.com/astral-sh/python-build-standalone/releases/download/20260825/" + PYTHON_NAME.replace("+", "%2B")
PYTHON_SHA = "82e4954bee9ad856c3df06bd45048c7e615a209bb181977df53f5052cfdf021d"


def sha256(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT.parent / "output")
    args = parser.parse_args()
    target = args.output.resolve() / "software"
    wheels = target / "wheelhouse"
    wheels.mkdir(parents=True, exist_ok=True)
    runtime = target / PYTHON_NAME
    if not runtime.exists():
        temporary = runtime.with_suffix(".part")
        with urllib.request.urlopen(PYTHON_URL, timeout=120) as response, temporary.open("wb") as f:
            while block := response.read(1024 * 1024):
                f.write(block)
        temporary.rename(runtime)
    if sha256(runtime) != PYTHON_SHA:
        raise RuntimeError("Portable Python checksum differs from the official release")
    base = [sys.executable, "-m", "pip", "download", "--disable-pip-version-check",
            "--only-binary=:all:", "--dest", str(wheels), "--python-version", "310",
            "--implementation", "cp", "--abi", "cp310"]
    subprocess.run(base + ["--platform", "linux_x86_64", "--no-deps",
                          "--index-url", "https://download.pytorch.org/whl/cpu",
                          "torch==2.5.1+cpu"], check=True)
    # RHEL 8 has glibc 2.28. Do not resolve for the download host's newer glibc.
    platforms = ["manylinux_2_28_x86_64", "manylinux_2_27_x86_64", "manylinux_2_26_x86_64",
                 "manylinux_2_24_x86_64", "manylinux2014_x86_64", "manylinux_2_17_x86_64",
                 "manylinux2010_x86_64", "manylinux_2_12_x86_64", "manylinux1_x86_64",
                 "linux_x86_64"]
    platform_args = [item for platform in platforms for item in ("--platform", platform)]
    requirements = ROOT / "env" / "requirements.lock.txt"
    if not requirements.exists():
        requirements = ROOT / "env" / "requirements.in"
    subprocess.run(base + platform_args + ["--find-links", str(wheels), "--index-url",
                    "https://pypi.org/simple", "-r", str(requirements)], check=True)
    entries = [{"path": str(p.relative_to(target)), "size": p.stat().st_size,
                "sha256": sha256(p)} for p in sorted(target.rglob("*"))
               if p.is_file() and (p.suffix == ".whl" or p == runtime)]
    (target / "manifest.json").write_text(json.dumps({
        "python_url": PYTHON_URL, "python_official_sha256": PYTHON_SHA,
        "target": "CPython 3.10 / x86_64 / glibc <= 2.28 / CPU",
        "files": entries}, indent=2) + "\n")
    print(f"Offline software ready: {target}")


if __name__ == "__main__":
    main()
