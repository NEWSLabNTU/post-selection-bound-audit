from progress import *
import subprocess,ast
def fullcheck(q):
 rc=q.with_name('CLAIMS_'+q.stem+'.txt')
 assert all(h(x)==d and d in t(rc) for x,d in claims(q).values())
 assert h(q) in t(rc) and 'flags: 0' in t(rc) and t(rc).strip().endswith('RESULT: PASS')
 print('PASS',q.name,len(claims(q)),h(q))
if __name__=='__main__':
 verify()
 d=p(24).parent.parent/'cl1312_118'
 s=T/'cl1312_wf_restricted_handoff'
 e=T/'cl829_mtr_formal_training_entry/exec'
 for q in (p(1),p(2),s/'REQUEST_WF_HANDOFF_CL1312.md',d/'REQUEST_CL1312_118_r2.md',T/'cl1312_hp_origin/HANDOFF_CL1312.md',T/'cl1312_hp_combo/HANDOFF_CL1312_r2.md',e/'cl1312_139/REPORT_139_CL1312_r2.md'):
    fullcheck(q)
 for line in t(D/'hp/pins.tsv').splitlines():
    pin,src=line.split('\t');assert h(T/src)==pin
 assert all(h(s/k)==v for k,v in j(s/'FILES.json').items())
 for a in ['hp','wf','q6','mt']:
    for f in (D/a).glob('*.py'):
        ast.parse(t(f));print('parsed',str(f.relative_to(D)),h(f))
 for n in [9614,9618]:progress(n)
 for n,f in [(9615,'limits241'),(9617,'paths241')]:
    z=sshcheck(n,241,W/(f+'.sh'))
    print(n,z.splitlines()[0],'metadata chain matched',h(W/(f+'.sh')))
 print('241 /home capacity B after 3 x round(9676711982), before other commitments',1332663263232-3*((9676711982+4095)//4096)*4096)
 print('241 #9618 available less HP baseline; less numeric-only scenario as well',113466122240-74832956439,113466122240-74832956439-6908580576)
 a=e/'cl1311_mtr139_r2/collect07cl1312a02.out'
 assert h(a)=='e402f5f2c7b52a1cf76504a424fc397f5f8debf642f496a24866d646c87ddcea'
 assert j(a.with_suffix('.status'))['stdout']==h(a) and 'COUNT formal 3403 1905924' in t(a)
 print('139 F at 22:06:12',1905924/3150786)
 for start,items in [('20:58:32',16859),('21:52:52',1510924)]:
    time=lambda v:datetime.fromisoformat('2026-12-16T'+v+'+08:00')
    v=(1905924-items)/(time('22:06:12')-time(start)).total_seconds()
    print('F',start,v,time('22:06:12')+timedelta(seconds=(3150786-1905924)/v))
 for x in ('142c','133b'):
    z=t(W/('obs'+x+'.txt'))
    assert h(W/('check'+x+'.sh')) in z and z.strip().endswith('status 0')
    print(z.splitlines()[0])
 z=t(W/'obs142c.txt');b=[float(i) for i in re.findall('"end_s":([0-9.]+)',z)]
 assert len(b)==7 and b[-1]==b[-2]
 for period in [(b[4]-b[0])/4,b[4]-b[3]]:
    print('142 seconds/epoch',period,'proxy',datetime.fromisoformat('2026-12-16T21:58:45+08:00')+timedelta(seconds=period*28-(b[-1]-b[4])))
 z=sshcheck(9616,243,T/'cl1309_keyan10/work/check243.sh')
 print('243 #9616 PC',j(ssh/'9616_10.4.42.243/meta.json')['start'],'host',z.splitlines()[0])
 for line in z.splitlines():
    if 'SHARD_CHECK ' in line and '"gate": ' in line:
        print(line.split('SHARD_CHECK ')[1].split(' ')[0],json.JSONDecoder().raw_decode(line.split('"gate": ')[1])[0])
 m=D/'mt'
 for speed in (5.54162,6.83728):
    cmd=[sys.executable,'-B',str(m/'compare.py'),'--epoch','2026-12-16T22:06:12+08:00','--time06','2026-12-16T22:06:26+08:00','--n06','1708674','--v06',str(speed),'--n07','0','--prep','2','--arm','0.5','--tail','2','--tail06','2','--link','0.25','--f8',str(29.42*.11390)]
    print(subprocess.check_output(cmd).decode().replace('\r',''))
