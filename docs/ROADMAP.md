# ALTPrint Roadmap

## Working Assumptions

- Start with a sarcoma cohort because ALT is biologically relevant and the
  project brief recommends sarcoma as a realistic first scope.
- Build the first version from processed public data before downloading large
  BAM or CRAM files.
- Treat `alt_like`, `telomerase_like`, and `unclear` as preliminary research
  groups backed by explicit evidence columns.
- Keep each analysis reproducible from a sample-level manifest rather than
  relying on notebook-only transformations.

## Milestone 1: Select Data Sources

Choose one concrete sarcoma dataset and record the release, access method, and
available modalities. Create a sample manifest with stable identifiers and
matched mutation, expression, clinical, and telomere annotation availability.

Verify: every included sample has a stable identifier, a cohort label, and
documented provenance.

## Milestone 2: Build the Feature Table

Normalize processed mutation and telomere annotations into
`data/processed/sample_features.parquet`. Preserve evidence columns separately
from the derived preliminary group label.

Verify: labels can be traced to source evidence, missing values are explicit,
and singleton TVR features are normalized against total telomeric content when
available.

## Milestone 3: Run Baseline Analyses

Compare groups using descriptive plots and an interpretable baseline model,
starting with logistic regression. Add expression-derived pathway scores only
after sample matching is verified.

Verify: report cohort sizes, missingness, cross-validation strategy, and
baseline metrics without leaking samples across folds.

## Milestone 4: Add Clinical Associations

Evaluate survival or other clinical associations only if the selected dataset
has sufficient outcome data. Control for available confounders such as age,
stage, and cancer subtype.

Verify: document sample exclusions and model covariates.

## Deferred Extension: Sequence-Level Features

After the processed-data workflow is stable, add a separate WGS/WES workflow
for TelomereHunter, TelSeq, Telomerecat, custom singleton TVR extraction,
telomere insertions, and telomere-associated breakpoints. This extension will
require its own storage, compute, access, and tool-version plan.

## Decisions Needed Before Analysis Code

1. Pick the first public sarcoma dataset and release.
2. Decide whether the initial study is tumor-only or tumor-normal matched.
3. Identify the source of ALT validation labels or published telomere
   annotations.
4. Define the evidence rules for preliminary ALT-like and telomerase-like
   labels.

