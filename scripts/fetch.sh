#!/bin/sh
# Download the ParlGov 2024 stable release views, codebook and readme from Harvard Dataverse (doi:10.7910/DVN/2VZ5ZC).
set -eu
cd "$(dirname "$0")/../archive"
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
for p in 10437092:view_election.csv 10437088:view_cabinet.csv 10437089:view_party.csv 10437085:codebook.md 10437090:readme.txt; do
  curl -sSfL -A "$UA" -o "${p##*:}" "https://dataverse.harvard.edu/api/access/datafile/${p%%:*}?format=original"
  sleep 1
done
shasum -a 256 view_*.csv codebook.md readme.txt > SHA256SUMS
