"""Shared I/O helpers for the NDVI reliability forecasting repository."""
from pathlib import Path
import yaml


def load_paths(config_path: str = "configs/paths.yaml") -> dict:
    path = Path(config_path)
    if not path.exists():
        raise FileNotFoundError(
            f"Config file not found: {config_path}. Copy configs/paths.example.yaml to configs/paths.yaml first."
        )
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)
