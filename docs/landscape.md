# GitHub landscape

Checked 2026-12-10. Stars are a point-in-time popularity measure and do not rank correctness, maintenance, or privacy. Search covered multiple repository-description queries and direct repository pages; it was broad, but not a literal enumeration of all GitHub.

| Repository | Stars when checked | Useful idea for allmight-video |
|---|---:|---|
| [bradautomates/claude-video](https://github.com/bradautomates/claude-video) | 23.3k | Low-friction video acquisition, frame extraction, transcription, and agent handoff; popularity/packaging benchmark. |
| [coreyhaines31/makerskills](https://github.com/coreyhaines31/makerskills) | 983 | Cross-agent skill packaging and installation documentation; broader skill set, not a direct video comparator. |
| [oxbshw/watch-skill](https://github.com/oxbshw/watch-skill) | 656 | Timestamped searchable evidence and reusable video workflow patterns. |
| [Newuxtreme/watch-video-skill](https://github.com/Newuxtreme/watch-video-skill) | 126 | Captions/Whisper aligned with sampled frames, bounded frame counts, and structured notes. |
| [video-db/skills](https://github.com/video-db/skills) | 161 | Broad agent-oriented video ingest, search, and media workflows; service-backed architecture. |
| [Gemi-Team/video-to-skill](https://github.com/Gemi-Team/video-to-skill) | 7 | Long-video chunking, contact sheets, focused frame inspection, and skill validation. |
| [AAyberkU/video-watch](https://github.com/AAyberkU/video-watch) | 6 | Local-first handling of transcripts, sampled frames, and optional sound-event notes. |
| [romarayt/codex-watch-video-skill](https://github.com/romarayt/codex-watch-video-skill) | 4 | Codex-focused packaging for caption-first video review. |

## Design takeaways

- Align visual observations and speech to source-relative timestamps; export SRT from the original timed segments.
- Keep visual sampling bounded and disclose its timestamps and limits. Allow focused denser passes for important intervals.
- Keep local processing the default and require an explicit choice before cloud uploads.
- Ship a self-contained runtime and test a fresh install instead of relying on a separate user-installed skill.
- Use stars to discover influential projects, then compare fit, license, maintenance, privacy, setup, and output contracts separately.
