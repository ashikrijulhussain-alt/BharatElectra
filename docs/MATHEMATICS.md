# Mathematical foundations

Version 0.1 is a set of transparent measurements and bounded association tools, not a universal election-prediction equation.

## Participation

Let E_it be registered electors, P_it votes polled and V_it valid votes for geography i in election t.

\[
T_{it} = \frac{P_{it}}{E_{it}}, \quad E_{it}>0
\]
\[
Q_{it} = \frac{V_{it}}{P_{it}}, \quad P_{it}>0
\]

A missing or zero denominator produces a missing value, not zero.

## Campaign expenditure intensity

For reported candidate expenditure C_it:
\[
C^{per\ elector}_{it} = \frac{C_{it}}{E_{it}}
\]
This is a normalised disclosure measure, not all campaign resources. Candidate expenses, party spending, donations, third-party activity and ad-library estimates remain separate unless an accounting review rules out overlap.

## Advertising CPM

For platform spend S and impressions I with matching scope:
\[
CPM = 1000\frac{S}{I}, \quad I>0
\]
Impressions are not unique people, voters, persuasion or votes. Preserve spend/impression ranges when published.

## Pearson correlation

\[
r_{xy} =
\frac{\sum_i(x_i-\bar{x})(y_i-\bar{y})}
{\sqrt{\sum_i(x_i-\bar{x})^2}\sqrt{\sum_i(y_i-\bar{y})^2}}
\]
Correlation describes linear association; it does not establish causation or individual behaviour.

## Bootstrap mean interval

Draw B resamples of size n with replacement and calculate the mean for each. The percentile interval uses alpha/2 and 1-alpha/2 quantiles, where alpha = 1 - confidence. The simple implementation assumes IID observations. Constituencies in the same state/election may be dependent; block or cluster bootstrap is future work.

## Restricted OLS association

Version 0.1 accepts only turnout_rate and valid_vote_rate as targets. Predictors are explicitly allow-listed in statistics.py. Standardise each predictor:
\[
z_{ij} = \frac{x_{ij}-\bar{x}_j}{s_j}
\]
Then solve:
\[
\hat{\beta} = \arg\min_\beta \|y-X\beta\|_2^2
\]
R-squared is in-sample descriptive fit only. Candidate/party vote-share targets and religious-composition predictors are rejected.

## Scientific target

A mathematically correct method cannot repair incomplete, delayed, incomparable or biased inputs. Every method needs an estimand, assumptions, source-quality checks, uncertainty and failure analysis. Prefer reproducible narrow findings to a single "perfect algorithm".

Future work may include hierarchical models, spatial-dependence diagnostics, measurement-error models, missing-data sensitivity and cluster bootstrap, after tests and baselines are specified.
