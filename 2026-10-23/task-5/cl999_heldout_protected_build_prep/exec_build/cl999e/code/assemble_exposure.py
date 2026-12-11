"""CL999E steps 5-6 on 243: the four vehicle-day flags and the exposure file read by the apply code.
usage: python -I -B assemble_exposure.py CENSUS_RUN ATTRIBUTES DEV_REGISTRY OUT_JSON
  DEV_REGISTRY  development_v2_full_recordings.csv (digest 8998cbaa, the dev census input)
  CENSUS_RUN  the held-out census run of ho7b_db_anchor_census.py (SAFE_HIT_KEYS.json, SAFE_WINDOW_AND_DAY_STATES.json.gz,
              inputs/window_attributes.csv); the copy's digest is taken from the copy in CENSUS_RUN
  ATTRIBUTES  the 241 attribute file (digest c4add5b3 checked here as well)
  OUT_JSON    the exposure file to write (must not exist)
Flags per (city, vehicle_day) of the attribute file (registration 8.2; design item 5 and the 11-20 12:19 ruling):
  vehicle_seen_dev               vehicle number of the day appears among the dev registry's vehicle days
  vehicle_seen_training          vehicle number appears among the bound training pool registry's vehicle days
  date_seen_dev                  date appears among the dev registry's vehicle days
  same_city_date_seen_training   existence rule: a training-pool recording of the same date with the same certified
                                 city -> true; else a same-date recording with an uncertified city -> null
                                 (undetermined); else false. A held-out day whose city is not certified -> null.
Vehicle number and date come from the vehicle_day field (YYYY.MM.DD_veh-N); a field not of that form -> null.
Hit keys use list m0 only (original formal training list). Prints counts and digests only, never keys or names.
Self-checks (all must hold, else exit 3 and nothing is written): tight hits within wide hits within the 4817 windows;
daily_flags days equal the attribute (city, vehicle_day) set; m0 hit keys equal the windows whose m0 state is 1;
plus two must-fail self-tests of the same checks (one day dropped; one key outside the universe) that must fail.
"""
import collections, csv, gzip, hashlib, io, json, re, sys
from pathlib import Path

RUN, ATTR, DEVREG, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
PROJECT = Path("/mnt/disk1/thsxw/cl417_exposure")
HO_LIST = Path("/mnt/disk1/thsxw/unitraj_av2_v1/cl999_heldout_build/inputs/list.csv")
SHA = {"attributes": "c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430",
       "list": "e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494",
       "dev_registry": "8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df",
       "p1": "3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d"}
CERT = {"inferred_from_archive_name", "inferred_from_unique_vehicle_in_city_archives"}
CITIES = {"las_vegas", "boston", "pittsburgh", "singapore"}
DAY = re.compile(r"^(\d{4}\.\d{2}\.\d{2})_veh-(\d+)$")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def rows(path, want):
    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != want:
        raise SystemExit("STOP: digest differs for an input")
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))


def parts(day):
    m = DAY.match(day)
    return (m.group(1), m.group(2)) if m else (None, None)


def certified(row):
    return row["city"] if row["city_status"] in CERT and row["city"] in CITIES else None


def checks(tight, wide, universe, flag_days, attr_days, states, m0_tight, m0_wide):
    return {"tight within wide": set(tight) <= set(wide), "wide within the windows": set(wide) <= universe,
            "daily_flags days equal attribute days": flag_days == attr_days,
            "tight hits equal state-1 windows": set(m0_tight) == {k for k, v in states["tight"].items() if v == 1},
            "wide hits equal state-1 windows": set(m0_wide) == {k for k, v in states["wide"].items() if v == 1}}


attrs = rows(ATTR, SHA["attributes"])
if sha(RUN / "inputs/window_attributes.csv") != SHA["attributes"]:
    raise SystemExit("STOP: census run attribute file differs")
holist = {r["vehicle_day"]: r for r in rows(HO_LIST, SHA["list"])}
dev_reg = rows(DEVREG, SHA["dev_registry"])
p1 = json.loads(Path(PROJECT / "p1/P1_P2_RESULT.json").read_bytes())
if sha(PROJECT / "p1/P1_P2_RESULT.json") != SHA["p1"]:
    raise SystemExit("STOP: P1 result digest differs")
train_reg = rows(PROJECT / "p1/work/train_pool_v2_recordings.csv", p1["inputs"]["train_pool_v2_recordings.csv"])
hits = json.loads((RUN / "SAFE_HIT_KEYS.json").read_bytes())
st = json.loads(gzip.decompress((RUN / "SAFE_WINDOW_AND_DAY_STATES.json.gz").read_bytes()))
copy_sha = sha(RUN / "ho7b_db_anchor_census.py")

universe = {r["window_id"] for r in attrs}
if len(universe) != len(attrs) or len(attrs) != 4817:
    raise SystemExit("STOP: window universe is not 4817 distinct windows")
attr_days = {(r["city"], r["vehicle_day"]) for r in attrs}
states = {lvl: {k: v["m0"] for k, v in st[lvl]["windows"].items()} for lvl in ("tight", "wide")}
if any(set(states[lvl]) != universe for lvl in states):
    raise SystemExit("STOP: census window states do not cover exactly the attribute windows")

dev_veh = {parts(r["vehicle_day"])[1] for r in dev_reg} - {None}
dev_dates = {parts(r["vehicle_day"])[0] for r in dev_reg} - {None}
tr_veh = {parts(r["vehicle_day"])[1] for r in train_reg} - {None}
tr_by_date = collections.defaultdict(list)
for r in train_reg:
    tr_by_date[parts(r["vehicle_day"])[0]].append(certified(r))
unparsed = sum(parts(r["vehicle_day"])[0] is None for r in dev_reg + train_reg)

flags = []
for city, day in sorted(attr_days):
    date, veh = parts(day)
    if date is None:
        f = dict.fromkeys(("vehicle_seen_dev", "vehicle_seen_training", "date_seen_dev", "same_city_date_seen_training"))
    else:
        own = certified(holist[day]) if holist[day]["city"] == city else None
        cands = tr_by_date.get(date, [])
        if own is None:
            same = None
        elif own in cands:
            same = True
        elif None in cands:
            same = None
        else:
            same = False
        f = {"vehicle_seen_dev": veh in dev_veh, "vehicle_seen_training": veh in tr_veh,
             "date_seen_dev": date in dev_dates, "same_city_date_seen_training": same}
    flags.append(dict(day=[city, day], **f))

tight, wide = sorted(hits["tight"]["m0"]), sorted(hits["wide"]["m0"])
flag_days = {tuple(f["day"]) for f in flags}
ok = checks(tight, wide, universe, flag_days, attr_days, states, tight, wide)
bad_day = checks(tight, wide, universe, set(sorted(flag_days)[1:]), attr_days, states, tight, wide)
bad_key = checks(tight + ["x|0|ego"], wide, universe, flag_days, attr_days, states, tight, wide)
for name, v in ok.items():
    print("check %s: %s" % (name, "yes" if v else "no"))
print("must-fail self-test, one day dropped: %s" % ("FAIL as required" if not all(bad_day.values()) else "PASSED (wrong)"))
print("must-fail self-test, one key outside: %s" % ("FAIL as required" if not all(bad_key.values()) else "PASSED (wrong)"))
if not all(ok.values()) or all(bad_day.values()) or all(bad_key.values()):
    print("EXPOSURE CHECK: FAIL"); sys.exit(3)

coverage = {}
by_day = {r["window_id"]: r["vehicle_day"] for r in attrs}
for lvl in ("tight", "wide"):
    c = collections.Counter(states[lvl].values())
    days = {s: len({by_day[k] for k, v in states[lvl].items() if v == s}) for s in (1, 0, None)}
    coverage[lvl] = {"windows": {"verified_hit": c[1], "verified_no_hit": c[0], "undetermined": c[None], "total": len(universe)},
                     "vehicle_days_with": {"verified_hit": days[1], "verified_no_hit": days[0], "undetermined": days[None]},
                     "vehicle_days_total": len({by_day[k] for k in universe})}
    print("%s windows: verified_hit %d, verified_no_hit %d, undetermined %d; vehicle days with a window in each state: %d, %d, %d"
          % (lvl, c[1], c[0], c[None], days[1], days[0], days[None]))
for name in ("vehicle_seen_dev", "vehicle_seen_training", "date_seen_dev", "same_city_date_seen_training"):
    c = collections.Counter(f[name] for f in flags)
    print("flag %s: true %d, false %d, unknown %d" % (name, c[True], c[False], c[None]))
# Observation only (does not change the flags): the recordings of the original formal list m0 (P1 index) against
# the training pool registry, and how many days would change their two training flags if m0 recordings were used.
idx_path, idx_sha = p1["index"]
if sha(idx_path) != idx_sha:
    raise SystemExit("STOP: P1 index digest differs")
with gzip.open(idx_path, "rt", encoding="utf-8", newline="") as h:
    m0_recs = {rec for _r, _s, _sc, rec, _d in csv.reader(h, delimiter="\t")}
pool = {r["recording_id"]: r for r in train_reg}
m0_rows = [pool[r] for r in m0_recs if r in pool]
m0_veh = {parts(r["vehicle_day"])[1] for r in m0_rows} - {None}
m0_by_date = collections.defaultdict(list)
for r in m0_rows:
    m0_by_date[parts(r["vehicle_day"])[0]].append(certified(r))
changed = 0
for f in flags:
    date, veh = parts(f["day"][1])
    if date is None:
        continue
    own = certified(holist[f["day"][1]])
    c = m0_by_date.get(date, [])
    alt = None if own is None else True if own in c else None if None in c else False
    changed += (veh in m0_veh) != f["vehicle_seen_training"] or alt != f["same_city_date_seen_training"]
print("observation: pool recordings %d; m0 recordings %d; m0 recordings within the pool %d; days whose training flags "
      "would differ under m0 recordings %d" % (len(pool), len(m0_recs), len(m0_rows), changed))
print("vehicle days in daily_flags %d; registry vehicle days not of the form YYYY.MM.DD_veh-N: %d" % (len(flags), unparsed))

body = {"schema": "cl999e-ho7b-exposure-v1", "source": "cl999e_ho7b_exposure_census", "pipeline_sha256": copy_sha,
        "exclusion_list": "m0", "daily_flags": flags, "tight_hit_keys": tight, "wide_hit_keys": wide,
        "tight_undetermined_keys": sorted(k for k, v in states["tight"].items() if v is None),
        "wide_undetermined_keys": sorted(k for k, v in states["wide"].items() if v is None),
        "coverage": coverage,
        "inputs": {"attributes_sha256": SHA["attributes"], "list_sha256": SHA["list"], "dev_registry_sha256": SHA["dev_registry"],
                   "training_pool_registry_sha256": p1["inputs"]["train_pool_v2_recordings.csv"],
                   "safe_hit_keys_sha256": sha(RUN / "SAFE_HIT_KEYS.json"),
                   "window_and_day_states_sha256": sha(RUN / "SAFE_WINDOW_AND_DAY_STATES.json.gz"),
                   "assembler_sha256": sha(Path(__file__))}}
data = (json.dumps(body, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(",", ":")) + "\n").encode("utf-8")
with OUT.open("xb") as f:
    f.write(data)
print("EXPOSURE CHECK: PASS; exposure file bytes %d sha256 %s" % (len(data), hashlib.sha256(data).hexdigest()))
