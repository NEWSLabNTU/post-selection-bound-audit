"""PC only. Use pinned source text. No runner, host or data access."""
from pathlib import Path
import contextlib,difflib,hashlib,sys,traceback
W=Path(__file__).resolve().parent
OLD=W.parent/'b01_diagnostic_1228'
EXPECTED={
    "REQ_D01.sh": "7682ac18b161099c4db37c0db6b0f192f57d3559031219b80efc1aec183bbb6c",
    "REQ_G01.sh": "2f9894d1bcea52bf00ca82c18e79f435fa1300f4fb37a31b1ee3a7f6ca5affa7",
    "REQ_F01.sh.in": "6db747990aaa625a2d14feedf1523a4a71139a96b4aa9e062b736d6abdc430de",
    "REQ_J01.sh.in": "7fd6b72dd35d2d8ea31c4c9c1ad80967d9fe2979bfad03f8e508f10e0d3b9663"
}
SWAP={
  8:('from importlib import metadata','from importlib import metadata as package_metadata'),
 24:("    versions={k:metadata.version(k) for k in ('torch','numpy')}","    versions={k:package_metadata.version(k) for k in ('torch','numpy')}"),
141:("CASE='DEV08_CAUSE28'","CASE='DEV08_CAUSE28_R2'")}
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(key,obs,exp):
    print(key,'observed',obs,'expected',exp,flush=True)
    if obs!=exp:raise ValueError(key)
def put(name,raw):
    p=W/name
    with p.open('xb') as f:f.write(raw)
    eq('readback '+name,sha(p.read_bytes()),sha(raw))
def make():
    patch=[]
    for name,old_sha in EXPECTED.items():
        raw=(OLD/name).read_bytes()
        eq('original '+name,sha(raw),old_sha)
        old=raw.decode('utf-8').splitlines(keepends=True)
        current=list(old)
        for i,(before,after) in SWAP.items():
            eq('edit '+str(i),old[i-1],before+'\n')
            current[i-1]=after+'\n'
        bundle=lambda lines:[line for line in lines if line.startswith('BUNDLE=')]
        eq('package count',len(bundle(current)),1)
        eq('literal package '+name,sha(''.join(bundle(current)).encode()),sha(''.join(bundle(old)).encode()))
        eq('changed lines',[i for i,(a,b) in enumerate(zip(old,current),1) if a!=b],list(SWAP))
        eq('original remains '+name,sha((OLD/name).read_bytes()),old_sha)
        put(name,''.join(current).encode())
        patch.extend(difflib.unified_diff(old,current,fromfile=OLD.name+'/'+name,tofile=W.name+'/'+name,n=1))
    put('bindings_r2.diff',''.join(patch).encode())
if __name__=='__main__':
    with (W/'records/make_r2.txt').open('x',encoding='utf-8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:make()
        except Exception:traceback.print_exc();sys.exit(1)
