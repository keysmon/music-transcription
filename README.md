# Music transcription · 扒谱

A skill for turning a recording into an editable score, checking disputed notes and arranging a performance for piano. It supports vocal, ensemble and solo piano sources. The focus is on what the musician played, where the evidence is uncertain and which changes are editorial.

## Install

Copy [the skill folder](skills/music-transcription) into your project's `.agents/skills/` directory. Open a new session in a compatible agent. Audio work requires an agent that can listen to the supplied material, or an independent listening check by a musician.

## Try it

> Transcribe the piano in the first 25 seconds of my recording. Mark the pickup and uncertain inner voices. Deliver MusicXML, MIDI and a listening copy. Keep a separate version if you simplify either hand.

> 把这段演唱改编成钢琴独奏。保留原调版本，再做一份 C 大调的谱子。标记旋律装饰音、踏板与左右手对齐的地方。

[Workflow](skills/music-transcription/SKILL.md) · [Optional companion skills](skills/music-transcription/references/companions.md) · [Export manifest](skills/music-transcription/references/catalog.md)

The Python 3 helper uses the standard library. Audio models, notation editors and third-party skills are optional and installed separately. This repository includes no recordings, samples, credentials or sheet music. Confirm permissions for each work before distributing an arrangement.
