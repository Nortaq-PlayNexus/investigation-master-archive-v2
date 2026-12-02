#!/usr/bin/env python3
"""Write the Phase 40 SHA-256 manifest, excluding the manifest itself."""

import hashlib
from pathlib import Path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    manifest = root / "13_VALIDATION" / "SHA256SUMS.txt"
    files = sorted(
        path
        for path in root.rglob("*")
        if path.is_file()
        and path != manifest
        and "__pycache__" not in path.parts
        and path.suffix != ".pyc"
    )
    lines = [
        f"{sha256(path)}  {path.relative_to(root).as_posix()}"
        for path in files
    ]
    manifest.write_text("\n".join(lines) + "\n", encoding="ascii")
    print(f"manifest_entries={len(lines)}")
    print(manifest)


if __name__ == "__main__":
    main()
