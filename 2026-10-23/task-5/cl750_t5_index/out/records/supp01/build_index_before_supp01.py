"""Build the CL750 filesystem index. Standard library, Windows, Python 3.9+."""
import bisect
import codecs
import csv
import datetime as dt
import fnmatch
import hashlib
import itertools
import os
from pathlib import Path
import re
import sqlite3
import stat
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from urllib.parse import quote

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent.parent
OUT_REL = str(OUT.relative_to(ROOT))
TZ = dt.timezone(dt.timedelta(hours=8))
PROTECT = re.compile(r"sealed|封存|truth|真值|confirmation", re.I)
HEX = re.compile(r"(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])", re.I)
SHORT_HEX = re.compile(r"(?<![0-9a-f])[0-9a-f]{8,}(?![0-9a-f])", re.I)
CL = re.compile(r"cl[0-9]+", re.I)
STATUS = re.compile(r"冻结|FROZEN|草稿|DRAFT|作废|VOID|取代|supersede", re.I)
SUPER = re.compile(r"取代|作废|supersede|VOID|replaces", re.I)
TIER = re.compile(r"^\s*(?:[#>*_\-\s]*)(?:级别|Tier)\s*[:：]?\s*\d", re.I)
ACTION = re.compile(r"^\s*(?:[#>*_\-\s]*)Action\s*:", re.I)
WRITTEN = re.compile(r"写于\s*[:：]?\s*((?:\d{4}[-/.年]\d{1,2}[-/.月]\d{1,2}日?)(?:[ T，,]+\d{1,2}:\d{2}(?::\d{2})?)?(?:\s*(?:[+-]\d{2}:\d{2}|[（(](?:UTC|GMT)[^）)]*[）)]))?)")
CLAIM_START = re.compile(r"^\s*([\x60]{3,}|~{3,})\s*claims\s*$", re.I)
CLAIM_ID = re.compile(r"^\s*(C\d+)\s*\|", re.I)
FIELDS = re.compile(r"(?<!\\)\|")
RESULT_EXTS = {".json", ".csv", ".jsonl", ".out", ".npz", ".h5", ".pt"}
FROZEN_KINDS = {"registration", "addendum", "design", "derivation", "ruling", "signed_page", "push"}
FULL = re.compile(r"[0-9a-f]{64}")
SIZE_LIMIT = 2 * 1024 * 1024
FILE_TOKEN = re.compile(r"""(?<![\w.-])[\w@+~-][\w@+~.-]*\.[A-Za-z][A-Za-z0-9]{0,14}(?![\w.-])""")
HEADERS = {
    "INVENTORY": ["相对路径","顶层目录名","扩展名","字节数","修改时间","SHA-256","是否受保护"],
    "CATALOG": ["相对路径","SHA-256","种类","第一行原文","级别行","Action 行","写于","状态词","CL 编号","有 claims 块","有回执","最新回执最后一行"],
    "EDGES": ["出处文件","条目编号","条目类型","被指文件的相对路径","条目里写的摘要或行号与文字","被指文件现在是否存在","现在的摘要是否相同","条目原文"],
    "SUPERSEDES": ["出处文件","行号","该行原文","该行里的文件名或十六进制串"],
    "MENTIONS": ["被提到的文件","出处文件","行号"],
    "HEX_INDEX": ["十六进制串","出处文件","行号","等于清单摘要"],
    "LEDGER_LINKS": ["十六进制串","出处文件","行号","匹配的文件"],
}
SKIP = "PROTECTED_NOT_OPENED"


def stamp(ns):
    sec, nano = divmod(ns, 10**9)
    return dt.datetime.fromtimestamp(sec, TZ).strftime("%Y-%m-%dT%H:%M:%S") + f".{nano:09d}+08:00"


def now():
    return dt.datetime.now(TZ).isoformat(timespec="seconds")


def out_path(name):
    path = OUT / name
    if path.parent != OUT or path.is_symlink() or path.resolve() != path:
        raise ValueError("Unsafe index output: " + name)
    if path.exists() and (getattr(path.lstat(), "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT or path.stat().st_nlink > 1):
        raise ValueError("Linked index output: " + name)
    return path


def kind(rel):
    n = rel.rsplit("\\", 1)[-1].upper()
    if n.startswith("CLAIMS_"): return "receipt"
    if "REGISTRATION" in n and "ADDENDUM" not in n: return "registration"
    if "ADDENDUM" in n or "AMENDMENT" in n: return "addendum"
    if n.startswith("RULING") or "_RULING" in n: return "ruling"
    if any(x in n for x in ("FEASIBILITY_PAGE", "SIGN", "UNLOCK")): return "signed_page"
    if n.startswith("DESIGN_"): return "design"
    if n.startswith("DERIVATION_"): return "derivation"
    if n.startswith(("WALK_", "EVIDENCE_")): return "walk_evidence"
    if n.startswith(("PROMPT_", "DISPATCH_", "SUPPLEMENT_")) or "_SUPPLEMENT_" in n: return "dispatch"
    if n.startswith("GATE_"): return "gate"
    if n.startswith("REPORT_") or "_REPORT" in n: return "report"
    if n.startswith("HANDOFF_"): return "handoff"
    if n.startswith(("REVIEW_", "CONFIRM_", "CHECK_", "OPINION_", "REPLY_")): return "review"
    if "ACCEPTANCE_PLAN" in n or "_PLAN_" in n: return "plan"
    if n.startswith("VOID"): return "void"
    if "PUSH" in n and n.endswith((".MD",".TXT")): return "push"
    return "other"


def cl_ids(rel):
    return list(dict.fromkeys(s.upper() for s in CL.findall(rel)))


def link(rel):
    label = rel.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")
    return "[" + label + "](../../" + quote(rel.replace("\\", "/"), safe="/-._~") + ")"


def disk(rel):
    # Long Windows paths. All callers obtain rel from the enumeration.
    return "\\\\?\\" + str(ROOT / rel)


class Entry:
    __slots__ = ("rel","size","mtime","prot","ext","sha","reparse","issue")
    def __init__(self, rel, info):
        self.rel = rel
        self.size, self.mtime = info.st_size, info.st_mtime_ns
        self.prot = bool(PROTECT.search(rel))
        self.ext = os.path.splitext(rel)[1].lower()
        self.reparse = bool(info.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT)
        self.sha = SKIP if self.prot else ""
        self.issue = ""

    def verify(self, info):
        if self.size != info.st_size or self.mtime != info.st_mtime_ns or info.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise OSError("CHANGED_DURING_RUN")


def enumerate_tree():
    entries, errors = {}, []
    todo = [""]
    while todo:
        parent = todo.pop()
        try:
            with os.scandir(disk(parent)) as items:
                for item in items:
                    rel = os.path.join(parent, item.name)
                    if rel.casefold() == OUT_REL.casefold():
                        continue
                    try:
                        info = item.stat(follow_symlinks=False)
                        if info.st_file_attributes & stat.FILE_ATTRIBUTE_DIRECTORY:
                            if info.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                                errors.append((rel, "REPARSE_DIRECTORY_NOT_FOLLOWED"))
                            else:
                                todo.append(rel)
                        else:
                            entries[rel] = Entry(rel, info)
                    except OSError as exc:
                        errors.append((rel, str(exc)))
        except OSError as exc:
            errors.append((parent, str(exc)))
    return entries, errors


def source(e):
    if e.prot or e.reparse or e.issue:
        raise ValueError("Unavailable source")
    e.verify(os.stat(disk(e.rel), follow_symlinks=False))
    return open(disk(e.rel), "rb")


def agree(e, handle):
    e.verify(os.fstat(handle.fileno()))
    e.verify(os.stat(disk(e.rel), follow_symlinks=False))


def hash_entry(e):
    try:
        with source(e) as handle:
            h = hashlib.sha256()
            for chunk in iter(lambda: handle.read(4 << 20), b""):
                h.update(chunk)
            agree(e, handle)
        e.sha = h.hexdigest()
    except OSError as exc:
        e.issue = str(exc)
        e.sha = "CHANGED_OR_UNREADABLE"
    return e


def fill_hashes(entries):
    db = sqlite3.connect(out_path("HASH_CACHE.sqlite3"))
    hits = fresh = 0
    try:
        db.execute("CREATE TABLE IF NOT EXISTS hashes (path TEXT PRIMARY KEY, size INTEGER, mtime INTEGER, sha TEXT)")
        for rel, size, mtime, sha in db.execute("SELECT path,size,mtime,sha FROM hashes"):
            e = entries.get(rel)
            if e and not e.prot and not e.reparse and (e.size,e.mtime)==(size,mtime) and FULL.fullmatch(sha):
                e.sha = sha
                hits += 1
        for e in entries.values():
            if e.reparse and not e.prot:
                e.issue = e.sha = "REPARSE_FILE_NOT_OPENED"
        pending = (e for e in entries.values() if not e.sha)
        with ThreadPoolExecutor(max_workers=8) as pool:
            while True:
                batch = list(itertools.islice(pending, 256))
                if not batch: break
                changed = [(e.rel,e.size,e.mtime,e.sha) for e in pool.map(hash_entry,batch) if not e.issue]
                with db:
                    db.executemany("INSERT OR REPLACE INTO hashes VALUES (?,?,?,?)", changed)
                fresh += len(changed)
                if fresh and fresh % 8192 < len(changed):
                    print(f"hashed {fresh:,}", flush=True)
    finally:
        db.close()
    return hits, fresh


def lines_of(e):
    # Keep source reads binary until encoding is known; never interpret JSON values.
    with source(e) as h:
        sig = h.read(4096)
        if sig.startswith((codecs.BOM_UTF32_BE, codecs.BOM_UTF32_LE)): enc = "utf-32"
        elif sig.startswith((codecs.BOM_UTF16_BE, codecs.BOM_UTF16_LE)): enc = "utf-16"
        elif sig[1:2] == b"\0" and sig[3:4] == b"\0": enc = "utf-16-le"
        elif sig[:1] == b"\0" and sig[2:3] == b"\0": enc = "utf-16-be"
        else: enc = "utf-8-sig"
        h.seek(0)
        import io
        with io.TextIOWrapper(h, encoding=enc, errors="surrogateescape" if enc=="utf-8-sig" else "replace") as stream:
            for line in stream:
                if enc == "utf-8-sig" and re.search("[\udc80-\udcff]", line):
                    raw = line.encode("utf-8","surrogateescape")
                    try: line = raw.decode("gb18030")
                    except UnicodeError: line = raw.decode("cp1252","replace")
                yield line.rstrip("\r\n")
            agree(e, h)


class FileNames:
    """Match catalogue basenames at file-extension positions, including names with spaces."""
    def __init__(self, paths):
        self.by_name = defaultdict(list)
        self.reverse = {}
        extensions = set()
        for path in paths:
            name = os.path.basename(path).lower()
            if name not in self.by_name:
                ext = os.path.splitext(name)[1]
                if ext:
                    extensions.add(ext)
                    branch = self.reverse
                    for char in reversed(name):
                        branch = branch.setdefault(char, {})
                    branch[None] = name
            self.by_name[name].append(path)
        self.end = re.compile("(?:"+"|".join(re.escape(s) for s in sorted(extensions,key=len,reverse=True))+r")(?![a-z0-9_])") if extensions else None

    def matches(self, line):
        if not self.end or "." not in line: return set()
        lower = line.lower()
        found = set()
        for m in self.end.finditer(lower):
            branch = self.reverse
            for i in range(m.end()-1, -1, -1):
                branch = branch.get(lower[i])
                if branch is None: break
                if None in branch and (i == 0 or not re.match(r"[a-z0-9_.-]",lower[i-1])):
                    found.add(branch[None])
        return found


def target_path(raw):
    s = raw.strip().strip("\x60\"'").replace("/","\\")
    if s.lower().startswith("t5\\"): s = s[3:]
    elif s.lower().startswith(str(ROOT).lower()+"\\"): s = s[len(str(ROOT))+1:]
    elif re.match(r"^\\sessions\\[^\\]+\\mnt\\task-5\\",s,re.I):
        s = re.sub(r"^\\sessions\\[^\\]+\\mnt\\task-5\\","",s,flags=re.I)
    s = os.path.normpath(s)
    if s == ".." or s.startswith("..\\") or os.path.isabs(s) or os.path.splitdrive(s)[0]:
        return None
    return s


def glob_match(pattern, path):
    pats = pattern.casefold().split("\\")
    parts = path.casefold().split("\\")
    def match(i,j):
        if i == len(pats): return j == len(parts)
        if pats[i] == "**": return any(match(i+1,k) for k in range(j,len(parts)+1))
        return j < len(parts) and fnmatch.fnmatchcase(parts[j],pats[i]) and match(i+1,j+1)
    return match(0,0)


class Snapshot:
    def __init__(self, entries):
        self.entries = entries
        self.cases = {p.casefold():p for p in entries}
        self.by_hash = defaultdict(list)
        self.receipts = defaultdict(list)
        self.ledger = set()
        for p,e in entries.items():
            if FULL.fullmatch(e.sha): self.by_hash[e.sha].append(p)
            if e.ext==".txt" and os.path.basename(p).upper().startswith("CLAIMS_"):
                self.receipts[os.path.dirname(p).casefold()].append(p)
            if not e.prot and e.ext==".txt" and p.casefold().startswith("cl750_t5_index\\ledger_export\\"):
                self.ledger.add(p)
        self.hashes = sorted(self.by_hash)
        self.results = FileNames(p for p,e in entries.items() if not e.prot and e.ext in RESULT_EXTS)
        self.candidates = FileNames(p for p in entries if kind(p) in FROZEN_KINDS)
        self.glob_cache = {}

    def prefix(self,s):
        k = s.lower()
        i = bisect.bisect_left(self.hashes,k)
        while i < len(self.hashes) and self.hashes[i].startswith(k):
            yield from self.by_hash[self.hashes[i]]
            i += 1

    def receipt(self,p):
        stem = os.path.splitext(os.path.basename(p))[0].lower()
        prefix = "claims_" + stem
        candidates = self.receipts.get(os.path.dirname(p).casefold(),())
        # The gate uses the draft stem and an optional _N retry suffix.
        # Also accept receipts that preserve the extension of the draft.
        full = "claims_" + os.path.basename(p).lower()
        def matches(q):
            name = os.path.basename(q)[:-4].lower()
            return any(name==s or (name.startswith(s+"_") and name[len(s)+1:].isdigit()) for s in (prefix,full))
        return max((q for q in candidates if matches(q)),key=lambda q:(self.entries[q].mtime,q),default=None)

    def edge(self,p,line):
        fields = [v.strip().replace("\\|","|") for v in FIELDS.split(line)]
        number, typ = fields[:2]
        raw = fields[2] if len(fields)>2 else ""
        detail = " | ".join(fields[3:])
        dest, exists, same = "", "N/A", "N/A"
        if typ.lower() != "server" and raw:
            dest = target_path(raw)
            if dest is None:
                dest,exists = "", "OUTSIDE_T5"
            elif typ.lower()=="count" and any(c in dest for c in "*?["):
                if dest not in self.glob_cache:
                    lead = re.split(r"[*?\[]",dest,1)[0].casefold()
                    self.glob_cache[dest] = any(glob_match(dest,q) for q in self.entries if q.casefold().startswith(lead))
                exists = "YES" if self.glob_cache[dest] else "NO"
            else:
                dest = self.cases.get(dest.casefold(),dest)
                target = self.entries.get(dest)
                exists = "YES" if target else "NO"
                if typ.lower() in ("sha","exec") and FULL.fullmatch(detail.lower()):
                    if target and FULL.fullmatch(target.sha):
                        same = "YES" if detail.lower()==target.sha else "NO"
                    else: same = "UNKNOWN"
        return (p,number,typ,dest,detail,exists,same,line)


def parse(e, snap):
    p = e.rel
    catalog = e.ext in (".md",".txt",".json") and e.size <= SIZE_LIMIT
    doc = e.ext in (".md",".txt")
    rows = defaultdict(list)
    first = tier = action = written = last = ""
    words = {}
    fence = ""
    has_claim = False
    back = set()
    for i,line in enumerate(lines_of(e),1):
        if catalog:
            if i==1: first = line[:200]
            if not tier and TIER.search(line): tier = line
            if not action and ACTION.search(line): action = line
            if not written and "写于" in line:
                match = WRITTEN.search(line)
                if match: written = match[1]
            if i<=15:
                for match in STATUS.finditer(line): words[match[0]] = True
        if e.ext==".txt" and os.path.basename(p).upper().startswith("CLAIMS_"):
            last = line
        if SUPER.search(line):
            names = snap.candidates.matches(line)
            hashes = list(SHORT_HEX.finditer(line))
            tokens = list(dict.fromkeys(m[0] for m in sorted([*FILE_TOKEN.finditer(line),*hashes],key=lambda m:m.start())))
            for name in sorted(names):
                if name not in {t.lower() for t in tokens}: tokens.append(snap.candidates.by_name[name][0].rsplit("\\",1)[-1])
                for q in snap.candidates.by_name[name]: back.add((q,i))
            for m in hashes:
                for q in snap.prefix(m[0]):
                    if kind(q) in FROZEN_KINDS: back.add((q,i))
            rows["SUPERSEDES"].append((p,i,line[:300]," | ".join(tokens)))
        if fence:
            if line.strip().startswith(fence) and set(line.strip())=={fence[0]}: fence = ""
            elif CLAIM_ID.match(line): rows["EDGES"].append(snap.edge(p,line))
        elif "claims" in line.lower():
            m = CLAIM_START.match(line)
            if m:
                has_claim = True
                fence = m[1]
        if doc:
            for match in HEX.finditer(line):
                key = match[0]
                rows["HEX_INDEX"].append((key,p,i,"YES" if key.lower() in snap.by_hash else "NO"))
        if e.ext==".md":
            for name in sorted(snap.results.matches(line)):
                for dest in snap.results.by_name[name]:
                    rows["MENTIONS"].append((dest,p,i))
        if p in snap.ledger:
            for match in SHORT_HEX.finditer(line):
                hits = list(snap.prefix(match[0]))
                for dest in hits or [""]: rows["LEDGER_LINKS"].append((match[0],p,i,dest))
    meta = (first,tier,action,written," | ".join(words)," | ".join(cl_ids(p)),"YES" if has_claim else "NO") if catalog else None
    return rows, meta, last, back



def write_pages(publish, entries, meta, back, broken, failures, invalid_receipts, snap, log):
    kinds, groups = defaultdict(list), defaultdict(lambda: defaultdict(list))
    flags = {}
    for p,e in entries.items():
        typ = kind(p)
        kinds[typ].append(p)
        for cl in cl_ids(p): groups[cl][typ].append(p)
        flags[p] = meta.get(p,("","","","","",))[4]
    with publish("BY_KIND.md") as f:
        for typ,paths in sorted(kinds.items()):
            f.write(f"## {typ}\n\n")
            for p in sorted(paths,key=lambda p:(-entries[p].mtime,p)):
                f.write(f"- {link(p)} · {entries[p].sha}\n")
            f.write("\n")
    with publish("BY_CL.md") as f:
        for cl in sorted(groups,key=lambda cl:(int(cl[2:]),cl)):
            f.write(f"## {cl}\n\n")
            for typ,paths in sorted(groups[cl].items()):
                f.write(f"### {typ}\n\n")
                for p in sorted(paths,key=lambda p:(-entries[p].mtime,p)):
                    f.write(f"- {link(p)} · {entries[p].sha} {flags[p]}\n")
                f.write("\n")
    with publish("FROZEN_AND_SIGNED.md") as f:
        f.write("机器生成，未经人核；是否仍然生效以原文件与负责人的裁定为准。\n\n")
        for p in sorted(entries):
            typ = kind(p)
            if typ!="ruling" and not (typ in FROZEN_KINDS and re.search("冻结|FROZEN",flags[p],re.I)): continue
            f.write(f"- {link(p)} · {entries[p].sha}\n")
            for source,line in sorted(back.get(p,())):
                f.write(f"  - {link(source)} · L{line}\n")
    with publish("PROBLEMS.md") as f:
        def section(key, count):
            log["problems."+key] = count
            f.write(f"\n## {key} ({count})\n\n")
        section("missing_or_mismatched_edges",len(broken))
        for p,num,dest,exists,same in broken:
            f.write(f"- {link(p)} · {num} · {dest} · exists={exists} · digest={same}\n")
        duplicates = [(h,ps) for h,ps in sorted(snap.by_hash.items()) if len(ps)>1]
        section("duplicate_digest_groups",len(duplicates))
        for h,ps in duplicates:
            f.write(f"- {h} ({len(ps)})\n")
            for p in sorted(ps): f.write(f"  - {link(p)}\n")
        roots = sorted(p for p in entries if "\\" not in p)
        section("root_files",len(roots))
        for p in roots: f.write(f"- {link(p)}\n")
        section("latest_receipt_not_pass",len(invalid_receipts))
        for p,r in sorted(invalid_receipts): f.write(f"- {link(p)} · {link(r)}\n")
        issues = sorted(set(failures))
        section("unreadable_or_changed",len({p for p,msg in issues}))
        for p,msg in issues: f.write(f"- {link(p)} · {msg}\n")
    for k,v in sorted(kinds.items()): log["kind.inventory."+k] = len(v)
    for k,n in sorted(Counter(kind(p) for p in meta).items()): log["kind.catalog."+k] = n
    prefix = Counter()
    for p in kinds["other"]:
        name = os.path.basename(p)
        m = re.match(r"[^\W\d_]+|\d+|[^\w]+",name,re.UNICODE)
        prefix[(m[0] if m else name).casefold()] += 1
    for i,(k,n) in enumerate(sorted(prefix.items(),key=lambda kv:(-kv[1],kv[0]))[:20],1):
        log[f"other_prefix.{i:02}"] = f"{k}\t{n}"


def build():
    started, tick = now(), time.monotonic()
    if ROOT.name.lower()!="task-5" or OUT_REL.casefold()!="cl750_t5_index\\out":
        raise ValueError("Unexpected index location")
    entries, failures = enumerate_tree()
    print(f"Enumerated {len(entries):,} files", flush=True)
    hits,fresh = fill_hashes(entries)
    print(f"Hash cache hits {hits:,}, newly hashed {fresh:,}",flush=True)
    snap = Snapshot(entries)
    artifacts = []
    def publish(name):
        artifacts.append(name)
        return out_path(name+".partial").open("w",encoding="utf-8-sig" if name.endswith(".csv") else "utf-8",newline="")
    meta, last_lines, back = {}, {}, defaultdict(set)
    broken, invalid_receipts = [], []
    counts = Counter()
    texts = [e for e in entries.values() if not e.prot and
             (e.ext in (".md",".txt") or (e.ext==".json" and e.size<=SIZE_LIMIT))]
    # Maintain compact reverse lookups by basename, path and digest, independently of duplicate paths.
    db = sqlite3.connect(out_path("QUERY.sqlite3.partial"))
    db.execute("PRAGMA temp_store=MEMORY")
    db.execute("DROP TABLE IF EXISTS refs")
    db.execute("DROP TABLE IF EXISTS files")
    db.execute("CREATE TABLE refs (ref TEXT, source TEXT, PRIMARY KEY(ref,source)) WITHOUT ROWID")
    db.execute("CREATE TABLE files (path TEXT PRIMARY KEY, name TEXT, digest TEXT, kind TEXT, status TEXT, cls TEXT)")
    log = {"start":started,"files":len(entries),"bytes":sum(e.size for e in entries.values()),
           "protected":sum(e.prot for e in entries.values()),"cache.hits":hits,"cache.new":fresh}
    try:
        with ExitStack() as stack:
            writers = {k:csv.writer(stack.enter_context(publish(k+".csv"))) for k in HEADERS if k!="LEDGER_LINKS" or snap.ledger}
            for k,w in writers.items(): w.writerow(HEADERS[k])
            def emit(k, rs):
                writers[k].writerows(rs)
                counts[k] += len(rs)
            for index,e in enumerate(texts,1):
                if e.issue:
                    if e.size<=SIZE_LIMIT: meta[e.rel] = ("","","","",""," | ".join(cl_ids(e.rel)),"UNKNOWN")
                    continue
                try: rows, desc, last, refs = parse(e,snap)
                except OSError as exc:
                    e.issue = str(exc)
                    if e.size<=SIZE_LIMIT: meta[e.rel] = ("","","","",""," | ".join(cl_ids(e.rel)),"UNKNOWN")
                    continue
                if desc is not None: meta[e.rel] = desc
                if os.path.basename(e.rel).upper().startswith("CLAIMS_"): last_lines[e.rel] = last
                for q,i in refs: back[q].add((e.rel,i))
                refkeys = set()
                for k,rs in rows.items():
                    emit(k,rs)
                    if k=="EDGES":
                        for p,num,typ,dest,detail,exists,same,raw in rs:
                            if exists=="NO" or same=="NO": broken.append((p,num,dest,exists,same))
                            if exists=="YES" and dest in entries: refkeys.add("p:"+dest.casefold())
                    elif k=="MENTIONS":
                        refkeys.update("n:"+os.path.basename(q).casefold() for q,p,i in rs)
                    elif k=="HEX_INDEX":
                        refkeys.update("h:"+key.lower() for key,p,i,found in rs if found=="YES")
                db.executemany("INSERT OR IGNORE INTO refs VALUES (?,?)",((key,e.rel) for key in refkeys))
                if index%10000==0:
                    db.commit()
                    print(f"Text sources {index:,}/{len(texts):,}; mentions {counts['MENTIONS']:,}",flush=True)
            for p in sorted(entries):
                e = entries[p]
                emit("INVENTORY",[(p,p.split("\\",1)[0] if "\\" in p else "",e.ext,e.size,stamp(e.mtime),e.sha,"YES" if e.prot else "NO")])
                desc = meta.get(p)
                if desc is not None:
                    r = snap.receipt(p)
                    last = last_lines.get(r,"")
                    if r and last!="RESULT: PASS": invalid_receipts.append((p,r))
                    emit("CATALOG",[(p,e.sha,kind(p),*desc,"YES" if r else "NO",last)])
                flags = desc[4] if desc else ""
                db.execute("INSERT INTO files VALUES (?,?,?,?,?,?)",(p,os.path.basename(p).casefold(),e.sha,kind(p),flags,"|".join(cl_ids(p))))
            for k in writers: log["rows."+k]=counts[k]
        db.execute("CREATE INDEX file_sha ON files(digest)")
        db.execute("CREATE INDEX file_kind ON files(kind)")
        db.commit()
    finally:
        db.close()
    artifacts.append("QUERY.sqlite3")
    # Observe additions, removals and metadata drift without reopening any source for content.
    later,later_errors = enumerate_tree()
    failures.extend(later_errors)
    for p,e in entries.items():
        if e.issue: failures.append((p,e.issue))
        new = later.get(p)
        if new is None: failures.append((p,"REMOVED_DURING_RUN"))
        elif (e.size,e.mtime,e.reparse)!=(new.size,new.mtime,new.reparse): failures.append((p,"CHANGED_DURING_RUN"))
    failures.extend((p,"ADDED_DURING_RUN") for p in later.keys()-entries.keys())
    del later
    write_pages(publish,entries,meta,back,broken,failures,invalid_receipts,snap,log)
    with publish("README_HOW_TO_FIND.md") as f:
        f.write("# 查询 task-5 文件快照\n\n"
                "- INVENTORY.csv 查每个文件的路径、摘要、大小和时间。CATALOG.csv 查文档原文、种类、状态和回执。\n"
                "- EDGES.csv 查 claims 的目标、存在性及摘要比对。SUPERSEDES.csv 查取代或作废的原文行。\n"
                "- MENTIONS.csv 按结果文件名查 Markdown 行号，同名文件逐个列出。HEX_INDEX.csv 按完整摘要查文档行号。\n"
                "- 有台账导出时，LEDGER_LINKS.csv 按十六进制前缀查导出行号与候选路径。\n"
                "- BY_KIND.md、BY_CL.md 按种类或编号浏览。FROZEN_AND_SIGNED.md 查冻结用词、裁定及其引用出处。\n"
                "- PROBLEMS.md 查缺失目标、摘要差异、重复文件、根目录散件、回执及快照异常。RUN_LOG.txt 查规模与时间。\n"
                "- 在本目录运行 \x60python -B find_t5.py CL750\x60；也接受摘要前缀、文件名片段和种类。\n"
                "- 在本目录运行 \x60python -B build_index.py\x60 重建；摘要缓存支持中断续跑。\n")
    log["end"] = now()
    log["elapsed_seconds"] = round(time.monotonic()-tick,3)
    with publish("RUN_LOG.txt") as f:
        for k,v in log.items(): f.write(f"{k}={v}\n")
    for name in artifacts:
        out_path(name+".partial").replace(out_path(name))
    if not snap.ledger and out_path("LEDGER_LINKS.csv").exists(): out_path("LEDGER_LINKS.csv").unlink()
    print("Published index", log["end"],flush=True)


if __name__=="__main__":
    import msvcrt
    with out_path("BUILD.lock").open("a+b") as lock:
        msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
        try: build()
        finally: msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1)

