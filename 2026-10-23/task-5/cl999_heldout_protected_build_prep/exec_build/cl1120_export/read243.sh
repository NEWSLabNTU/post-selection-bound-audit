nvidia-smi --query-gpu=index --format=csv,noheader >/dev/null || exit 2
exec nice -n 19 python3 -I -B -S -c '
import csv,datetime,gzip,hashlib,io,json,re,sys
from pathlib import Path
def check(condition, message):
    if not condition:
        raise ValueError(message)
def sha(b):
    return hashlib.sha256(b).hexdigest()
def bound(path, expected):
    raw = path.read_bytes()
    got = sha(raw)
    print("INPUT", path, "expected", expected, "observed", got, flush=True)
    check(got == expected, "MISMATCH")
    return raw
def recording(r):
    check(re.fullmatch(r"[A-Za-z0-9_.-]+",r), "invalid recording field")
    return r
def export(label, rows):
    raw = "".join(x + "\n" for x in sorted(rows)).encode("ascii")
    print("DATA", label, len(rows), len(rows)-len(set(rows)),sha(raw))
    print(raw.decode("ascii"),end="")
def run():
    print("OBSERVED",datetime.datetime.now(datetime.timezone.utc).isoformat())
    base = Path("/mnt/disk1/thsxw/cl417_exposure")
    p = json.loads(bound(base/"p1/P1_P2_RESULT.json","3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d"))
    index, pin = p["index"]
    check(Path(index).is_absolute() and ".." not in Path(index).parts and not re.search("heldout|confirm|sealed|ho7b|truth",index,re.I), "index path")
    data = bound(Path(index),pin)
    dev = json.loads(bound(base/"tight_wide_01/db_anchor_census_01/inputs/authority.json","288c91256d921160f214aee4122b8e6f7f70b6e9d65dfb3ea214d7cfc691bf22"))
    recs = set()
    n = 0
    with gzip.open(io.BytesIO(data),"rt",encoding="utf-8",newline="") as stream:
        for root, sample, scene, rec, day in csv.reader(stream,delimiter="\t"):
            recs.add(recording(rec))
            n += 1
    keys = []
    for wid, row in dev.items():
        r = recording(row["recording"])
        ts = int(row["actual_anchor_timestamp_us"])
        check(wid == f"{r}|{ts}|ego","dev key differs")
        keys.append(wid)
    print("P1_ROWS",n,"DEV_ROWS",len(dev))
    check(n > 0 and keys,"empty input")
    export("m0",recs)
    export("dev",keys)
    print("END")
try:
    run()
except Exception as exc:
    print("STOP",type(exc).__name__, "MISMATCH" if str(exc)=="MISMATCH" else "input or format",file=sys.stderr)
    sys.exit(1)
'
