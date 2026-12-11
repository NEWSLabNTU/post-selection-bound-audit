"""P3 external deadline injection and original89 assertions on returned report."""
from pathlib import Path
import hashlib,json,os,subprocess,sys
import p2_fixture_bootstrap as B
T=B.T;ROOT=B.ROOT
exchange=T.FileJournal.exchange
def shortened(self,payload,role):
    saved=self.session.transport['ack_wait_hours']
    inject=role=='C1' and self.session.generation==1
    if inject:self.session.transport['ack_wait_hours']=2/3600
    try:return exchange(self,payload,role)
    finally:
        if inject:self.session.transport['ack_wait_hours']=saved
T.FileJournal.exchange=shortened
detached=T.detached_argv
def new_entry(*a,**k):
    argv=detached(*a,**k);assert argv[2]==str(ROOT/'p2_remote_entry.py');argv[2]=str(Path(__file__).resolve());return argv
T.detached_argv=new_entry
synthetic=T.run_truth_stage
def checked_run(*a,**k):
    report=synthetic(*a,**k)
    if k.get('continuing'):
        import p3_original_assertions as A
        import cl286_constructed as CC
        class Strict(CC.Checks):
            def eq(self,*a,**k):
                ok=super().eq(*a,**k)
                if not ok:raise AssertionError(self.items[-1])
                return ok
            def true(self,*a,**k):
                ok=super().true(*a,**k)
                if not ok:raise AssertionError(self.items[-1])
                return ok
        checks=Strict()
        A.assert_success(checks,ROOT/'inputs',report,report['accesses'],ROOT/'truth_run_01',ROOT/'source08')
        assert len(checks.items)==89 and all(r['ok'] for r in checks.items)
        obs=[json.loads(l) for l in B.OBS.read_text().splitlines()]
        spawns=[r['role'] for r in obs if r['kind']=='before_spawn']
        order=['A1','A2','A3']+[p+str(i) for i in range(1,7) for p in ('B','C')]
        assert spawns==order,spawns
        assert len(list((ROOT/'truth_run_01').glob('cross_*.completed.json')))==6
        forbidden=[r for r in obs if r['kind'] in ('forbidden_open','hdf5_sentinel','truth_sentinel')];assert not forbidden
        with (ROOT/'P3_ACCEPTANCE.json').open('x',encoding='utf-8') as f:json.dump(dict(passed=True,assertions=checks.items,spawns=spawns,forbidden=forbidden,first_five_opens=[r['opens'] for r in report['accesses'][:5]]),f,indent=2)
    return report
T.run_truth_stage=checked_run
if __name__=='__main__':
    subprocess.run(['ionice','-c2','-n7','-p',str(os.getpid())],check=True)
    raise SystemExit(T.main())
