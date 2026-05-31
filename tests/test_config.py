from pathlib import Path

from altprint.cli import main
from altprint.config import load_config


def test_default_config_declares_sarcoma_processed_data_mvp() -> None:
    config_path = Path(__file__).parents[1] / "configs" / "project.toml"

    config = load_config(config_path)

    assert config["study"]["primary_cancer_type"] == "sarcoma"
    assert config["study"]["workflow"] == "processed-data-mvp"


def test_show_config_command_prints_study_name(capsys) -> None:
    config_path = Path(__file__).parents[1] / "configs" / "project.toml"

    exit_code = main(["--config", str(config_path), "show-config"])

    assert exit_code == 0
    assert '"name": "ALTPrint"' in capsys.readouterr().out
