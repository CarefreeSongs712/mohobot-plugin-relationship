"""Build a deterministic runtime ZIP; no tag or release is published."""
from __future__ import annotations
import argparse
import hashlib
from pathlib import Path
import zipfile
import yaml


def build(root: Path, output: Path) -> Path:
    version = str(yaml.safe_load((root / "metadata.yaml").read_text(encoding="utf-8"))["version"])
    paths = [root / name for name in ("main.py", "metadata.yaml", "_conf_schema.json", "README.md", "LICENSE")]
    paths.extend(sorted((root / "relationship_core").rglob("*.py")))
    output.mkdir(parents=True, exist_ok=True)
    target = output / f"relationship-{version}.zip"
    if target.exists():
        raise FileExistsError(target)
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_STORED) as archive:
        for path in sorted(paths, key=lambda p: p.relative_to(root).as_posix()):
            info = zipfile.ZipInfo(path.relative_to(root).as_posix(), date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_STORED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes().replace(b"\r\n", b"\n"))
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    print(f"{digest}  {target}")
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    build(Path(__file__).resolve().parents[1], args.output)
