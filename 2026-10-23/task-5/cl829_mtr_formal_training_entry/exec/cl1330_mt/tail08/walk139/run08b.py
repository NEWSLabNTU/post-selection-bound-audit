"""Test only. One 08B attempt through the real sender text: classify, ticket, packet, job.sh, entry, collect. run08b.py ROOT [CASE]"""
import sys,json,os,subprocess,shutil,time
from common import *
root=Path(sys.argv[1]).resolve();sys.path.insert(0,str(root/'pc/b08'));import wire08b as T
def shell(raw):
    env=dict(os.environ,PATH=posix(root/'bin')+':/usr/bin:/bin',MSYS2_PATH_TYPE='strict')
    e={k:v for k,v in os.environ.items() if k not in ('PATH','Path')};e['PATH']=str(root/'bin')+':/usr/bin:/bin'
    p=subprocess.run([BASH,'--noprofile','--norc','-c','PATH='+posix(root/'bin')+':/usr/bin:/bin; exec bash --noprofile --norc -s'],input=raw,capture_output=True,env=e)
    return p.returncode,p.stdout.decode('utf-8','replace'),p.stderr.decode('utf-8','replace')
def classify():
    rc,out,err=shell(T.ask((T.D/'classify08.py').read_bytes()))
    line=[l for l in out.splitlines() if l.startswith('{')]
    return (json.loads(line[0]) if line else None),rc,out,err
def documents():return b'synthetic ruling\n',b'synthetic review\n',b'synthetic request\n'
def ticket(seen,**change):
    r,v,q=documents();names=T.listing()
    a=dict(attempt='08B',run='MT139-CL1311-08-a01',scope='08B_SUPPLEMENT_ONLY',verdict='PASS',request=sha(q),ruling=sha(r),independent_review=sha(v),implementation=sha(names),
        classified=sha(enc(seen)),original=dict(START=json.loads((root/'subst.json').read_bytes())['digests']['4dbec96c9242c625f652c0002c60dd5d6c5bc5b371f27e04dbaccc48c1f24f27'],HOLD=sha(enc(dict(category='ValueError',parent=json.loads((root/'h/MT139-CL1311-08-a01/PARENT').read_bytes())))),EXIT=sha(b'1\n')))
    a.update(change);return enc(a),sha(names)
def issue(tk,impl,seen):return shell(T.packet(impl,tk,sha(tk),*documents(),b'2026-12-22T00:00:00+08:00\n'+enc(seen)+b'2026-12-22T00:00:01+08:00\n'))
# scenario -> the row that the classifier must name, the state that the collector must report
WANT=dict(gpu=('RESOURCE_MARGIN','SEALED'),ram=('RESOURCE_MARGIN','SEALED'),driver=('CARD_OTHER','NOT_APPLICABLE'),diag=('EARLIER','NOT_APPLICABLE'),
          stage=('STAGE','NOT_APPLICABLE'),produce=('STAGE','NOT_APPLICABLE'),clean=('CLOSED','NOT_SENT'))
def collect(tk,impl):
    rc,out,err=shell(T.ask((T.D/'receive08b.py').read_bytes(),impl,sha(tk)))
    line=[l for l in out.splitlines() if l.startswith('{')]
    return (json.loads(line[0]) if line else None),rc,out,err
def tree(p):
    z={}
    for d,_,fs in os.walk(p):
        for f in fs:
            q=Path(d)/f;s=q.stat();z[str(q)]=(s.st_size,s.st_mtime_ns,sha(q.read_bytes()))
    return z
OUT=root/'h/MT139-CL1311-08-a01.CL1330_08B';JOB=root/'h/MT_CL1330_08B'
def show(name,**k):print(json.dumps(dict(case=name,**k),sort_keys=True))
if __name__=='__main__':
    began=time.time();before=tree(root/'h/MT139-CL1311-08-a01')
    seen,rc,out,err=classify();show('classify',row=seen and seen['row'],why=seen and seen['why'],frames=seen and seen['frames'],rc=rc,err=err[-300:])
    tk,impl=ticket(seen);scenario=json.loads((root/'fix.json').read_bytes())['scenario'];pc=None
    if WANT[scenario][0]!='RESOURCE_MARGIN':
        try:issue(tk,impl,seen);pc='sent'
        except ValueError:pc='refused on the PC'
        T.classified=lambda raw:sha(enc(seen))   # the program on the host must refuse by itself as well
    rc,out,err=issue(tk,impl,seen)
    show('issue',rc=rc,out=out.splitlines()[-3:],err=err[-400:])
    # The real tmux returns at once; wait for the job it holds.
    for _ in range(240):
        if not JOB.exists() or (JOB/'EXIT').exists():break
        time.sleep(.25)
    z,rc,out,err=collect(tk,impl)
    show('collect',rc=rc,state=z and z['state'],row=z and z.get('row'),failure=z and z.get('failure'),sha=z and z.get('sha'),err=err[-300:],tail=out.splitlines()[-2:] if not z else None)
    if z and z['state']=='SEALED':
        s=z['supplement'];show('supplement',**{k:s[k] for k in ('scientific_release','release','union','ordered','summary','census','gap_count')},cause=s['original']['cause'],reading=s['reading_after'])
    same=tree(root/'h/MT139-CL1311-08-a01')==before
    show('original_tree',unchanged=same,files=len(before),seconds=round(time.time()-began,1))
    got=(seen and seen['row'],z and z['state']);ok=got==WANT[scenario] and same and pc in (None,'refused on the PC')
    print('PASS' if ok else 'FAIL','scenario',scenario,'| got',got,'| want',WANT[scenario],'| sender',pc);sys.exit(not ok)
