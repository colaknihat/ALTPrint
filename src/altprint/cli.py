"""Command-line entry points for ALTPrint."""

import argparse
import json
from pathlib import Path
from typing import Sequence

from altprint.config import DEFAULT_CONFIG_PATH, load_config


def build_parser() -> argparse.ArgumentParser:
    """Build the ALTPrint command-line parser."""
    parser = argparse.ArgumentParser(prog="altprint")
    parser.add_argument(
        "--config",
        type=Path,
        default=DEFAULT_CONFIG_PATH,
        help="Path to the project TOML configuration file.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("show-config", help="Print the resolved project config.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the ALTPrint command-line interface."""
    args = build_parser().parse_args(argv)
    if args.command == "show-config":
        print(json.dumps(load_config(args.config), indent=2))
    return 0

