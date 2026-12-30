import re, hashlib
from pathlib import Path
def check(key, got, expected):
    print(key, 'observed', got, 'expected', expected, flush=True)
    if got!=expected: raise SystemExit(1)
def digest(path,h):
    check(path,hashlib.sha256(path.read_bytes()).hexdigest(),h)
d=Path("cl_mainline_coord_resume_20261226/takeover")
name="CARD27_AND_BYTE27_NDP_ORIGIN_20261227"
h="040c0d82fb8ef188f88445a824d10eb99f2c8002a26bc54e8d0c1ff7d0278acb"
f=d/(name+".md")
c=d/("CLAIMS_"+name+".txt")
digest(f,h)
digest(c,"5554f9540b1dec88c52c3f7478f0f372fe771166d258c904319cd41c1fd1d45a")
def receipt(c,h):
    lines=c.read_text("utf-8-sig").splitlines()
    check(c,lines[-1],"RESULT: PASS")
    check(c,lines[1],"draft sha256 after fill: "+h)
receipt(c,h)
files={}
for row in f.read_text("utf8").splitlines():
    if " | sha | " in row:
        key,_,ref,sha=row.split(" | ")
        path=Path(ref[3:])
        digest(path,sha)
        files[key]=path,sha
check("claims",len(files),10)
receipt(files["C2012"][0],files["C2011"][1])
for row in files["C27"][0].read_text("utf-8-sig").splitlines():
    skill,pin=row.split()
    digest(Path.home()/".codex/skills"/skill/"SKILL.md",pin)
print("RESULT: PASS")
