"""P1 narrowed version search, P8 source search, P11 authorized document correction only."""
from pathlib import Path
import datetime,hashlib,json,re,time
C=Path(__file__).resolve().parent;B=C.parent;W=B.parent;R=C/'records'
CODE=B/'amendment04_revision08_candidate/amendment04'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
before=sha(Path(__file__));save('prelaunch_static.before.json',dict(at=time.time(),script_sha256=before))
cfg=json.loads((CODE/'config.json').read_bytes());history=[]
for seed,meta in cfg['historical_scoring'].items():
    p=W/meta['source'];got=sha(p)
    assert got==meta['source_sha256'],dict(path=str(p),got=got,want=meta['source_sha256'])
    lines=p.read_text(encoding='utf-8').splitlines()
    history.append(dict(seed=seed,path=str(p),sha256=got,line_count=len(lines),matches=[dict(line=i,text=line) for i,line in enumerate(lines,1) if re.search(r'numpy|NumPy|CPython|Python\s*[0-9]|python.*version|__version__|conda.*list|pip.*freeze',line,re.I)]))
runtime=[]
for name in ('cl286_truth.py','cl286_roles.py','cl286_runtime.py','cl286_analysis.py','cl286_controller.py','cl286_preflight.py','cl286_constructed.py'):
    p=CODE/name;lines=p.read_text(encoding='utf-8').splitlines()
    runtime.append(dict(path=str(p),sha256=sha(p),line_count=len(lines),matches=[dict(line=i,text=line) for i,line in enumerate(lines,1) if re.search(r'__version__|numpy|np\.version|version',line,re.I)]))
source=B/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_08.md';source_sha=sha(source)
assert source_sha=='05431ec288beba4e5466e793a0f712bd48790caacf5ee735cd232859f9821bbc'
body=source.read_text(encoding='utf-8');changes=[]
pairs=[
 ("$ReviewedRelease = Join-Path $TaskRoot 'amendment04_release_reviewed_01'","$ReviewedRelease = Join-Path $TaskRoot 'amendment04_revision08_candidate\\amendment04_release_reviewed_rev08'"),
 ("$VerifiedTree = Join-Path $TaskRoot 'amendment04_release_verify_01'","$VerifiedTree = Join-Path $TaskRoot 'amendment04_revision08_candidate\\amendment04_release_verify_rev08'"),
 ("require(release == task / 'amendment04_release_reviewed_01', 'unexpected reviewed release root')","require(release == task / 'amendment04_revision08_candidate' / 'amendment04_release_reviewed_rev08', 'unexpected reviewed release root')"),
 ("require(tree == task / 'amendment04_release_verify_01', 'unexpected verified tree root')","require(tree == task / 'amendment04_revision08_candidate' / 'amendment04_release_verify_rev08', 'unexpected verified tree root')")]
for old,new in pairs:
    assert body.count(old)==1,old
    changes.append(dict(old=old,new=new,old_line=body[:body.index(old)].count('\n')+1));body=body.replace(old,new)
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
prefix='# CL531 P11：修订 08 发行路径勘误（未执行）\n\n写前读钟：'+stamp+'。本文件取代 `RELEASE_PROCEDURE_AMENDMENT_04_REVISION_08.md`（SHA-256 '+source_sha+'）中的发行程序，只改安装块中 ReviewedRelease、VerifiedTree 及两条固定路径断言，共四处，使它们与该文件构建和核对命令相同。原文件保留。\n\n本文件仍只描述修订 08，不是修订 09 的发行授权或发行程序；未构建、冻结、安装、部署或执行以下命令。\n\n'
dest=B/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_08_P11_CORRECTED.md'
with dest.open('x',encoding='utf-8',newline='\n') as f:f.write(prefix+body)
save('prelaunch_static.result.json',dict(at=time.time(),P1=history,P8=runtime,P11=dict(source=str(source),source_sha256=source_sha,correction=str(dest),correction_sha256=sha(dest),changes=changes,executed=False),script_after=sha(Path(__file__)),script_unchanged=before==sha(Path(__file__))))
assert before==sha(Path(__file__)) and source_sha==sha(source)
print(json.dumps(dict(historical_reports=len(history),source_files=len(runtime),correction=str(dest),sha256=sha(dest)),ensure_ascii=False))
