# Provenance

`foreign_exchange_intervention_operations.csv.gz` (sha256 246bde0fedb0edb14dffbec84edafa343b70b239607006a9a51cb15586c0f1bd): the Ministry of Finance's file of every operation since April 1991, linked from https://www.mof.go.jp/english/policy/international_policy/reference/feio/index.html and retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. It is a snapshot; the scheduled job updates `data/` only.

Licence: the ministry's site is under Japan's Public Data License 1.0 (https://www.digital.go.jp/en/resources/open_data/public_data_license_v1.0), which allows use under CC BY 4.0.

Changes made: dates written in full (the source leaves out a repeated year or month), currencies as codes, units of 100 million yen turned into billions, totals added up by side, quarter and calendar year. For every quarter the days add up to the ministry's total, within rounding. No amount altered.

The statement that no operations were reported after September 2026 comes from the ministry's monthly releases of 30 October (29 September to 28 October) and 30 November (29 October to 26 November), both zero. They are not in the data, which holds whole quarters.
