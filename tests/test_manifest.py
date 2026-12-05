import os
from pathlib import Path

import yaml


def test_manifest() -> None:
    root = Path(os.environ.get("RELATIONSHIP_PLUGIN_ROOT", Path(__file__).parents[1]))
    metadata = yaml.safe_load((root / "metadata.yaml").read_text(encoding="utf-8"))
    assert metadata["name"] == "relationship"
    assert metadata["api_version"] == 1
    assert metadata["version"] == "1.0.1"
    assert (root / "main.py").is_file()
