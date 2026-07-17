# mp3-to-wav

A simple command-line tool to convert MP3 files to WAV. It streams audio
through **ffmpeg**, so it handles very large files (multi-GB) without running
out of memory.

## Requirements

- Python 3.10+
- [ffmpeg](https://ffmpeg.org/) installed and on your PATH

Install ffmpeg:

- **macOS:** `brew install ffmpeg`
- **Ubuntu/Debian:** `sudo apt install ffmpeg`
- **Windows:** `winget install ffmpeg` (or download from ffmpeg.org)

Check it's working:

```bash
ffmpeg -version
```

## Usage

Convert one file (creates `input.wav` next to it):

```bash
python convert.py input.mp3
```

Choose the output name:

```bash
python convert.py input.mp3 -o output.wav
```

Resample and/or downmix to mono (handy for speech / transcription — 16 kHz mono
is a common target):

```bash
python convert.py input.mp3 --sample-rate 16000 --mono
```

Convert every `.mp3` in a folder:

```bash
python convert.py path/to/folder
```

Replace existing output files:

```bash
python convert.py input.mp3 --overwrite
```

## Why ffmpeg instead of a Python audio library?

Libraries like `pydub` load the entire decoded audio into RAM. A long recording
can expand to many gigabytes once decoded to raw PCM, which crashes on large
files. ffmpeg streams the data through in chunks, so file size isn't a problem.

## License

MIT
