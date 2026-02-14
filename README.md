# YTT - YouTube Transcriber

A Python CLI tool that downloads YouTube videos/audio and transcribes audio to text using OpenAI's Whisper model.

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) package manager
- [ffmpeg](https://ffmpeg.org/) installed on your system (required by both yt-dlp and Whisper)

## Installation

```bash
uv sync
```

## Usage

### Download YouTube audio or video

```bash
uv run python fetch-yt.py
```

You will be prompted to enter a YouTube URL. By default, audio is downloaded as mp3. The `download_video` function also accepts `format='video'` for mp4 downloads.

### Transcribe audio to text

```bash
uv run python transcribe_audio.py
```

You will be prompted to enter the audio file path and a destination path for the transcription text file. Transcription uses Whisper's `base` model.

## License

This project is licensed under the [MIT License](LICENSE).
