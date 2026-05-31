# ALTPrint

ALTPrint is a bioinformatics project for computational detection and
multi-omics characterization of alternative lengthening of telomeres (ALT) in
cancer.

The source research brief is preserved in [`plan.txt`](plan.txt). This
repository initializes the processed-data MVP described in that brief.

## Initial Scope

The first milestone uses public, processed datasets and a sarcoma-first cohort.
This keeps the initial workflow feasible while the study definitions and data
sources are validated. Sarcoma is a working default, not a scientific
conclusion; the cohort can be changed in [`configs/project.toml`](configs/project.toml).

The initial comparison groups are:

- `alt_like`
- `telomerase_like`
- `unclear`

These are exploratory computational labels. They are not clinical diagnoses.

Direct BAM/CRAM processing with tools such as TelomereHunter, TelSeq, or
Telomerecat is intentionally deferred until the processed-data MVP is working.

## Layout

```text
configs/              Study defaults and paths
data/                 Local inputs and derived datasets (not tracked by Git)
docs/                 Roadmap and design decisions
notebooks/            Exploratory analysis notebooks
reports/figures/       Generated figures
reports/tables/        Generated result tables
src/altprint/          Reusable Python package
tests/                 Focused package tests
plan.txt               Original research plan
```

See [`docs/ROADMAP.md`](docs/ROADMAP.md) for the staged implementation plan and
[`data/README.md`](data/README.md) for the data layout.

## Setup

ALTPrint requires Python 3.11 or newer.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev,analysis]"
pytest
altprint show-config
```

The package is deliberately small at initialization. Analysis modules should
be added only after the first data source and sample manifest are selected.

