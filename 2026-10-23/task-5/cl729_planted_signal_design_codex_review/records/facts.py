"""Read only explicitly bound inputs. Never follow secondary citations."""
from bindings import inputs, records, root
from hashlib import sha256
from pathlib import Path
import re

bound = inputs()
allowed = {p: k for k,(p,_) in bound.items()}
def lines(k):
    return bound[k][0].read_text(encoding="utf-8-sig").splitlines()

# For each substantive prose line: owning evidence or companion clause.
# Design choices may lack empirical verification; distinguish these in review.
maps = {
"C01": {3:"13:9 15:1",5:"11:9 08:24",9:"06:11 31:111 23:52",11:"25:216 02:56",13:"07:13 24:5 08:15",15:"07:13 08:15",17:"35:775 39:142 28:162-163",18:"34:192-204 32:71",19:"19:36-38 13:14-17",20:"19:38 37:54 02:30",21:"19:26 31:215 02:31",22:"08:15 13:6",23:"08:17 31:47",24:"08:16 20:32 38:160-168",25:"08:18 24:66 13:8",31:"19:36 02:55",32:"08:15-18",33:"31:76 22:22",34:"32:94 19:38",35:"19:26 02:57",36:"08:20 02:42",37:"25:184 02:51",38:"22:16 25:175",39:"22:30 19:38",43:"19:51-54",44:"24:14-25 02:57",45:"19:51-54 28:200-201",46:"08:15-16 38:260-265",47:"35:59-61 36:195 31:111",48:"02:50",49:"23:52 24:34-45",51:"08:24",55:"02:57",56:"02:38 02:56",57:"31:215 13:17 16:16",58:"02:20 25:216",59:"02:56",61:"02:30 02:38 24:14-25",65:"37:352 02:42",66:"08:20 20:44-50",67:"20:44-50 02:42",71:"12:9-28 13:2-13 14:6-8 15:1",75:"06:9-12 22:30",79:"19:34-38 25:216"},
"C02":{3:"08:24 13:9",5:"06:11 07:13 08:9",7:"08:24 29:1-8 30:50-60",8:"16:16 27:5-14",12:"31:97 22:29 23:86-94",13:"16:16 17:5 17:15 07:13 08:9",14:"32:71 19:35-38",15:"19:43-46",16:"25:58-59 34:69-84",20:"27:9-15 16:16",21:"25:109-130 25:147-154 38:82 31:47",22:"19:43-46 34:118-145",26:"35:759-780 39:142 08:20",27:"34:192-204 32:71",28:"27:44 35:184-205",29:"19:50-52",30:"19:38 37:54",31:"19:26 19:52",32:"08:15 13:6-8",36:"08:15-19 13:2-5",37:"13:6-7",38:"08:18 24:66",39:"20:32 38:160-168",40:"08:19 13:9-10",41:"24:66-76 25:175",42:"08:20 01:65-67 15:1",43:"24:66-76",47:"19:36 25:175-176",48:"08:15-16 36:295-304 38:260-265",49:"36:195 31:111",50:"01:48",51:"25:184",55:"19:36 19:53",56:"24:66 08:18 02:38",57:"24:14-25 01:44",58:"28:200-201",62:"01:11 02:38",63:"25:216 24:5",64:"22:16 24:5",65:"24:14-25 08:15",66:"01:67",70:"30:44-52 38:160-168 39:142",71:"34:69-84 19:43-46",72:"08:24 02:7"}}
with (records / "facts.txt").open("x", encoding="utf-8") as out:
    for doc, mapping in maps.items():
        content = lines(doc)
        for n,refs in mapping.items():
            print(f"\n{doc}:{n} {content[n-1]}", file=out)
            for ref in refs.split():
                k, span = ref.split(":")
                start,*end = map(int,span.split("-"))
                for j,raw in enumerate(lines("C"+k)[start-1:(end or [start])[0]],start):
                    print(f"  C{k}:{j} {raw}",file=out)
        for line in content:
            if not re.match(r"^[AD]\d+ \|",line):
                continue
            tag,kind,target,rest = line.split(" | ",3)
            p = root / target.removeprefix("T5\\")
            if p not in allowed:
                print(tag,"OUTSIDE DISPATCH; receipt only",target,file=out)
                continue
            k = allowed[p]
            if kind in ("line","ruling"):
                n, needle = rest.split(" | contains ",1)
                raw = lines(k)[int(n)-1]
                ok = needle.strip('"').replace(r"\|","|") in raw
                observed = raw
            elif kind == "output":
                pattern,number = rest.removeprefix("regex ").split(" | exactly ")
                hits = [s for s in lines(k) if re.search(pattern,s)]
                ok, observed = len(hits)==int(number), repr(hits)
            elif kind == "sha":
                observed = sha256(p.read_bytes()).hexdigest()
                ok = observed == rest
            else:
                observed = int(p.is_file())
                ok = observed == int(rest)
            print(tag,kind,target,rest,"MATCH" if ok else "DIFFERENCE",observed,file=out)
    timing = re.search(r"G_DIRECT_SET_SECONDS=(\d+) P_DEL_SET_SECONDS=(\d+) SYN_RUN_SECONDS=(\d+) REAL_RUN_SECONDS=(\d+)", "\n".join(lines("C33")))
    g,p,syn,real=map(int,timing.groups())
    for G,P in [(33,27),(23,17),(5,5),(2,2),(0,4)]:
        hours=(G*g+P*p)/3600
        print("cost",G,P,round(hours,3),round(hours*real/syn,3),file=out)
