# allmight-video

A portable Agent Skills format skill for reviewing video with timestamped visual evidence, transcript text, and SRT subtitles. It handles local files and public YouTube, Vimeo, and Loom links. The package includes its own runtime; it does not require the separate `watch` skill.

## Install

Install it for one or more supported agents with the universal skills CLI:

```bash
npx skills add strontiumg/allmight-video
```

Choose the target agents when prompted. For a shared install, use the CLI's global option (`npx skills add strontiumg/allmight-video -g`) and select the agents to configure. Alternatively, copy the `allmight-video` directory into an agent's documented skills directory; `~/.agents/skills/allmight-video` is the shared path used by several agents. Restart or reload the host if it does not discover new skills automatically.

Use the agent's normal skill invocation or ask it to use `allmight-video`. The skill requires an agent with local shell/Python execution, file reading, and image viewing. Commands in `SKILL.md` use a POSIX shell; Windows users need a compatible shell such as WSL or Git Bash. It uses Python 3.10+, `ffmpeg`, `ffprobe`, and `yt-dlp`. Run `scripts/setup.py --json` for a preflight. Optional local WhisperX transcription has a separate setup and model download.

## Use

Give the skill a local video or a public HTTPS YouTube, Vimeo, or Loom URL. By default it uses platform captions and local frame extraction, does not use cookies, and does not upload audio. It writes:

- `transcript.txt`
- `transcript.srt` with millisecond timing from the original caption/ASR segments
- `scene-notes.md` with timestamped observations from the sampled frames

Frames are sampled under a budget. The skill reports the selected timestamps and can inspect a requested interval more densely. It does not claim to inspect every frame.

## Privacy

Local files and WhisperX audio remain on the device. URL processing contacts the named video platform and may retrieve media from its CDN. Cloud transcription and Gemini viewing are opt-in; they send audio or video to the selected provider. See [SKILL.md](SKILL.md) for the workflow and known URL redirect limitation.

## Research notes

See [docs/landscape.md](docs/landscape.md) for the star-count snapshot, comparison method, and design takeaways. The survey was broad, not an exhaustive crawl of every repository.

## Checks

Run the dependency-free checks from this directory:

```sh
python3 scripts/check_validate_source.py
python3 scripts/check_srt_export.py
```

## License and attribution

MIT. The bundled video runtime was adapted from the locally installed `watch` skill (version 0.3.2), whose skill metadata declares MIT. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for the source notice available in that installed copy.
