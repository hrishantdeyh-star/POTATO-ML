#!/usr/bin/env python3
"""Verify the published byte-integrity manifest, not experimental truth."""
# SPDX-License-Identifier: MIT (audit utility only; see LICENSE)
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath

def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result

def verify(root):
    root = Path(root).resolve()
    m = root / "audit/SHA256SUMS.json"
    if m.is_symlink() or not m.is_file():
        raise ValueError("missing or unsafe manifest")
    manifest = json.loads(m.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if set(manifest) != {"schema", "files"} or manifest["schema"] != 1:
        raise ValueError("unknown manifest format")
    files = manifest["files"]
    if not isinstance(files, dict) or not files:
        raise ValueError("empty or invalid manifest")
    for name, expected in files.items():
        p = PurePosixPath(name)
        if (p.is_absolute() or p.as_posix() != name or ".." in p.parts
                or "\\" in name or ":" in name or name == "audit/SHA256SUMS.json"
                or not isinstance(expected, str) or not re.fullmatch("[0-9a-f]{64}", expected)):
            raise ValueError("unsafe path or invalid digest")
        target = root.joinpath(*p.parts)
        if any(root.joinpath(*p.parts[:i]).is_symlink() for i in range(1, len(p.parts)+1)):
            raise ValueError("symlink rejected: " + name)
        if not target.is_file():
            raise ValueError("missing file: " + name)
        with target.open("rb") as f:
            digest = hashlib.sha256()
            for chunk in iter(lambda: f.read(65536), b""):
                digest.update(chunk)
        if digest.hexdigest() != expected:
            raise ValueError("digest mismatch: " + name)
    # Check the shipped scope, ignoring only Git's own metadata.
    actual = set()
    for p in root.rglob("*"):
        rel = p.relative_to(root).as_posix()
        if rel == ".git" or rel.startswith(".git/"):
            continue
        if p.is_symlink():
            raise ValueError("unexpected symlink: " + rel)
        if p.is_file() and rel != "audit/SHA256SUMS.json":
            actual.add(rel)
    if actual != set(files):
        raise ValueError("unexpected or missing files: " + str(sorted(actual ^ set(files))))
    return len(files)

if __name__ == "__main__":
    try:
        count = verify(Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[1])
    except (OSError, ValueError, TypeError) as e:
        print("FAILED:", e, file=sys.stderr)
        sys.exit(1)
    print(f"PASS: {count} listed files match the local manifest. Not proof of model replication, authenticity or accuracy.")
