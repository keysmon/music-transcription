# Private catalog handoff

For each approved edition use one explicit file map. Run from the skill directory with Python 3.10 or later.

```sh
python3 scripts/edition.py "/path/to/Song" "C major" pdf="Song-C.pdf" mid="Song-C.mid" mp3="Song-C.mp3" musicxml="Song-C.musicxml" > edition.json
```

The script reads selected files under Final and produces relative filenames and SHA-256 checksums. It cannot determine musical fidelity, ownership or the source of an audio recording. Check the files yourself. For a catalog record add title, artist, performer, genres and the original HTTPS performance URL. Leave unknown URLs blank. Combine the edition objects in an editions array. Use labels to distinguish editions in the same key. Import as a private draft, then compare its score and sound before release.
