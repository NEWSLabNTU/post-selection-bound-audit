"""Same name protection with no file readers in the rename process."""
from pathlib import Path
import json,sys,subprocess,hashlib
D=Path(__file__).resolve().parent
PS='397aea849792d1b18129fba7d84124a23d7f1e3bb1d9ff941e88f471bed7ad36'
def sha(b):return hashlib.sha256(b).hexdigest()
def pair(p,x,user,support,names):
    def read(f):
        with f.open('rb') as stream:data=stream.read()
        if not stream.closed:raise OSError('open')
        return data
    with p.held(support/names[0],user,False) as left,x.inherited(support/names[1],user,False) as right:
        ids=[left,right]
        blobs=[read(support/n) for n in names]
    return ids,blobs
def retain(p,x,eq,shell,user,support,rec,pins,orig,before_names,after_names):
    old=support/'c2'
    with p.held(old,user),p.held(old/'records',user):
        trace=json.loads(x.read(old/'records',user,'source.before'))
        eq('same previous identities',trace['identity'],[list(x) for x in orig])
        eq('same previous pins',trace['hashes'],pins)
        eq('previous returned at failed rename',json.loads(x.read(old/'records',user,'driver.post'))['stage'],'PRESERVE')
        eq('previous no rename report',x.read(old/'records',user,'native.out'),b'')
    script=D/'save_separate_biz5.ps1'
    def native(step):
        with script.open('rb') as fh:data=fh.read()
        eq('script and stream',fh.closed and sha(data)==PS and script.resolve()==script,True)
        proc=subprocess.run([str(shell),'-NoLogo','-NoProfile','-NonInteractive','-File',str(script)],
                input=p.jsonb(dict(dir=str(support),owner=user,pins=pins,stage=step)),
                capture_output=True,shell=False,check=False)
        p.write(rec/(step+'.out'),proc.stdout,user)
        p.write(rec/(step+'.err'),proc.stderr,user)
        p.write(rec/(step+'.exit'),p.jsonb(dict(rc=proc.returncode)),user)
        if proc.returncode and b'because it is being used by another process' in proc.stderr:
            print('NATIVE SHARING CONFLICT '+step,file=sys.__stdout__,flush=True)
        eq('native '+step,proc.returncode,0)
        eq('error '+step,proc.stderr,b'')
        eq('actual '+step,len(proc.stdout.splitlines()),2)
        return proc.stdout.splitlines()
    before=[json.loads(k) for k in native('pre')]
    eq('ps before',[q['sha'] for q in before],pins)
    live,raw=pair(p,x,user,support,before_names)
    eq('last file identities',live,orig)
    eq('last file pins',[sha(f) for f in raw],pins)
    eq('sole directory',support.resolve(strict=True)==support and support.parent==D.parent/'work',True)
    eq('new names available',all(not (support/n).exists() for n in after_names),True)
    eq('archive disposition',b'|'.join(native('archive')),b'retained|retained')
    after=[json.loads(k) for k in native('post')]
    eq('acl and digests',before==after,True)
    eq('native after',sha(script.read_bytes()),PS)
    live,raw=pair(p,x,user,support,after_names)
    eq('same files',live,orig)
    eq('final file pins',[sha(f) for f in raw],pins)