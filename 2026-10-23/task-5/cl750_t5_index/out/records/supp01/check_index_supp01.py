"""Precommitted acceptance checks P3-P5. Negative cases stay in memory."""
import argparse
import ast
import csv
import hashlib
import os
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1]
ROOT = OUT.parent.parent
DISPATCH = r"cl750_t5_index\DISPATCH_CL750_CODEX_T5_INDEX_r2.md"
GUARD = re.compile(r"sealed|封存|truth|真值|confirmation|^[^\\]+_s\\",re.I)
csv.field_size_limit(256*1024*1024)
sys.path.insert(0,str(OUT))


def p3():
    import build_index as index
    path = ROOT / DISPATCH
    document = path.read_text(encoding="utf-8-sig")
    block = document.rsplit("\x60\x60\x60claims",1)[1].split("\x60\x60\x60",1)[0]
    expected = []
    entries = {}
    for line in block.strip().splitlines():
        ident,typ,target,sha = re.split(r"\s+\|\s+",line.strip(),maxsplit=3)
        rel = target.removeprefix("T5\\")
        if GUARD.search(rel): raise ValueError("Protected input")
        actual = hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
        expected.append((ident,typ,rel,sha,"YES","YES" if actual==sha else "NO",line))
        entry = index.Entry(rel,(ROOT/rel).stat())
        entry.sha = actual
        entries[rel]=entry
    with (OUT/"EDGES.csv").open(encoding="utf-8-sig",newline="") as f:
        observed = [tuple(row[1:8]) for row in list_for_source(f,DISPATCH)]
    ok = observed==expected and all(row[5]=="YES" for row in expected)
    print("expected",repr(expected))
    print("observed",repr(observed))
    if not ok: return False
    snap = index.Snapshot(entries)
    e = index.Entry(DISPATCH,path.stat())
    index.CLAIM_ID = re.compile(r"^\s*(C\d+)\s*;")
    mut_rows = index.parse(e,snap)[0]["EDGES"]
    rejected = [tuple(row[1:8]) for row in mut_rows]!=expected
    print("single mutant claim separator | -> ;, expected rejection=True, observed=",rejected,"mutant_rows=",len(mut_rows))
    return rejected


def list_for_source(handle,source):
    reader=csv.reader(line.replace(chr(0), chr(0xfffd)) for line in handle)
    next(reader)
    return (row for row in reader if row[0]==source)


def static(script,filename):
    tree = ast.parse(script)
    problems = []
    for node in ast.walk(tree):
        if not isinstance(node,ast.Call): continue
        func = ast.unparse(node.func)
        op = func.split(".")[-1]
        row = ast.unparse(node)
        approved = True
        if op=="open":
            approved = row in {
                "open(disk(e.rel), 'rb')",
                "out_path(name + '.partial').open('w', encoding='utf-8-sig' if name.endswith('.csv') else 'utf-8', newline='')",
                "out_path('BUILD.lock').open('a+b')",
            }
        elif op=="connect":
            approved = row in {
                "sqlite3.connect(out_path('DOC_CACHE.sqlite3'))","sqlite3.connect(out_path('HASH_CACHE.sqlite3'))","sqlite3.connect(out_path('QUERY.sqlite3.partial'))",
                "sqlite3.connect(database.as_uri() + '?mode=ro', uri=True)",
            }
        elif op=="replace" and not isinstance(node.func.value,ast.Constant):
            if "out_path(" in row: approved = row=="out_path(name + '.partial').replace(out_path(name))"
            elif not any(row.startswith(s) for s in ("rel.replace(","v.strip().replace(","raw.strip().strip(")):
                approved = False
        elif op=="unlink":
            approved = row in {"out_path('LEDGER_LINKS.csv').unlink()", "out_path(str(obsolete.relative_to(OUT))).unlink()"}
        elif op=="mkdir":
            approved = row=="out_path(folder).mkdir(exist_ok=True)"
        elif op in {"write_text","write_bytes","writelines","touch","mkdir","rename","rmdir","remove","makedirs","truncate","create","symlink_to","hardlink_to","copy","copyfile","move","system","popen","Popen"}:
            approved = False
        elif op in {"write","writerow","writerows","execute","executemany","commit","scandir","stat","lstat","fstat","read","locking","publish","source"}:
            if op=="write": approved = func in {"f.write","head.write"}
            if op in {"writerow","writerows"}: approved = func in {"w.writerow","w.writerows","writers[k].writerows","out.writerow"}
            if op in {"execute","executemany","commit"}: approved = func in {"db."+op,"self.db."+op,"cache.db."+op}
        else:
            continue
        print(f"{filename}:{node.lineno} {'ALLOW' if approved else 'REJECT'} {row[:450]}")
        if not approved: problems.append(node.lineno)
    return problems


def p4():
    sources = {}
    for name in ("build_index.py","find_t5.py"):
        sources[name]=(OUT/name).read_text(encoding="utf-8")
    bad=[]
    for name,body in sources.items(): bad.extend(static(body,name))
    print("expected unsafe sites=[] observed=",bad)
    if bad: return False
    addition = "\nopen(ROOT / 'CL750_OUTSIDE_TEST', 'w')\n"
    # Analyze a source copy, without executing it or creating the outside file.
    mutant = sources["build_index.py"]+addition
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()):
        rejected=static(mutant,"mutant")
    print("single added write to ROOT; expected one rejection; observed rejected lines=",rejected)
    return len(rejected)==1


def p5():
    first = None
    count = 0
    errors = 0
    with (OUT/"INVENTORY.csv").open(encoding="utf-8-sig",newline="") as f:
        for r in csv.DictReader(f):
            p=r["相对路径"]
            prot=bool(GUARD.search(p))
            if prot:
                count+=1
                if first is None or (p.split("\\",1)[0].casefold().endswith("_s") and not first.split("\\",1)[0].casefold().endswith("_s")): first=p
            if (r["层"]=="protected")!=prot or (r["是否受保护"]=="YES")!=prot or (r["SHA-256"]=="PROTECTED_NOT_OPENED")!=prot:
                print("inventory_fail",p,r["是否受保护"],r["SHA-256"])
                errors+=1
    print("protected metadata-only rows=",count)
    def check_row(source):
        return not GUARD.search(source)
    for table,cols in (("CATALOG",("相对路径",)),("HEX_INDEX",("出处文件",)),("MENTIONS",("出处文件","被提到的文件"))):
        n=0
        with (OUT/(table+".csv")).open(encoding="utf-8-sig",newline="") as f:
            rd=csv.reader(line.replace(chr(0), chr(0xfffd)) for line in f)
            header=next(rd)
            indices=[header.index(c) for c in cols]
            for r in rd:
                n+=1
                for i in indices:
                    if not check_row(r[i]):
                        print("protected_hit",table,n,r[i])
                        errors+=1
        print(table,"rows checked=",n)
    if first is None: return False
    bad=not check_row(first)
    print("single protected catalogue source in memory=",first,"expected rejection=True observed=",bad)
    print("expected actual violations=0 observed=",errors)
    return errors==0 and bad


if __name__=="__main__":
    if hasattr(sys.stdout,"reconfigure"): sys.stdout.reconfigure(encoding="utf-8",errors="backslashreplace")
    prop = sys.argv[1]
    ok={"P3":p3,"P4":p4,"P5":p5}[prop]()
    print("RESULT: "+("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)
