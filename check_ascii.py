"""Check tracked files, generated Pages output and the contents of asset ZIPs."""

import io
import subprocess
import sys
import zipfile
from pathlib import Path


MAGIC = {
    ".jpg": b"\xff\xd8\xff", ".png": b"\x89PNG\r\n\x1a\n", ".ico": b"\0\0\1\0",
    ".ttf": b"\0\1\0\0", ".woff2": b"wOF2", ".webp": b"RIFF", ".mp4": b"ftyp",
}


def check(name, data):
    if not name.isascii():
        raise ValueError(f"Non-ASCII filename: {name!a}")
    ext = Path(name).suffix.lower()
    if ext == ".zip":
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            for item in archive.infolist():
                check(f"{name}/{item.filename}", archive.read(item))
    elif ext in MAGIC:
        start = 4 if ext == ".mp4" else 0
        if not data.startswith(MAGIC[ext], start) or (ext == ".webp" and data[8:12] != b"WEBP"):
            raise ValueError(f"Unexpected binary format: {name}")
    elif not data.isascii() or b"\0" in data:
        for i, line in enumerate(data.splitlines(), 1):
            if not line.isascii() or b"\0" in line:
                raise ValueError(f"{name}:{i}: expected ASCII text")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        paths = subprocess.check_output(["git", "ls-files", "-z"]).decode("utf-8").split("\0")
        files = [Path(name) for name in paths if name]
    else:
        files = [p for root in sys.argv[1:] for p in Path(root).rglob("*") if p.is_file()]
    if not files:
        sys.exit("No files to check.")
    for path in files:
        if path.is_symlink():
            sys.exit(f"Unexpected symlink: {path!a}")
        check(path.as_posix(), path.read_bytes())
    print(f"Checked {len(files)} files and nested ZIP members.")
