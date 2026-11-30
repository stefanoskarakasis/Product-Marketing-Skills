#!/usr/bin/env python3
"""Move files from staged/ into their real places, turning "dot-" into ".".

Why this exists: Finder hides folders that start with a dot (.claude-plugin,
.cursor-plugin), so drag-and-drop uploads silently skip them. Upload them
under visible names instead and let this script put them back:

    staged/pmm-growth/dot-claude-plugin/plugin.json
      becomes
    pmm-growth/.claude-plugin/plugin.json

Any folder or file name that starts with "dot-" gets a "." in its place.
Files are moved (overwriting), so staged/ is empty afterwards.

A release too big to upload by hand arrives as staged/release.zip: a manifest
plus the new files. It writes, moves and deletes in one go, and only when every
file it touches still looks the way the release expects. Otherwise it stops and
changes nothing.

Usage:  python3 scripts/apply_staged.py [repo_root]
"""
import hashlib
import json
import sys
import zipfile
from pathlib import Path


def target_of(rel: Path) -> Path:
    parts = [("." + p[4:]) if p.startswith("dot-") and len(p) > 4 else p for p in rel.parts]
    return Path(*parts)


def _skip(rel: Path) -> bool:
    return rel.parts[0] in (".git", "node_modules") or "__pycache__" in rel.parts


def apply(root: Path) -> list:
    """Move every file under staged/ AND any stray file whose path has a
    "dot-" folder or file name (for example a staged folder dragged in
    without its "staged" parent) to the dotted path."""
    moved = []
    for src in sorted(p for p in root.rglob("*") if p.is_file()):
        rel = src.relative_to(root)
        if _skip(rel):
            continue
        in_staged = rel.parts[0] == "staged"
        body = Path(*rel.parts[1:]) if in_staged else rel
        if in_staged and len(rel.parts) == 1:
            continue
        if in_staged and len(rel.parts) == 2 and rel.name.lower() == "readme.md":
            continue
        has_dot = any(p.startswith("dot-") and len(p) > 4 for p in body.parts)
        if not (in_staged or has_dot):
            continue
        dest = root / target_of(body)
        if dest == src:
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(src.read_bytes())
        src.unlink()
        moved.append(str(target_of(body)))
    for d in sorted((p for p in root.rglob("*") if p.is_dir() and not _skip(p.relative_to(root))), reverse=True):
        try:
            d.rmdir()
        except OSError:
            pass
    return moved


def _digest(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def _safe(rel: str) -> bool:
    p = Path(rel)
    if p.is_absolute() or ".." in p.parts or not p.parts:
        return False
    if p.parts[0] in (".git", "staged"):
        return False
    return p.parts[:2] != (".github", "workflows")


def apply_release(root: Path):
    """Apply staged/release.zip. Returns (written, deleted), or None when there is no zip."""
    archive = root / "staged" / "release.zip"
    if not archive.is_file():
        return None
    with zipfile.ZipFile(archive) as z:
        manifest = json.loads(z.read("manifest.json"))
        write, delete = manifest["write"], manifest["delete"]
        problems = [f"unsafe path: {r}" for r in list(write) + list(delete) if not _safe(r)]
        if not problems:
            for rel, item in write.items():
                if _digest(root / rel) not in (item["old"], item["new"]):
                    problems.append(f"changed since the release was built: {rel}")
            for rel, old in delete.items():
                if _digest(root / rel) not in (old, None):
                    problems.append(f"changed since the release was built: {rel}")
        data = {}
        if not problems:
            for rel, item in write.items():
                data[rel] = z.read("files/" + rel)
                if hashlib.sha256(data[rel]).hexdigest() != item["new"]:
                    problems.append(f"damaged in the zip: {rel}")
        if problems:
            raise SystemExit("Nothing was changed.\n  " + "\n  ".join(problems))
    for rel, body in data.items():
        dest = root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(body)
    for rel in delete:
        (root / rel).unlink(missing_ok=True)
    archive.unlink()
    return len(write), len(delete)


if __name__ == "__main__":
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    release = apply_release(root)
    if release:
        print(f"Release applied: {release[0]} file(s) written, {release[1]} removed.")
    done = apply(root)
    print(f"Moved {len(done)} file(s) out of staged/.")
    for m in done:
        print("  " + m)
