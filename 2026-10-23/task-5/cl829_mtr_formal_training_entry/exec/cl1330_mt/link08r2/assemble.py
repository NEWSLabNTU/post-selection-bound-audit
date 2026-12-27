"""Offline, no deployments or contacts. New server callback only."""
from pathlib import Path
import hashlib,json
w=Path(__file__).resolve().parent;t=w.parent;x=t.parent
p=x/'cl1324_mt/custody139/auto139';j=x/'cl1311_mtr139_r2';r=t/'recovery139'
def sha(b):return hashlib.sha256(b).hexdigest()
def write(path,b):
 if isinstance(b,str):b=b.encode()
 if path.suffix=='.py':compile(b,path.name,'exec')
 with path.open('xb') as f:f.write(b)
def edit(s,lo,hi,new):
 a=s.index(lo);b=s.index(hi,a)
 return s[:a]+new+s[b:]
o=w/'overlay';d=w/'auto139'
o.mkdir();d.mkdir()
gate=(w/'terminal07.py').read_bytes()
write(o/'terminal07.py',gate)
write(d/'terminal07.py',gate)
for n in ('entry.py','gate_pc.py'):write(d/n,(p/n).read_bytes())
agg=(t/'final07b/exception30/aggregate30.py').read_bytes()
assert sha(agg)=='04c599bfb9a7bc127db70ded24b4cfe9fda1dbea267135234ba15389392c6cfd'
write(o/'aggregate30.py',agg)
src=(j/'pair139.py').read_text()
src=src.replace('    counts=[]\n    with (folder/',"""    counts=[]
    if cert:
        from aggregate30 import Census
        census=Census()
    with (folder/""")
src=src.replace('                z=metrics.compare(x,y)','                census.push(k,item,w,x,u,y,v)\n                z=metrics.compare(x,y)')
src=src.replace("        create(root/'comparison.json',encode(metrics.total(counts)))","""        total=metrics.total(counts)
        create(root/'comparison.json',encode(total))
        audit=census.finish()
        need(audit['counts']['all'][:7]==[3150786]+[total[k][3] for k in ('winner','ordered','all64')]+[total[k] for k in ('winner_changes','order_changes','set_changes')])
        create(root.dirs['audit']/'census08.json',encode(audit))
        need(not audit['hold_N4'])""")
assert src.count('census.')==2
write(o/'pair139.py',src)
src=(r/'site139.py').read_text().replace("MT139-CL1311-07-a01.CL1324","MT139-CL1311-07-a01.CL1330_08")
src=src.replace("    for p in (base('07'),base(s)):", """    from terminal07 import A,B,V,JOB,BASE,RES
    for p in (base('07'),base(s),A,B,V,V/'reserved',JOB,BASE,RES,BASE/'journal'):
        if p not in (base('07'),A,V/'reserved'):need(not os.path.lexists(p/'HOLD'))""")
src=src.replace('max(32000,minimum)','max(12288,minimum)').replace("('shared','exclusive'))","('shared','exclusive','group_idle'))")
write(o/'site139.py',src)
src=(r/'control.py').read_text()
src=edit(src,'def prior07','def authorize',"""def prior07(release,package):
    from terminal07 import released
    released(release,package)
    stop_check('08')

""").replace('def authorize(s,package):',"def authorize(s,package):\n    need(s=='08')")
src=src.replace("    if s=='08':prior07(rel,package)\n    else:need(rel['prior_closed'] is None)","    prior07(rel,package)")
src=src.replace('    diagnostics=reconcile(root)',"""    diagnostics=reconcile(root)
    census=root.dirs['audit']/'census08.json'
    need(read(census)['hold_N4'] is False)
    prior07(release,package)""").replace('diagnostics=diagnostics,scientific_release=False','diagnostics=diagnostics,census_sha=sha_file(census),scientific_release=False')
write(o/'control.py',src)
assert sha((j/'PACKAGE.sha256').read_bytes())=='b0fd73f4b0f228be0cd7aca7fe7d439b5901aee80c73a33cb49a5af171cb7965'
mapping={n:h for h,n in [line.split('  ') for line in (j/'PACKAGE.sha256').read_text().splitlines()]}
for n,h in mapping.items():assert sha((j/n).read_bytes())==h
for f in o.iterdir():mapping[f.name]=sha(f.read_bytes())
m=''.join(h+'  '+n+'\n' for n,h in sorted(mapping.items())).encode()
write(o/'PACKAGE.sha256',m)
package=sha(m)
print('overlay',package)
src=(p/'builder.py').read_text()
src=edit(src,'    closed=None','    status=verified',"""    record,delta,authorization=prior
    from .terminal07 import verify,BASE
    closed=record['review']['closed']
    need(record==verify(closed))
    src=BASE/'overlay'
    raw=verified(src/'PACKAGE.sha256',PACKAGE08)
    aug={}
    for line in raw.decode().splitlines():
        pin,n=line.split('  ')
        need(Path(n).name==n and n not in aug)
        aug[n]=verified(src/n,pin) if n in ('control.py','site139.py','pair139.py','aggregate30.py','terminal07.py') else verified(D/n,pin)
    need(set(aug)==set(files)|{'terminal07.py','aggregate30.py'})
    files=aug
    chainfiles['PACKAGE.sha256']=raw
    package=PACKAGE08
""")
src=src.replace("rel=encode(dict(run=run,","rel=encode(dict(run=run,exception=record['review'],delta=delta,authorization08=authorization,")
write(d/'builder.py',"PACKAGE08='"+package+"'\n"+src)
src=(r/'parent.py').read_text()
src=src.replace("BASE=h.HOME/'MT139-CL1311-07-a01.CL1324'","from .terminal07 import BASE,guard,verify,TRANSFER")
src=src.replace('    for root in (OLD,BASE,h.J,RES):','    guard()\n    for root in (BASE,h.J,RES):')
src=edit(src,'    def claim_sole_terminal','    def direct',"""    def claim_sole_terminal(self,event):
        private(BASE);private(OLD)
        need(socket.gethostname()=='newslab-server139' and h.D==BASE/'auto139')
        clear()
        absent(h.J,RES,BASE/'clearance.json',BASE/'source'/'release08.json')
        from .custody import review
        review(BASE/'reviews')
        auth=read(BASE/'transfer.json')
        need(sha(auth)==self.transfer_sha)
        a=parse(auth)
        self.supplement=a['supplement']
        need(a==dict(run=RUN,next_run=NEXT,owner='SOLE_139',pc='RETIRED',transfer=TRANSFER,
             delta=self.delta,package08=h.b.PACKAGE08,supplement=self.supplement,issue08='UNUSED',
             review08=a['review08'],scope='EXCEPTION_07B_ONLY'))
        need(digest(a['review08']) and sha(read(BASE/'review08'))==a['review08'])
        self.record=verify(self.supplement)
        RES.mkdir(mode=0o700)
        h.syncdir(BASE)
        reserve('transfer',auth)
        return sha(event)
""")
src=edit(src,'        need(argv==','        clear()',"""        need(tag=='issue08' and argv==['/bin/bash','--noprofile','--norc','-c',obj['command']])
""")
src=edit(src,'    def authenticate_capture','    def wait_verified_decisions','')
src=src.replace('msg=enc(dict(event=',"msg=enc(dict(delta=self.delta,package08=h.b.PACKAGE08,exception=self.record['review'],event=")
src=src.replace('        site=resources(self.slot)',"""        need(verify(self.supplement)==self.record)
        site=resources(self.slot)""")
src=src.replace("max(32000,minimum)","max(12288,minimum)").replace("('shared','exclusive'))","('shared','exclusive','group_idle'))")
write(d/'parent.py',src)
src=(r/'handoff.py').read_text().replace("J = HOME / (g.RUN + '.CL1323')","J = HOME / (g.RUN + '.CL1330_08') / 'journal'")
src=edit(src,'    if tag == TAG:', '    try:',"""    need(tag=='issue08')
    argv=['/bin/bash','--noprofile','--norc','-c',command]
""")
src=edit(src,"    b.verified(D/'CALLER.tsv'","    b.verified(source/'release07.json'",'')
src=src.replace("terminal=TAG","terminal='EXCEPTION_07B'").replace('    syncdir(HOME)','    syncdir(J.parent)')
src=edit(src,'        cmd,st,r = capture','        record = encode(result)',"""        result=parent.record
""")
src=src.replace("J/(TAG+'.out'),result['transport_stdout']","result,approved_sha,parent.transfer_sha")
src=src.replace("+g.PACKAGE+"," +b.PACKAGE08+")
src=src.replace("save('DEFERRED',encode(dict(phase=phase,time=now())))","""save('DEFERRED',encode(dict(phase=phase,time=now(),request=sha(request),
                transfer=parent.transfer_sha,decision=sha(decision),facts=sha(facts),issue08='UNUSED')))""")
write(d/'handoff.py',src)
src=(r/'custody.py').read_text().replace("    msg=read(RES/'challenge')","    msg=read(RES/'challenge')\n    need(parse(msg)['delta']==delta)")
src=src.replace("('resource_proof','peak_proof','priority_proof')","('resource_proof','priority_proof')").replace('    need(type(lo)',"""    need(sched['mode'] in ('shared','exclusive','group_idle'))
    if sched['mode']=='group_idle':
        need(sched['exclusive'] is False and sched.get('peak_proof') is None and sched['peak_mib'] is None and sched['margin_mib'] is None)
    else:need(digest(sched['peak_proof']))
    need(type(lo)""")
write(d/'custody.py',src)
write(d/'DELTA.tsv',''.join(sha(f.read_bytes())+'\t'+f.name+'\n' for f in sorted(d.iterdir())))
print('delta',sha((d/'DELTA.tsv').read_bytes()))
