#!/usr/bin/env python3
"""
Convert MP3 to WAV using ffmpeg.

Streams the audio through ffmpeg instead of loading it into memory,
so it handles very large files (multi-GB) without running out of RAM.

Usage:
    python convert.py input.mp3
    python convert.py input.mp3 -o output.wav
    python convert.py input.mp3 --sample-rate 16000 --mono
    python convert.py path/to/folder            # converts every .mp3 in the folder
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def check_ffmpeg() -> None:
    """Make sure ffmpeg is installed and on PATH."""
    if shutil.which("ffmpeg") is None:
        sys.exit(
            "Error: ffmpeg is not installed or not on your PATH.\n"
            "  - macOS:   brew install ffmpeg\n"
            "  - Ubuntu:  sudo apt install ffmpeg\n"
            "  - Windows: https://ffmpeg.org/download.html (or: winget install ffmpeg)"
        )


def convert(
    src: Path,
    dst: Path,
    sample_rate: int | None = None,
    mono: bool = False,
    overwrite: bool = False,
) -> None:
    """Convert a single MP3 file to WAV via ffmpeg."""
    if not src.exists():
        sys.exit(f"Error: input file not found: {src}")

    if dst.exists() and not overwrite:
        sys.exit(f"Error: output already exists: {dst} (use --overwrite to replace it)")

    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "warning", "-stats"]
    cmd += ["-y"] if overwrite else ["-n"]
    cmd += ["-i", str(src)]

    if sample_rate:
        cmd += ["-ar", str(sample_rate)]
    if mono:
        cmd += ["-ac", "1"]

    # 16-bit PCM is the standard, widely-compatible WAV format
    cmd += ["-c:a", "pcm_s16le", str(dst)]

    print(f"Converting: {src.name}  ->  {dst.name}")
    result = subprocess.run(cmd)
    if result.returncode != 0:
        sys.exit(f"ffmpeg failed on {src.name} (exit code {result.returncode})")
    print(f"Done: {dst}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert MP3 to WAV (handles very large files).")
    parser.add_argument("input", help="MP3 file, or a folder to batch-convert every .mp3 inside it")
    parser.add_argument("-o", "--output", help="Output WAV path (single-file mode only)")
    parser.add_argument("--sample-rate", type=int, help="Resample, e.g. 16000 or 44100 Hz")
    parser.add_argument("--mono", action="store_true", help="Downmix to a single channel")
    parser.add_argument("--overwrite", action="store_true", help="Replace existing output files")
    args = parser.parse_args()

    check_ffmpeg()
    in_path = Path(args.input)

    # Folder mode: convert every .mp3 inside
    if in_path.is_dir():
        mp3s = sorted(in_path.glob("*.mp3"))
        if not mp3s:
            sys.exit(f"No .mp3 files found in {in_path}")
        print(f"Found {len(mp3s)} file(s) to convert.\n")
        for mp3 in mp3s:
            convert(mp3, mp3.with_suffix(".wav"), args.sample_rate, args.mono, args.overwrite)
        return

    # Single-file mode
    out_path = Path(args.output) if args.output else in_path.with_suffix(".wav")
    convert(in_path, out_path, args.sample_rate, args.mono, args.overwrite)


if __name__ == "__main__":
    main()
