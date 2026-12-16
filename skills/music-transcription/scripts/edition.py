"""Prepare a single private edition. No network access."""
import hashlib
import json
from pathlib import Path
import re
import sys

def edition(song, key, entries):
    song = Path(song).resolve(strict=True)
    root = (song / 'Final').resolve(strict=True)
    if not root.is_relative_to(song) or not key.strip():
        raise ValueError('Expected a song-local Final directory and a key')
    files, hashes = {}, {}
    for item in entries:
        ext, name = item.split('=', 1)
        if ext not in {'pdf','mid','mp3','musicxml','mscz','jpg','png'} or ext in files:
            raise ValueError('Unknown or duplicate format')
        if Path(name).name != name or Path(name).suffix.lower() != '.'+ext or re.search(r'对照|comparison|原唱|stems?|source|mixdown', name, re.I):
            raise ValueError('Select an approved score or performance')
        path = (root / name).resolve(strict=True)
        if path.parent != root or not 0 < path.stat().st_size <= 30000000:
            raise ValueError('Invalid path or file size')
        files[ext] = name
        hashes[ext] = hashlib.sha256(path.read_bytes()).hexdigest()
    if 'pdf' not in files:
        raise ValueError('Include the score PDF')
    return dict(key=key, files=files, hashes=hashes)

if __name__ == '__main__':
    print(json.dumps(edition(sys.argv[1],sys.argv[2],sys.argv[3:]), ensure_ascii=False, indent=2))
