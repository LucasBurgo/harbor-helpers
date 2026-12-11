"""Package this local-only demo without databases, caches, or Git metadata."""

import argparse
import hashlib
from pathlib import Path
import zipfile


ROOT = Path(__file__).resolve().parents[1]
INCLUDED_DIRECTORIES = ("static", "tests", "docs", "customer-kit", "tools", ".github")
INCLUDED_FILES = ("server.py", "README.md", "start.bat", "start.ps1", ".gitignore")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output.resolve()
    if output == ROOT or ROOT in output.parents:
        parser.error("Choose an archive destination outside the source directory.")
    files = [ROOT / name for name in INCLUDED_FILES]
    for name in INCLUDED_DIRECTORIES:
        files.extend(
            file for file in (ROOT / name).rglob("*")
            if file.is_file()
            and not file.is_symlink()
            and "__pycache__" not in file.parts
            and file.suffix not in (".pyc", ".pyo", ".sqlite3", ".db")
        )
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for file in sorted(set(files)):
            if file.is_symlink() or not file.is_file():
                raise ValueError(f"Expected a regular source file: {file.name}")
            archive.write(file, "harbor-helpers/" + file.relative_to(ROOT).as_posix())
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(f"Packaged {len(set(files))} source files; no runtime database or Git metadata.")
    print(f"SHA-256: {digest}")


if __name__ == "__main__":
    main()
