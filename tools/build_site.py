#!/usr/bin/env python3
"""Assemble the Pages artifact from a pinned upstream site snapshot and local UI assets."""
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSS = b'<link rel="stylesheet" href="mobile-reader.css">'
JS = b'<script src="mobile-reader.js"></script>'


def enhance(original: bytes) -> bytes:
    if original.count(b"</head>") != 1 or original.count(b"</body>") != 1:
        raise ValueError("Unexpected reader document structure")
    if CSS in original or JS in original:
        raise ValueError("Reader already contains mobile assets")
    patched = original.replace(b"</head>", CSS + b"</head>").replace(b"</body>", JS + b"</body>")
    if patched.replace(CSS, b"").replace(JS, b"") != original:
        raise ValueError("Original reader content changed")
    return patched


def build(source: Path, output: Path, assets: Path = ROOT / "web") -> None:
    source = source.resolve()
    output = output.resolve()
    if output == source or source in output.parents or output in source.parents:
        raise ValueError("Source and output must be separate directories")
    if output.exists():
        raise FileExistsError(f"Remove existing output first: {output}")
    original = (source / "index.html").read_bytes()
    reader = (source / "reader.html").read_bytes()
    if original != reader:
        raise ValueError("Upstream reader entrypoints differ; review the source pin")
    patched = enhance(original)
    shutil.copytree(source, output)
    for name in ("index.html", "reader.html"):
        (output / name).write_bytes(patched)
    for name in ("mobile-reader.css", "mobile-reader.js"):
        shutil.copy2(assets / name, output / name)
    (output / ".nojekyll").touch()
    print(f"Built {sum(p.is_file() for p in output.rglob('*'))} files into {output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="Upstream docs directory")
    parser.add_argument("--output", type=Path, default=ROOT / "_site")
    args = parser.parse_args()
    build(args.source, args.output)
