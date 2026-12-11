from pathlib import Path
import json, re, sys

here = Path(__file__).resolve().parent
base = here.parents[2] / "cl447_wayformer_train_h5_build"
def lines(p):
    return p.read_text(encoding="utf-8-sig").splitlines()
def equal(label, found, expected):
    print(label, "observed=",repr(found),"expected=",repr(expected))
    return found == expected
def trial(label, a, b, changed):
    assert equal(label,a,b)
    assert not equal(label+" one-field counterexample",changed,b)
def disk_rows(raw, parts):
    indices = [i for i,s in enumerate(raw) if s.startswith("PART ")]
    parsed = {}
    for i in indices:
        field = raw[i+2].split() if i+2<len(raw) else []
        if len(field)==6 and all(x.isdigit() for x in field[1:4]) and field[4].endswith("%"):
            parsed[raw[i][5:]]=raw[i+2]
    return parsed
if sys.argv[1]=="quotes":
    for raw in lines(here/"quotes.jsonl"):
        q=json.loads(raw)
        source=lines(base/q["source"])[q["line"]-1]
        trial(q["item"]+" "+str(q["line"]),q["quote"],source,q["quote"]+"X")
else:
    roots=json.loads((here/"historical_roots.json").read_text())
    for host,parts in [("243",["/mnt/disk1"]),("241",["/mnt/evo","/home"]),("142",["/tmp3"])]:
        raw=lines(here/f"stdout_{host}.txt")
        assert "SURVEY_END" in raw
        scanned=[s.split("\t")[1:] for s in raw if s.startswith("ROOT\t")]
        assert len(scanned)==len(roots[host])
        for (batch,path,n),(bid,actual,status) in zip(roots[host],scanned):
            assert bid==batch and status in ("directory","missing","other")
            trial(host+" "+batch,path,actual,path+"X")
        rows=disk_rows(raw,parts)
        assert equal("S5 partitions "+host,list(rows),parts)
        for p,line in rows.items():
            print(host,p,line)
            assert not equal("S5 removed row "+p,list(disk_rows([s for s in raw if s!=line],parts)),parts)
