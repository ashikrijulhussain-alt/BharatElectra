# Data sources and collection notes

This is a starting source register, not a claim that every source provides a complete machine-readable national dataset. Check access terms, versions, geography, coverage and update date before collection.

## Election Commission of India

- Statistical reports: https://www.eci.gov.in/statistical-reports/
  Historical Lok Sabha and State Assembly reports; 2024 reports include constituency-level detailed results and turnout tables. Record report volume, table, page and election ID.
- Voter turnout: https://www.eci.gov.in/voter-turnout
  ECI describes poll-day two-hourly turnout updates and final constituency/polling-station reports. Keep provisional estimates distinct from final verified data.
- Expenditure monitoring: https://www.eci.gov.in/expenditure-monitoring
  Candidate expense records and post-election submission/scrutiny. Record accounting period and disclosure type.
- Candidate affidavits: https://affidavit.eci.gov.in/
  Public nomination and affidavit records. Tie each value to affidavit version and filing date.
- Contribution reports: https://www.eci.gov.in/contribution-reports
- Annual audit reports: https://www.eci.gov.in/annual-audit-reports
  Party contributions/audits are not interchangeable with candidate expense or ad-platform spending.

## Census of India

- C-01 population by religious community, Census 2011:
  https://www.censusindia.gov.in/nada/index.php/catalog/11361
- Census tables: https://censusindia.gov.in/census.website/en/data/tables
- Population Finder 2011: https://censusindia.gov.in/census.website/data/population-finder

Census 2011 religion data is a 2011 reference-period dataset. Label it as 2011; do not describe it as current or project it into an election year without a separate justified method. Constituency boundaries may not match census administrative units. In this project religious composition is separate descriptive context, not an input to electoral outcome inference.

## Public advertising archives

- Meta Ad Library API: https://developers.facebook.com/docs/graph-api/reference/ads_archive/
  API documentation describes archived ad queries and pagination. Access, eligible categories, country coverage and fields may change. Record API version, query and retrieval date.
- Google Ads Transparency Center: https://adstransparency.google.com/
  Available fields and coverage may vary. Document the collection method and do not assume platform measures are comparable.

Spend may be a range, advertiser attribution may be incomplete and archives may have gaps. Keep raw platform fields and derived estimates separate.

## Supplementary research

- Association for Democratic Reforms: https://adrindia.org/
- State Election Commissions for local-body elections.
- Official statistical publications for socioeconomic context.

Label secondary compilations as secondary and document their methodology. Official sources can also contain revisions or gaps; preserve conflicting observations and investigate them.

## Required provenance

For each dataset record source_id, URL, publisher, document/API identifier, publication date, reference period, retrieval date, geographic definition, units/currency, extraction method, limitations, access terms and checksum when possible.
