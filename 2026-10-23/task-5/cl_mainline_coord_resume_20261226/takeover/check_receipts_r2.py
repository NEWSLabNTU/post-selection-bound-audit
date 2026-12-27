"""Read the named local administrative files and delivered tables only. No imports from experiments."""
import datetime as dt, hashlib, io, json, re, tarfile
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP, ROUND_FLOOR, ROUND_CEILING

def fmt(s,how=ROUND_HALF_UP,precision=3):
    return str(Decimal(s).quantize(Decimal(1).scaleb(-precision),rounding=how))
home = Path(__file__).resolve().parent
root = home.parents[1]

def sha(b):
    return hashlib.sha256(b).hexdigest()

def text(k):
    return data[k].decode("utf-8-sig").replace("\r\n", "\n")

def must(cond, key):
    if not cond:
        raise ValueError(key)

def only(seq, key):
    rows=list(seq)
    must(len(rows)==1, (key,len(rows)))
    return rows[0]

def lookup(k, prefix):
    return only((x for x in text(k).splitlines() if x.startswith(prefix)), prefix)

pin = json.loads((home / "sources.json").read_text(encoding="utf-8-sig"))
data = {}
print("Start",dt.datetime.now().astimezone().isoformat())
for key, (name, digest) in pin.items():
    buf = (root / name).read_bytes()
    must(sha(buf)==digest,key)
    data[int(key[1:])]=buf
print("Local bindings",len(data))
for k, r in [(3,4), (41,48), (42,49), (50,51)]:
    lines=text(r).strip().splitlines()
    must(sha(data[k]) in text(r) and lines[-1]=="RESULT: PASS",("adjacent",k))
    print("Receipt for",k,lookup(r,"claims: "))

read=text(5)
release=json.loads(text(14))
programs=release["code"]
expected=sha((json.dumps(programs,sort_keys=True,separators=(',',':'))+"\n").encode())
must(len(programs)==81 and "observed "+expected+" | expected "+expected in read, "candidate")
must(sha(data[58])+" *rehearsal/read54.py" in text(59),"predeclared reader")
must("windows 5858 | with a replacement 3247" in read and read.strip().endswith("NOT AS ASKED 0 []"),"test report")
for part in ["the exits | observed", "the stops | observed []", "the two records are there, at the first try | observed ['F_gain', 'F_pick']", "replacements 2996460 |", "acceptance | observed (0, 'F ACCEPTED, C accepted')"]:
    must(read.count(part)==2,part)
numbers=json.loads(text(55))
must(set(numbers)=={"planted","blank"},"arms")
for case, line in numbers.items():
    for name in ["gain_at_choice","gain_all","gain_ceval"]:
        must(0<=line[name]<1e-7, (case,name))
    for arm in ["W2","W4","W1"]:
        p,lo,hi = line["band"][arm]
        must(lo<=p<=hi, (case,arm))
        if arm!="W1": must((lo>0 if case=="planted" else lo<=0<=hi), (case,arm))
    must(abs(line["band"]["W4"][0]+line["band"]["W2"][0]-line["band"]["W1"][0])<1e-9,case)
    print("MTR WOMD",case,"W4, W2",line["band"]["W4"],line["band"]["W2"])
seen=set()
for line in text(56).splitlines():
    path,vals=line.split(' ',1)
    q=json.loads(vals)
    must(q["windows"]==q["apart_windows"]==5858 and q["unequal"]==0 and q["below_a_hundredth"] is True, path)
    must(max(map(abs,q["apart_mm"].values()))<1e-9 and abs(q["apart_feature"])<1e-12,path)
    seen.add(path)
must(seen=={f"run/{case}/root/admin/PRELABEL_2026100{i}.json" for case in numbers for i in [6,7,8]},"prelabel")
print("MTR WOMD 81 programs, made-up targets only for 06, two sets of three rehearsal prelabels, 2996460 replacements each. No true scoring.")

must("RUN_RC 0" in text(60).splitlines() and "SELFTEST 18/18 PASS" in text(60) and sha(data[61]) in lookup(60,"PROGRAM b2_item4b_01.py "), "speed program")
must(len(re.findall("^TEST PASS",text(62),re.M))==33 and text(62).strip().endswith("ALL PASS"),"tests")
must("OLD_I4_LINES 465 NEW_I4_LINES 474" in text(63) and "OLD_LINES_MISSING_OR_CHANGED_IN_NEW 0" in text(63) and text(63).strip().endswith("RESULT PASS"),"part A")
must(lookup(60,"OPEN_CHECK ")=="OPEN_CHECK opened=75 truth_word_paths=0 journal_paths=0 stream_paths=0","open")
opened=lookup(60,"OPEN_FORMAL_V1 ").split()
must(opened[1:3]==["n=4","converted=0"] and len(opened)==7 and opened[3].endswith("/FEATURES_WOMD_HISTORY.csv") and all(a.endswith(f"ledger_2026100{i}/ACTION_IDENTITIES.jsonl") for i,a in enumerate(opened[4:],6)), "guard")
must(len(set(re.findall("^PROBE refused .+$",text(60),re.M)))==9, "guard examples")
must(lookup(60,"I4B_SPEED Wayformer ").endswith("condition_4_stop no_speed_read") and not re.search("^I4B_LAYER Wayformer ",text(60),re.M), "condition 4")
for m,n in (("NDPNet",3247),("AutoBot",4972)):
    for s in (6,7,8):
        row=lookup(60,f"I4B_CHECK {m} 2026100{s} P3_counts ")
        stored,again=re.search(r"stored(?:_eval)?=([\d,]+) recomputed=([\d,]+) match=yes",row).groups()
        must(stored==again and sum(map(int,stored.split(",")[-3:]))==5858, m)
    a,b,c=re.search(r" counts=([\d,]+) replaceable_counts=([\d,]+) moved_if_the_cuts_included_the_outer_fold=(\d+)",lookup(60,"I4B_LAYERS "+m+" ")).groups()
    counts=list(map(int,a.split(',')))
    repl=list(map(int,b.split(',')))
    must(len(counts)==len(repl)==10 and sum(counts)==5858 and sum(repl)==n and f"| {m} | {a} | {b} | {c} |" in text(42),m)
    eligible=0
    for i in range(5):
        cuts=lookup(60,f"I4B_CUTS {m} fold={i} ")
        k,vec=re.search(r"eligible=(\d+) cuts=([\d.,e+-]+)",cuts).groups()
        v=list(map(float,vec.split(",")))
        must(len(v)==9 and sorted(v)==v and f"| {m} | {i} | {k} | "+", ".join(fmt(x,precision=4) for x in vec.split(","))+" |" in text(42),(m,i,"cuts"))
        eligible+=int(k)
    must(eligible==4*n, (m,"eligible"))
    for i,count in enumerate(counts):
        r=lookup(60,f"I4B_LAYER {m} v{i} n={count} ")
        vals=re.findall(r" (\S+?)=([-+.\deE]+) A95=([-+.\deE]+),([-+.\deE]+)",r)
        must([f[0] for f in vals]==["E","B","inc:C|F0","inc:CG|F0","inc:N6|F0","inc:M1","inc:S|F0","S-CG|F0"], (m,i,"column"))
        cells=" | ".join(f"{fmt(pt)} [{fmt(lo,ROUND_FLOOR)}, {fmt(hi,ROUND_CEILING)}]" for _,pt,lo,hi in vals)
        must(f"| v{i} | {count} | {cells} |" in text(42), (m,i,"point and band"))
    print("Speed",m,"3 P3 matches, 5 folds x 9 cut points, 10 x 8 points and bands checked at report precision. Counts",sum(counts),sum(repl))
print("Speed check done. No original AutoBot decile counts. Wayformer stopped at 4. Four formal files, 9 refusal probes. No access to restricted table.")

meta=json.loads(text(64))
must((meta["n"],meta["host"],meta["rc"])==(12665,"10.4.42.241",0),"ssh")
must(len(data[66])==0 and meta['stderr_sha256']==sha(data[66]) and meta['stdout_sha256']==sha(data[65]),"streams")
must(text(67)==text(68) and sha(data[68])==meta["request_sha256"],"launcher")
must(text(7).split("[ssh_log]")[0].rstrip("\n")==text(65).rstrip("\n") and text(7).strip().endswith("[ssh_log] #12665 host=10.4.42.241 rc=0"), "stdout")
# Read only the named source members from the deployment command in memory.
blob=bytes.fromhex(text(68).split("<<'EOF_P'\n")[1].split("\nEOF_P")[0])
must(sha(blob)+"  pack.tar.gz" in text(68),"tar hash")
members={"SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md":26, "OWNER_WORDS.txt":74,"JUDGEMENT.md":75,"check_signed.py":73,"fill_signatures.py":72,"ACCEPTANCE_PLAN_SIGN.md":76,"ACCEPTANCE_PLAN_SIGN_REAL.md":71,"PRE_RUN_SHA_sign_real.txt":70}
with tarfile.open(mode="r:gz",fileobj=io.BytesIO(blob)) as tf:
    must(sorted(tf.getnames())==sorted('in/'+name for name in members),"inputs")
    for name, key in members.items():
        ent=tf.getmember("in/"+name)
        must(ent.isfile() and tf.extractfile(ent).read()==data[key],name)
for line in text(70).splitlines():
    d,n=line.split(' *')
    must(sha(data[members[n]])==d,n)
outs=[]
for s in ['06','07']:
    seed="202610"+s
    sub=[z for z in text(7).splitlines() if z.startswith("PASS "+seed+" ")]
    for r in ["R1","R2","R3","R4","R5"]:
        must(any(" "+r+" " in z for z in sub),(seed,r))
    must(sum("must refuse:" in z for z in sub)==12, (seed,"negative checks"))
    must(any("the whole precondition check of the entry takes it, no scoring" in z for z in sub),seed)
    for line in ["SIGN "+seed+" REAL PASS","RC fill "+s+" 0","RC check "+s+" 0"]:
        must(text(7).splitlines().count(line)==1,line)
    for stem in ("ORDER_OWNER","ORDER_RULING","PACKING_OWNER","PACKING_RULING"):
        def digest(tag):
            return only(re.findall("^"+tag+" "+seed+r" ([a-f0-9]{64}) "+stem+r"_SIGNED\.json$",text(7),re.M), (seed,stem,tag))
        d=digest("FILE")
        must(d==digest("SIGNED_FILE"),(seed,stem))
        outs.append(d)
must(len(set(outs))==8,"separate dispositions")
print("MTR nuPlan 12665 command, payload of eight inputs, stdout, error and exit verified.",meta['end'])
print("06/07 fill and check rc=0. 8 signed-file digest pairs. 12 negative R4/R5 checks per seed. Preconditions only.")
print("End",dt.datetime.now().astimezone().isoformat())
print("PASS")
