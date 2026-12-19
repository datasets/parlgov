The two biggest parties won about two-thirds of the vote in the democracies' elections of the 1950s; in the 2020s they won about half. Election results, parties and governments in 37 European and OECD democracies, from 1900 to 2023, from ParlGov. From the ParlGov database by Holger Döring and Philip Manow.

This is a frozen snapshot of the 2024 stable release (data to June 2023), retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **Party systems have fragmented.** In the 16 countries with elections in both decades, the two largest parties averaged 67% of the vote in the 1950s and 53% in the 2020s.
- **Some recent elections were very open.** In Latvia in 2022 the two biggest parties took 31% of the vote between them; in the Netherlands in 2021, 37%; in Israel in 2021, 38%.
- **A big record**: 1,621 cabinets, about 1,700 parties and about 9,000 result rows from national and European Parliament elections.

## Data

### data/two-party-share.csv

Our summary: for each parliamentary election (842), the vote share of the largest party, the combined share of the two largest, and how many parties ParlGov lists. ParlGov rows that group independents or small parties ("none", "no-seat", "one-seat", "etc") are not counted as parties.

### data/elections.csv

ParlGov's election view: one row per party per election (parliamentary and European Parliament): vote share, seats, total seats, party names and left-right position, with ParlGov ids.

### data/cabinets.csv

ParlGov's cabinet view: one row per parliamentary party per cabinet, with the cabinet's start date, whether it was a caretaker, whether the party was in government (`cabinet_party`) and held the prime minister, and its seats.

### data/parties.csv

ParlGov's party view: one row per party, with party family, positions on left-right, state-market, liberty-authority and EU scales, and ids in other datasets (Manifesto Project, CHES and others).

The three ParlGov views are copied unchanged apart from line endings and trimmed spaces around names.

## Caveats

- **Coverage changes.** Countries enter the data when they become democracies (from 1900, or after a democratic transition), so averages over all countries mix different sets; the 1950s-2020s comparison above uses only the 16 countries present in both.
- **Before 1945** ParlGov calls its records experimental.
- **Ends in mid-2023.** Elections since June 2023 are not in this release.
- **Alliances follow ParlGov's coding** (for example CDU and CSU count as separate parties), which lowers a few top-two shares slightly.

## Source and licence

Source: Döring, Holger and Philip Manow. 2024. "Parliaments and governments database (ParlGov): Information on parties, elections and cabinets in established democracies." Stable release 2024, Harvard Dataverse, https://doi.org/10.7910/DVN/2VZ5ZC; https://www.parlgov.org/. Files view_election, view_cabinet and view_party, retrieved 19 December 2026. `archive/` holds the files as downloaded, the codebook and readme, and `SHA256SUMS`.

Licence: CC0 1.0 (public domain dedication), as stated on the Dataverse record. Please cite Döring and Manow (2024) as above.

## Upkeep

Frozen snapshot of the 2024 stable release. ParlGov publishes stable releases every year or two; to update, change the Dataverse file ids in `scripts/fetch.sh`, run it and `python3 scripts/build.py`, and update the figures quoted here.
