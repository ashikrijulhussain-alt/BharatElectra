# Research protocol

1. Define the research question, population, election type, time window, geography, unit and estimand.
2. Register sources before import: publisher, URL, publication date, reference period, retrieval date, units, geography and limitations.
3. Preserve raw files unchanged where lawful; record checksums and transformation scripts.
4. Check boundary versions, final versus provisional status, accounting definitions, platform coverage, missing values and reference years.
5. Validate schemas. Store numerators, denominators, formulas, units and source columns. Never silently replace missing values with zero.
6. Explore distributions, missingness, outliers, pair counts and simple baselines before modelling.
7. Specify estimand, assumptions, variables, missing-data strategy, dependence structure and uncertainty method.
8. Use temporal/grouped validation where relevant. Avoid leakage across election cycles, geographies or duplicated source records. Report variation across states and election types.
9. Distinguish correlation from causation and official disclosures from estimates. Include data coverage and alternative explanations.
10. Publish code, package versions, data dictionary and lawful data-access instructions. Use clearly marked synthetic data when raw data cannot be redistributed.

A high in-sample fit is not evidence of causality or external validity.
