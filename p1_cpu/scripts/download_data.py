#!/usr/bin/env python3
from pathlib import Path
import argparse
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tqpc_p1.data import download_mp20
from tqpc_p1.io import DEFAULT_OUTPUT

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download official MP-20 splits on a networked host")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    print(download_mp20(args.output))
