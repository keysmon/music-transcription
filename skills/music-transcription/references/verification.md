# MIDI and playback verification

For every style, verify musical fidelity by listening to the render against the source. Separately check that the exported notes, timing and page layout match the intended score. A perfect MIDI export can faithfully reproduce a wrong note.

For playback problems, isolate hands or voices. Compare written attacks with exported MIDI and listen to the rendered result. Inspect pedal releases and CC64 on all piano channels. For fidelity checks, play the source first in its original key at matched loudness. Label timestamps and include the disputed phrase.

- For pedal edits, compare dry and sustained renders. Check that released keys ring under pedal, repeated strikes remain distinct and the final lift clears the sound.
- In MuseScore, disable chord-symbol playback when the accompaniment is already written. An early import added 156 unintended notes. Recheck this setting after MusicXML import. Compare the native score export with the written attacks, merging tied continuations.
- Separate the arrangement from the renderer. Compare identical pitches on different piano sounds, then compare different timings on one sound. Match loudness before judging. Listen to the entire performance as well as the difficult excerpt.

## Reviewing corrections together

When the user wants to hear multiple edits, prefer a private inline player with one passage at a time. Make **Before → After** the main action and **Recording → After** available when the source is accessible. Include a listening cue, slow playback, loop and scrubbing.

Show both scores with changed notes marked and highlight attacks as they play. Show removals on the earlier score and pedal changes on a separate strip. Use the recording clock, accounting for any trimmed intro. Check that both clips start at the same musical point after seeking and that highlights follow the audio.
