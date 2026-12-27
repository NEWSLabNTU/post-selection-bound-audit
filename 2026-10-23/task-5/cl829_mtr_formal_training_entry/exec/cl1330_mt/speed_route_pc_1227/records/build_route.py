from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import difflib
previous=mt/'speed_join_pc_1227'/'join27.py'
data=previous.read_bytes()
ck('previous',sha(data),'ced961086992e4bfd9d5887b623d532d075e183f16beab7b97577035e1d37e13')
old=data.decode('utf8')
patched=old
adapter="def _route_files(admin, role, root, seeds, owners, spare_pin):\n    \"\"\"Only logical paths, for one already authenticated batch. No filesystem or data calls.\n    owners and spare_pin are independent commitments from the original trusted lease,\n    never pins derived by the caller from a proposed directory at read time.\n    \"\"\"\n    import hashlib\n    import json\n    import re\n    from pathlib import PurePosixPath\n\n    def require(valid, reason):\n        if not valid:\n            raise ValueError(reason)\n\n    def path(value):\n        require(type(value) is str and \"\\0\" not in value and \"\\\\\" not in value, \"path\")\n        p = PurePosixPath(value)\n        require(p.anchor == \"/\" and len(p.parts) > 1 and \"..\" not in p.parts\n                and str(p) == value, \"path\")\n        return p\n\n    def pin(h):\n        return type(h) is str and re.fullmatch(\"[0-9a-f]{64}\", h) is not None\n\n    def commitment(v):\n        raw = json.dumps(v, allow_nan=False, ensure_ascii=False, separators=(\",\", \":\")).encode(\"utf8\")\n        return hashlib.sha256(raw).hexdigest()\n\n    require(admin[\"role\"] == role and admin[\"root\"] == root and\n            pin(admin[\"release\"]) and pin(admin[\"administrative\"]), \"batch\")\n    batch = [role, root, admin[\"release\"], admin[\"administrative\"]]\n    main = path(root)\n    spare = None\n    if admin.get(\"approved_spare\") is not None:\n        run = admin.get(\"run\")\n        require(type(run) is str and run not in (\"\", \".\", \"..\") and \"/\" not in run and\n                \"\\\\\" not in run and \"\\0\" not in run, \"run\")\n        base = path(admin[\"spare_root\"])\n        spare = path(admin[\"approved_spare\"])\n        require(spare == base/run and spare != main and pin(spare_pin) and\n                commitment([\"spare-v1\", batch, str(base), run]) == spare_pin, \"spare\")\n    entries = admin[\"entries\"]\n    require(type(entries) is list and tuple(x[\"seed\"] for x in entries) == seeds and\n            len(set(seeds)) == len(seeds) and seeds and type(owners) is dict, \"seeds\")\n    number = r\"(?:0[1-9]|[1-9][0-9]+)\"\n    kinds = (\"F_statistics\", \"F_acted\", \"F_product\")\n    routed = {}\n    for x in entries:\n        seed = x[\"seed\"]\n        state = x[\"handed\"]\n        require(type(seed) is int and type(state[\"seed\"]) is int and state[\"seed\"] == seed and\n                pin(x[\"evidence\"]) and x[\"latest_complete\"] is True, \"seed\")\n        folders = x[\"folders\"]  # HANDED.folders, sibling of HANDED.handed\n        require(type(folders) is list and folders and len(set(folders)) == len(folders), \"folders\")\n        bucket = \"records_%d\" % seed\n        first = path(folders[0])\n        m = re.fullmatch(\"stage_(\" + number + \")\", first.name)\n        require(first.parent == main/bucket and m is not None, \"stage\")\n        stage = m[1]\n        suffix = \"\" if stage == \"01\" else \"_of_\" + stage\n        for raw in folders[1:]:\n            folder = path(raw)\n            require(folder.parent == main/bucket or\n                    (spare is not None and folder.parent == spare/bucket), \"finish-root\")\n            require(re.fullmatch(\"finish_\" + number + suffix, folder.name) is not None,\n                    \"finish-stage\")\n        r = state[\"receipts\"]\n        require(set(x[\"final\"]) == set(kinds), \"arms\")\n        bindings = []\n        for arm in kinds:\n            candidates = [n for n in r if n == arm or n.startswith(arm + \"_\")]\n            require(candidates and all(re.fullmatch(arm + r\"(?:_(?:[2-9]|[1-9][0-9]+))?\", n)\n                                       for n in candidates), \"versions\")\n            last = max(candidates, key=lambda n:(len(n), n))\n            item = x[\"final\"][arm]\n            require(item[\"name\"] == last and pin(r[last]) and item[\"sha256\"] == r[last] and\n                    type(item[\"copies\"]) is int and item[\"copies\"] == 1, \"member\")\n            require(item[\"folder\"] in folders, \"not-handed\")\n            folder = path(item[\"folder\"])\n            bindings.append([arm, last, r[last], str(folder), 1])\n            routed[seed,arm] = (last, str(folder/last), r[last])\n        # One folder is unambiguous after acceptance of this exact handoff.\n        # For several, require the custodian's independent one-location-per-member proof.\n        if len(folders) > 1 or str(seed) in owners:\n            h = owners.get(str(seed))\n            require(pin(h) and commitment([\"members-v1\", batch, seed, x[\"evidence\"],\n                                           folders, bindings]) == h, \"ownership\")\n    # No fetch callback exists here. A bad last entry cannot disclose an earlier path.\n    return routed\n"
def change(a,b):
    global patched
    ck('single edit '+a.splitlines()[0],patched.count(a),1)
    patched=patched.replace(a,b)
change('HERE/"reduce_join.py"', 'MT/"speed_join_pc_1227"/"reduce_join.py"')
change('def projection(s, p, parent, k, admin):',
       adapter+'\n'+'def projection(s, p, parent, k, admin, owners, spare_pin):')
change('    entries, states, files = [], {}, {}', '    entries, states = [], {}')
change('    for x in admin["entries"]:', '''    files = _route_files(admin, role, s.ROOTS[k], seeds, owners, spare_pin)
    for x in admin["entries"]:''')
change('''            # Exact pre-authorized folder only. Never search other folders.
            folder = absolute(item["folder"])
            need(folder.name == "records_%d" % seed)
            need(str(folder.parent) == admin["root"] or
                 (admin.get("approved_spare") is not None and
                  str(folder.parent) == admin["approved_spare"]))
            files[seed,a] = (n, str(folder/n), r[n])''',
       '''            need(files[seed,a][0] == n and files[seed,a][2] == r[n])''')
change('            case, states, files = projection(s,p,parent,k,admin)',
       '''            case, states, files = projection(s,p,parent,k,admin,
                    lease.get("location_pins",{}).get(role,{}),
                    lease.get("spare_pins",{}).get(role))''')
def put(target,raw):
    with target.open('xb') as f:f.write(raw)
    ck(target.name,sha(target.read_bytes()),sha(raw))
put(home/'join_route27.py',patched.encode('utf8'))
put(rec/'route.diff',''.join(difflib.unified_diff(old.splitlines(True),patched.splitlines(True),
                       fromfile='speed_join_pc_1227/join27.py',tofile='speed_route_pc_1227/join_route27.py')).encode('utf8'))
ck('previous after',sha(previous.read_bytes()),sha(data))
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
