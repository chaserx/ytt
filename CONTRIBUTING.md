# Contributing to YTT

First off, thank you for considering contributing to YTT! Whether it's fixing a bug, improving documentation, or adding a new feature, we appreciate your time and effort.

By participating in this project, you agree to abide by our [Code of Conduct](./CODE_OF_CONDUCT.md).

## How Can I Contribute?

- **Report bugs or suggest improvements** — Open an [issue][issues] describing what you found or what you'd like to see.
- **Improve documentation** — Fix typos, clarify instructions, or add missing details.
- **Add features** — Implement new functionality or enhance existing scripts.
- **Review pull requests** — Test out proposed changes and share your feedback.

## Getting Started

### 1. Fork and clone the repo

```bash
git clone git@github.com:your-username/ytt.git
cd ytt
```

### 2. Set up the development environment

Requires Python 3.13+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync --group dev
```

You will also need [ffmpeg](https://ffmpeg.org/) installed on your system.

### 3. Understand the project structure

```
ytt/
├── fetch-yt.py            # YouTube downloader (audio/video)
├── transcribe_audio.py    # Audio-to-text transcription via Whisper
├── pyproject.toml         # Project metadata and dependencies
├── LICENSE
├── README.md
├── CONTRIBUTING.md
└── CODE_OF_CONDUCT.md
```

### 4. Run the tools

```bash
# Download YouTube audio
uv run python fetch-yt.py

# Transcribe audio to text
uv run python transcribe_audio.py
```

## Making Changes

### Branch naming

Use descriptive branch names:

- `add-batch-download` — Adding a new feature
- `fix-whisper-model-loading` — Fixing a bug
- `improve-readme` — Improving documentation

### Commit messages

Write clear commit messages that explain **why**, not just what. A good format:

```
Add batch download support for playlists

Allows users to pass a playlist URL and download all videos
sequentially. Each video is saved with its original title.
```

### What to check before submitting

- [ ] Code passes linting: `uv run ruff check .`
- [ ] Code is formatted: `uv run ruff format .`
- [ ] Type checking passes: `uv run ty check`
- [ ] You've tested your changes manually
- [ ] Commit messages are clear and explain the "why"

## Submitting Your Contribution

1. **Create a branch** from `main` for your changes.
2. **Make your changes** following the conventions described above.
3. **Push to your fork** and [open a pull request][pr].
4. **Describe your changes** in the PR — what you added, why, and how to test it.

We aim to review pull requests within a few days. We may suggest changes or improvements — this is a normal part of the process and not a reflection on the quality of your work.

## Questions?

Not sure where to start? Have an idea but want to talk it through first? [Open an issue][issues] — we're happy to help.

[issues]: https://github.com/chaserx/ytt/issues
[pr]: https://github.com/chaserx/ytt/compare/
