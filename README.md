# BharatElectra

**A mathematical and data-driven research framework for studying India's electoral systems.**

BharatElectra is a reproducible research codebase for organising public electoral data and studying historical participation, campaign-finance disclosures, public advertising records, candidate disclosures, geography and aggregate demographic context.

Version 0.1 is a **research and measurement engine**, not a candidate/party winner forecaster. It computes transparent descriptive measures, validates source quality and supports bounded statistical association studies. It does not infer how a religious, caste, ethnic, gender or other population group votes, and it does not create individual political profiles or persuasion recommendations.

> Measure what the data can support; label what it cannot.

## Included

- Python package, tests and GitHub Actions CI.
- Validation of election/geography panels and source provenance.
- Turnout, valid-vote, expenditure-per-elector and advertising CPM measures.
- Separate descriptive handling of aggregate demographic context.
- Pearson correlation, bootstrap mean intervals and restricted OLS association utilities.
- CSV templates for electoral panels, finance, advertising, demographics, candidate disclosures and sources.
- Mathematical notes, data dictionary, source guide, ethics policy, research protocol and roadmap.

## Scope

The schema can accommodate Lok Sabha, State Assembly, by-elections, local-body elections and other Indian electoral processes where comparable public data is available. Local-body data is often administered by State Election Commissions. Different election types and geographic units must not be pooled without explicit justification.

## Install

Python 3.10 or newer:

~~~bash
git clone https://github.com/ashikrijulhussain-alt/BharatElectra.git
cd BharatElectra
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
pytest -q
python examples/run_demo.py
~~~

## CLI

Copy data/templates/constituency_panel.csv to a working directory and fill it only with sourced observations.

~~~bash
bharatelectra validate path/to/constituency_panel.csv
bharatelectra summarize path/to/constituency_panel.csv --output report.json
~~~

One panel row represents one election_id + geography_id. Keep candidate-level, finance, advertising and demographic data separate to avoid accidental row multiplication.

## Important boundary

The package does not download or scrape datasets, does not include live platform connectors or API credentials, and does not forecast candidates, parties or winners. Templates are empty; demo values are synthetic and are not real election observations.

See docs/ for mathematical foundations, sources, definitions, data protocol and limitations.
