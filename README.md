# CaptionKaro OSS

Free, open-source tools for Hinglish and Hindi short-video creators:
turn subtitle files into clean, word-timed captions for Reels and Shorts.

Built in Assam, India, for creators who shoot on a phone and edit fast.

## What it does
- Parse and clean `.srt` subtitle files (fix overlaps, empty cues, numbering)
- Split long cues into short, readable lines for vertical video
- Generate simple hook/title ideas from your caption text (rule-based, offline)
- No API keys, no internet, no tracking. Pure Python standard library.

## Quick start
```bash
python -m captionkaro_oss clean examples/sample.srt -o cleaned.srt
python -m captionkaro_oss hooks examples/sample.srt
python -m unittest discover tests
```

## Why open source?
Small creators in India need caption tools that understand Hinglish.
The core utilities are MIT-licensed so anyone can learn, fork, and improve them.

## Roadmap
- [ ] Devanagari + Roman Hindi mixed-line handling
- [ ] ASS karaoke export
- [ ] Whisper transcript -> SRT helper
- [ ] Assamese subtitle presets

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Issues and pull requests welcome.

## License
MIT — see [LICENSE](LICENSE).
