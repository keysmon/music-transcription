# Optional companion workflows

Use these as separate tools when available. The links point to upstream projects. Review the downloaded revision, model weights, prerequisites and licenses before installation. Keep source audio local unless its owner explicitly approves sharing it.

## Audio to candidate notes

[CatsMansion/audio-to-midi](https://github.com/CatsMansion/audio-to-midi) documents Basic Pitch, a piano-specific model and optional stem separation. Start with one phrase. Compare the candidate MIDI against manually marked downbeats and the lead contour. Check quiet attacks, pedal repeats and octave errors before expanding to the full recording. Preserve disagreements as timestamps in a review note.

## Score engraving

[HugoOu/dsh-musescore-skills](https://github.com/HugoOu/dsh-musescore-skills) includes two skills. Use musescore-score for MusicXML engraving and part export. Use scan-score-to-musescore for a user-provided score image. Confirm clefs, accidentals, tuplets, repeats and staff assignments against the image before trusting playback.

Render an editable master first, then export a PDF and MIDI from that same revision. Count note attacks and inspect the last measure of each system. Compare transposed editions for enharmonic spelling and panel overflow.
