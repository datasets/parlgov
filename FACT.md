# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections, statistics
r=list(csv.DictReader(open('data/two-party-share.csv')))
dec=collections.defaultdict(dict)
for x in r: dec[x['year'][:3]+'0s'].setdefault(x['country'], []).append(float(x['top_two_share']))
both=set(dec['1950s'])&set(dec['2020s'])
print(len(both), {k: statistics.mean(statistics.mean(v) for c, v in dec[k].items() if c in both) for k in ('1950s','2020s')})
print(sorted((float(x['top_two_share']), x['country'], x['election_date']) for x in r if x['year']>='2020')[:3])
PY
```

Expected: 16 countries; 1950s 67.4%, 2020s 52.6% (country means averaged). All-elections means: 70.5% (1950s, 66 elections), 52.7% (2020s, 37). Lowest 2020s: Latvia 2022 31.4, Netherlands 2021 36.9, Israel 2021 38.1. Counts: 842 parliamentary elections in the summary; 1,621 cabinets; 1,616 parties with results in elections.csv, 1,707 rows in parties.csv ("about 1,700"); 9,016 election rows ("about 9,000").
