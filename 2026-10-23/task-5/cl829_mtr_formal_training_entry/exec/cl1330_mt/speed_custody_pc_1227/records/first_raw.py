from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
pins={"admin27.py":"1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92","planted_admin.request":"5d4b7a8cc646222332bb84d362f989e0083fb22baf360a74bd13ae00295f0118","custody27.py":"d82469b3dd605d032a9bf82b481ed97a56fdaf3117f40509cf3f7e468668edf3","peer27.py":"6c4087b18b35ac079c0163a34a5cffb81057f2d1770952f0cfcd6867213c3864","office27.py":"bfc9af9bb39080f7e7039b61be924ba72114450268ac38bc2947400e45166919","records/lab27.py":"5bc75279ddaeee2151ce97bd274331f66e255ce7ec29bb45d42f494c33113b83","records/worker27.py":"ec76b3562d57bee2365077b2ad12aadd3659cb5e6c4d7bc4a3d81f8f700f0537","records/exit27.py":"8f3a8627f6d4d849c2b76e82e579f9dbad083aa2aab47ac66963bea2be9ec47b","records/check_custody.py":"71a8a6700ad76a7d7df8a505aa84ff4bcf984932ae4bfd20ade0cb51fa45ab68","records/check_custody.txt":"67afdd6a7320ba1bb8a47c982a1a08956c76915ffcda0b105ff9909866f1fc64","PLAN_CUSTODY.md":"4cf0e3e2a78a812b0f8c3f0f316499c26c68b7b8d4f255c73b9602882454ce02","CLAIMS_PLAN_CUSTODY.txt":"7d099dff7e3eb68fd299aa551a4b3c6397e8acfa8a8d9b6fd8ec58e013fb467f"}
say('diagnostic script raw sha',sha(src.read_bytes()),'before',sys.argv[1])
for file,h in pins.items():
    say(file,'observed sha',sha((home/file).read_bytes()),'expected',h)
for file,a,b in (('records/lab27.py',71,75),('admin27.py',37,44),('custody27.py',82,97)):
    lines=(home/file).read_text('utf8').splitlines()
    for n in range(a,b+1):say(file,n,lines[n-1])
log=json.loads((rec/'missing_worker.json').read_bytes())
for k in ('status','items','accepted','peak'):say(k,log[k])
say('administrative list length',len(log['admin']))
for key,path,h in log['admin']:
    f=rec/'lab_files'/sha(path.encode())
    say(key,f.name)
    if key[2] in ('CHECK_20261006_01.json','HANDED_20261006.json'):
        raw=f.read_bytes()
        say('raw saved fixture',f,'observed',sha(raw),'issued',h)
        say('folders',repr(json.loads(raw)['folders']))
for f in ('missing_worker.json','missing_rpc.bin','issuer.json'):
    say('original',f,sha((rec/f).read_bytes()))
say('diagnostic script raw final sha',sha(src.read_bytes()),'before',sys.argv[1])
