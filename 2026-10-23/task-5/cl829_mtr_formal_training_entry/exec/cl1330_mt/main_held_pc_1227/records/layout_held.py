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

for k,p,v in [('request','request_held.sh','72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3'),('receiver','receive_held.py','e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6')]:
    data=(home/p).read_bytes()
    ck(k,sha(data),v)
    say('raw format',k,len(data),'CR',data.count(b'\r'),'LF',data.count(b'\n'),'end',repr(data[-40:]))
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
