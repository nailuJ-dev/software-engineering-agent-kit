from __future__ import annotations

import argparse
import hashlib
import shutil
import tempfile
import zipfile
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    name = "software-engineering-agent-kit-v1"
    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp) / name
        shutil.copytree(
            root,
            stage,
            ignore=shutil.ignore_patterns(
                ".git", "__pycache__", "dist", ".venv", ".release", "*.pyc", "*.pyo"
            ),
        )
        archive = output / f"{name}.zip"
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as bundle:
            for path in sorted(stage.rglob("*")):
                if path.is_file():
                    bundle.write(path, path.relative_to(stage.parent).as_posix())
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    (output / f"{name}.zip.sha256").write_text(
        f"{digest}  {name}.zip\n", encoding="utf-8"
    )
    print(archive)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
