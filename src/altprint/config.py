"""Project configuration helpers."""

from pathlib import Path
import tomllib
from typing import Any

DEFAULT_CONFIG_PATH = Path("configs/project.toml")


def load_config(path: Path = DEFAULT_CONFIG_PATH) -> dict[str, Any]:
    """Load an ALTPrint TOML configuration file."""
    with path.open("rb") as config_file:
        return tomllib.load(config_file)

