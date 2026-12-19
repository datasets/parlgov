"""Build data/*.csv from the ParlGov 2024 stable release files in archive/ (Harvard Dataverse, CC0).
    python3 scripts/build.py        (standard library only)

  data/elections.csv          view_election: party results in parliamentary and European Parliament elections
  data/cabinets.csv           view_cabinet: cabinets and the parties in them
  data/parties.csv            view_party: parties, party families and left-right positions
  data/two-party-share.csv    our summary: combined vote share of the two biggest parties in each
                              parliamentary election (ParlGov's 'none', 'no-seat', 'one-seat' and 'etc'
                              rows, which group independents and small parties, are not counted as parties)
The three ParlGov views are copied with values unchanged (LF line endings, surrounding spaces trimmed). The build stops if a header changes.
"""
import collections, csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "archive"
HEADERS = {
    "view_election": "country_name_short,country_name,election_type,election_date,vote_share,seats,seats_total,party_name_short,party_name,party_name_english,left_right,country_id,election_id,previous_parliament_election_id,previous_cabinet_id,party_id",
    "view_cabinet": "country_name_short,country_name,election_date,start_date,cabinet_name,caretaker,cabinet_party,prime_minister,seats,election_seats_total,party_name_short,party_name,party_name_english,left_right,country_id,election_id,cabinet_id,previous_cabinet_id,party_id",
    "view_party": "country_name_short,country_name,party_name_short,party_name_english,party_name,party_name_ascii,family_name_short,family_name,left_right,state_market,liberty_authority,eu_anti_pro,cmp,euprofiler,ees,castles_mair,huber_inglehart,ray,benoit_laver,chess,country_id,party_id,family_id",
}
OUT = {"view_election": "elections.csv", "view_cabinet": "cabinets.csv", "view_party": "parties.csv"}
GROUPED = {"none", "no-seat", "one-seat", "etc"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


for view, header in HEADERS.items():
    src = A / f"{view}.csv"
    first = src.open(encoding="utf-8").readline().strip()
    if first != header:
        fail(f"{view}: header changed")
    # Copied with LF line endings and surrounding spaces trimmed from text cells; values otherwise unchanged.
    with open(src, encoding="utf-8", newline="") as fin, open(ROOT / "data" / OUT[view], "w", newline="") as fout:
        w = csv.writer(fout, lineterminator="\n")
        for row in csv.reader(fin):
            w.writerow([c.strip() for c in row])

elections = collections.defaultdict(list)
for x in csv.DictReader(open(A / "view_election.csv", encoding="utf-8")):
    if x["election_type"] == "parliament" and x["vote_share"] and x["party_name_short"] not in GROUPED:
        elections[(x["country_name"], x["election_date"], x["election_id"])].append(float(x["vote_share"]))
rows = []
for (country, date, eid), shares in sorted(elections.items()):
    top = sorted(shares, reverse=True)
    rows.append({"country": country, "election_date": date, "year": date[:4], "election_id": eid,
                 "largest_party_share": round(top[0], 2), "top_two_share": round(sum(top[:2]), 2), "parties_listed": len(top)})
with open(ROOT / "data" / "two-party-share.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(f"copied 3 views; data/two-party-share.csv: {len(rows)} elections")
