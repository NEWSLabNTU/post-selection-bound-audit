"""PC-only MTR WOMD candidate. No CLI, station transport, grant issuer, log or output file.
A separately approved single-use authority owns all identities, file rights and acks.
Its acquisition atomically retires a whole run, including every failure path.
"""
import hashlib
import json
import math
import os
from pathlib import Path, PurePosixPath
import stat
from types import ModuleType

HERE = Path(__file__).resolve().parent
MT = HERE.parent
CODE = (("speed", MT/"speed_pc_1227"/"speed27.py", "40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0"),
        ("segments", MT/"speed_pc_1227"/"segments01"/"segments.py", "2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09"),
        ("reduce", HERE/"reduce_join.py", "1deacf02b8945df96654d2b7e52a79e94a626953beb49937bdaa8d1780b8a29f"))
SCOPE = "MTR-WOMD-b01-run1-speed-aggregate"
KINDS = ("F_statistics", "F_acted", "F_product")

class Stop(Exception):
    pass

def need(ok):
    if not ok:
        raise Stop()

def sha(x):
    return hashlib.sha256(x).hexdigest()

def wire(o):
    return json.dumps(o, ensure_ascii=False, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf8")

def load_code():
    modules = {}
    for name, path, expected in CODE:
        need(path.resolve(strict=True) == path)
        raw = path.read_bytes()
        need(sha(raw) == expected)
        compiled = compile(raw, str(path), "exec")
        if name == "reduce":
            modules[name] = compiled
        else:
            m = ModuleType(name)
            m.__file__ = str(path)
            exec(compiled, m.__dict__)
            modules[name] = m
    return modules["speed"], modules["segments"], modules["reduce"]

def bind(post, segments, patch):
    # All original globals, except the two qualified functions and the witness.
    env = dict(vars(post), post=post, segments=segments)
    exec(patch, env)
    return env

def absolute(name):
    p = PurePosixPath(name)
    need(type(name) is str and p.is_absolute() and p.anchor == "/" and
         ".." not in p.parts and str(p) == name and len(p.parts) > 1)
    return p

class ReadOnly:
    """Optional local POSIX backend inside custody only. No default authorization.
    authorize() must check the current capability, exact route and pin, count it once
    and return the independently approved owner uid. No discovery, fallback or retry.
    """
    def __init__(self, authorize):
        self.authorize = authorize

    def take(self, ticket, logical, name, expected):
        need(os.name == "posix" and hasattr(os, "O_NOFOLLOW"))
        owner = self.authorize(ticket, logical, name, expected)
        need(type(owner) is int and owner >= 0)
        path = absolute(name)
        flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC
        parent = os.open("/", flags | os.O_DIRECTORY)
        try:
            for part in path.parts[1:-1]:
                child = os.open(part, flags | os.O_DIRECTORY, dir_fd=parent)
                os.close(parent)
                parent = child
            def ident(s):
                need(stat.S_ISREG(s.st_mode) and s.st_uid == owner and s.st_nlink == 1)
                return (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_mode)
            def at_path():
                return ident(os.stat(path.name, dir_fd=parent, follow_symlinks=False))
            before = at_path()
            fd = os.open(path.name, flags | os.O_NONBLOCK, dir_fd=parent)
            with os.fdopen(fd, "rb", buffering=0) as f:
                need(ident(os.fstat(fd)) == before)
                data = f.read()
                need(ident(os.fstat(fd)) == before)
            need(at_path() == before and len(data) == before[2] and sha(data) == expected)
            return data
        finally:
            os.close(parent)

def projection(s, p, parent, k, admin):
    # The external projection MUST be independently pinned. No probing administrative files.
    role = s.CASES[k]
    need(admin["role"] == role and admin["root"] == s.ROOTS[k])
    need(admin["parent"] == s.asdict(parent) and admin["proof_complete"] is True)
    need(admin["exited"] is True and admin["unresolved_HOLD"] == [])
    # Only a pre-admitted disposition. No access to the HELD document or additional tables.
    if k == 2:
        need(admin["joint"] == dict(attempt="joint/a01", exited=True, exit_rc=0,
                                    acceptance=2, disposition="HELD"))
    else:
        need(admin["joint"] is None)
    entries, states, files = [], {}, {}
    seeds = s.SEEDS if k == 2 else s.SEEDS[:1]
    need(tuple(x["seed"] for x in admin["entries"]) == seeds)
    for x in admin["entries"]:
        seed = x["seed"]
        need(x["exited"] is True and x["open"] == [] and x["latest_complete"] is True)
        # Historical label reads are not pending work. No label capability in this interface.
        old = x["past_label_opens"]
        need(old is None or (type(old) is int and old >= 0))
        state = x["handed"]
        need(state["index"] == parent.index and state["seed"] == seed)
        r = state["receipts"]
        need(s.pin(r["F"]) and all(s.pin(v) for v in r.values()))
        names = {a:p.latest(r,a) for a in KINDS}
        need(set(x["final"]) == set(KINDS))
        for a, n in names.items():
            item = x["final"][a]
            need(item["name"] == n and item["sha256"] == r[n] and item["copies"] == 1)
            # Exact pre-authorized folder only. Never search other folders.
            folder = absolute(item["folder"])
            need(folder.name == "records_%d" % seed)
            need(str(folder.parent) == admin["root"] or
                 (admin.get("approved_spare") is not None and
                  str(folder.parent) == admin["approved_spare"]))
            files[seed,a] = (n, str(folder/n), r[n])
        act = names[p.AC]
        entries.append(s.Entry(seed,x["exit_rc"],x["check_rc"],x["head"],x["tail"],
                               x["acceptance"],x["judged"],len(x["open"]),
                               x["evidence"],r["F"],act,r[act]))
        states[seed] = state
    case = s.Case(role,admin["root"],admin["release"],s.Parent(**admin["parent"]),
                  admin["administrative"],admin["programs"],admin["design_proof"],
                  tuple(admin["prelabel_codes"]),len(admin["unresolved_HOLD"]),tuple(entries))
    return case, states, files

def aggregate(a, seeds, mode):
    # No untrusted keys from file headers. C505/C216/C640 alone construct this object.
    need(set(a) == {"scope","passers","unit","fallback","fold_counts_checked",
                    "stationary","middle_high","donor"})
    need(a["unit"] == "mm" and tuple(a["passers"]) == seeds)
    need(set(a["stationary"]) == {"P10","near_stationary"} and set(a["donor"]) == {"all","own"})
    need(set(a["middle_high"]) == {"unit","seventh_cut_mps_by_fold","v3_v6","v7_v9"})
    need(set(a["middle_high"]["seventh_cut_mps_by_fold"]) == set(range(5)))
    if mode == "three":
        need(a["scope"] == a["fallback"]["scope"] == "joint")
        need(tuple(a["fallback"]["table"]["passers"]) == seeds)
    else:
        need(a["scope"] == "single_only" and a["fallback"] is None)
    allowed = ("single_only","joint","mm","MTR","F_acted","total","not_evidenced",
               "empty_support","empty_draw","increment_nonzero misses acted zero gains; see each source")
    def visit(node):
        if isinstance(node,dict):
            for value in node.values():
                visit(value)
        elif isinstance(node,list):
            need(len(node) <= 3)
            for value in node:
                visit(value)
        elif isinstance(node,str):
            need(node in allowed)
        else:
            need(node is None or (type(node) in (int,float) and math.isfinite(node)))
    visit(a)
    return wire(a)

def once(holder):
    """Only entry. Holder methods are trusted, external, synchronous and in domain.
    No injected analysis, roster, delta, fold, draws, tolerance or primary point.
    Use holder.take from a separately admitted read-only backend.
    """
    phase, role = "authority", "none"
    try:
        s, segments, patch = load_code()
        code = (sha(Path(__file__).read_bytes()), *(h for _,_,h in CODE), s.POST_SHA)
        lease = json.loads(holder.acquire(SCOPE, code), object_pairs_hook=_unique)
        ticket = lease["ticket"]
        need(s.pin(ticket) and lease["scope"] == SCOPE and tuple(lease["code"]) == code)
        need(lease["exclusive"] is True and lease["new_label_access"] is False)
        need(lease["receiver"] == "custodian-summary-only")
        parent = s.Parent(**lease["parent"])
        need(s.pin(lease["input_authority"]) and lease["input_authority"] == parent.root_binding)
        manifest = str(absolute(lease["input"]))
        base = absolute(lease["npz_root"])
        pins = tuple(lease["admin_pins"])
        need(len(pins) == len(set(pins)) == 3 and all(s.pin(x) for x in pins))
        flow = s.Flow(parent, tuple(lease["case_pins"]))
        p = flow.post
        analyse = bind(p,segments,patch)["analyse"]
        draws = None
        visited = set()
        def take(key, path, pin):
            need(path not in visited and s.pin(pin))
            visited.add(path)
            b = holder.take(ticket,key,path,pin)
            need(type(b) is bytes and sha(b) == pin)
            return b
        def source():
            raw = take(("speed","INPUT"),manifest,parent.manifest)
            rows = s.manifest(parent,raw,p)
            return raw, ((name,take(("speed",name),str(base/name),pin)) for _,name,pin in rows)
        for k,role in enumerate(s.CASES):
            phase = "identity"
            need(len(flow.done) == k)
            blob = holder.admin(ticket,role)
            need(type(blob) is bytes and sha(blob) == pins[k])
            admin = json.loads(blob, object_pairs_hook=_unique)
            case, states, files = projection(s,p,parent,k,admin)
            cache = {seed:{} for seed in states}
            def fetch(seed, arm):
                name, path, pin = files[seed,arm]
                need(name not in cache[seed])
                b = take((role,seed,name),path,pin)
                cache[seed][name] = b
                return b
            def review(post,roster,mode,seeds,case_pin):
                nonlocal draws,phase,summary
                phase = "calculation"
                need(post is p and tuple(states) == seeds)
                if draws is None:
                    need(k == 0)
                    draws = p.matrix(parent.n)
                for seed in seeds:
                    need(tuple(cache[seed]) == (files[seed,p.AC][0],))
                    fetch(seed,p.ST)
                    product = fetch(seed,p.PR)
                # The first admitted product supplies the original eps. unpack checks every seed.
                first = cache[seeds[0]][files[seeds[0],p.PR][0]]
                eps = json.loads(first.split(b"\n",1)[0],object_pairs_hook=_unique)["eps"]
                result = analyse(roster=roster,handed=states,buffers=cache,passes=seeds,
                                 draws=draws,eps=eps,mode=mode)
                summary = aggregate(result,seeds,mode)
                h = sha(wire([ticket,code,role,pins[k],case_pin,mode,seeds,sha(summary)]))
                return s.Checkpoint(role,case_pin,h,mode,seeds,"passed")
            def confirm(z):
                nonlocal phase
                phase = "confirmation"
                # External independent verifier sees only aggregates and binding, never rows.
                answer = holder.confirm(ticket,s.asdict(z),summary)
                return answer == (ticket,role,z.review_pin,"accepted")
            phase = "admission"
            summary = None
            flow.stage(case,source if k == 0 else None,lambda e:fetch(e.seed,p.AC),review,confirm)
            need(summary is not None and len(flow.done) == k+1)
            del cache, admin, states, files, case, blob
            if k < 2:
                summary = None
        need(flow.closed and flow.shared is None and len(visited) == 1+parent.n+15)
        return {"status":"aggregate","summary":summary}
    except Exception:
        return {"status":"STOP","role":role,"phase":phase}

def _unique(items):
    o = dict(items)
    need(len(o) == len(items))
    return o
