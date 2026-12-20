# Data dictionary

Keep independent tables linked by explicit keys. A single wide file can multiply rows when candidate, ad or finance records are one-to-many.

## Constituency panel

Template: data/templates/constituency_panel.csv. One row per election_id + geography_id. Fields: election_id, election_year, election_type, state_or_ut, geography_id, geography_name, boundary_version, registered_electors, votes_polled, valid_votes, source_id.

## Demographic context

Template: data/templates/demographic_context.csv. One row per geography_id + census_year. Shares are proportions from 0 to 1. Record denominator and reference geography. Religious fields include Hindu, Muslim, Christian, Sikh, Buddhist, Jain, other religions/persuasions and religion not stated. These are aggregate descriptors only and are not joined to candidate/party outcomes for group-support inference.

Other possible fields include population, literacy, rural/urban share, density, median age, workforce participation and internet access. Every variable needs a reference year and denominator.

## Campaign finance

Template: data/templates/campaign_finance.csv. Keep candidate expenditure, party expenditure, contributions, audit records and electoral-trust reports in distinct record types. Do not sum them until overlap and double-counting have been assessed. Record amount, currency, period, filing date and source.

## Political advertisements

Template: data/templates/political_ads.csv. Store platform ad ID, advertiser label as published, dates, spend lower/upper bounds, currency, impressions lower/upper bounds, placement, language, query/collection method, retrieval date and source. Reach is not necessarily unique people; impressions are not votes or persuasion.

## Candidate disclosures

Template: data/templates/candidate_disclosures.csv. Store candidate ID, election/geography keys, affidavit reference, filing date, field, declared value, unit and source. Do not create a candidate score or ranking.

## Source register

Template: data/templates/source_register.csv. One row per document, file or API retrieval. source_id must be unique.

## Geography crosswalks

Keep boundary crosswalks versioned. Districts, parliamentary constituencies, assembly constituencies, wards and villages are not interchangeable. Any interpolation must document geometry versions, method, weights and uncertainty.
