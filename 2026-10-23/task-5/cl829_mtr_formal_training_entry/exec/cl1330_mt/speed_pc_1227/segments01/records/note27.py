from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[4]
mt=home.parent.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

note,receipt,conductor=[["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.md","669e149db333ed828645131323c3c5a42ac302526b03716ac6144d6213c15e3d"],["cl_mainline_threeway_20261226\\CLAIMS_NOTE_TO_COORDINATOR_MTR_SPEED_SEGMENTS_20261227.txt","2b16b7e014794c80b3b5a586eeed176517ec5ff356311b4daebd9fb5772d49fa"],["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_SEGMENTS_20261227.json","ae055be8b06688021fd719d229c3c3d81ea575b95c64f3f710a146122b808d85"]]
p=root/receipt[0]
ck('note claims present',p.is_file(),True)
raw=p.read_bytes()
ck('note claims digest',sha(raw),receipt[1])
q=raw.decode('utf-8-sig').splitlines()
ck('last',q[-1],'RESULT: PASS')
ck('filled',[v for v in q if v.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+note[1]])
body=(root/note[0]).read_bytes()
ck('note',sha(body),note[1])
r=(root/conductor[0]).read_bytes()
ck('ruling',sha(r),conductor[1])
for i,v in enumerate(body.decode('utf-8-sig').splitlines(),1):
    if v.startswith('```claims'):break
    say(i,v)
ck('after',sha(src.read_bytes()),sys.argv[1])
