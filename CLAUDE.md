# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

YTT (YouTube Transcriber) is a Python CLI tool that downloads YouTube videos/audio via `yt-dlp` and transcribes audio using OpenAI's Whisper model. Two standalone scripts:

- `fetch-yt.py` — Downloads YouTube content as audio (mp3) or video (mp4) using yt-dlp
- `transcribe_audio.py` — Transcribes audio files to text using Whisper's `base` model

## Development Setup

- Python 3.13, managed via `uv` (see `.python-version`)
- Virtual environment at `.venv/`
- Install deps: `uv sync`
- Install dev deps: `uv sync --group dev`

## Commands

```bash
# Run the downloader
uv run python fetch-yt.py

# Run the transcriber
uv run python transcribe_audio.py

# Lint
uv run ruff check .

# Format
uv run ruff format .

# Type check
uv run ty check
```

## Dependencies

- **Runtime**: `yt-dlp`, `openai-whisper`
- **Dev**: `ruff` (linter/formatter), `ty` (type checker)
- Whisper requires `ffmpeg` installed on the system

## Notes

- Both scripts use interactive `input()` prompts when run directly
- Downloaded files and transcriptions are gitignored (*.mp3, *.txt)
