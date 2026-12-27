"""PC foreground adapter only. No launcher, credentials, registry or handles created here.
The trusted original registrar must authenticate both stations and the PC role,
check unspent/exclusive status, and durably claim before yielding live. Failure,
including context exit errors, must retain the claim and stop the stage.
"""
from contextlib import contextmanager
from pathlib import Path
from hashlib import sha256

BASE = Path(__file__).resolve().parents[1]
T5 = BASE.parents[1]
CUSTODY = T5 / 'cl1330_keyan10/wf/approval22/service_pc01/custody.py'
RELAY = BASE / 'r2/relay30.py'
C_SHA = '78bafd20279b5064ce31dc734cd7a5a6dafb9c25f9d0c14ed0390f738b37a932'
R_SHA = '93ce833f7f938b47ee699fc11580038ab18ded9b82fcda7338c8689749f6286e'


def need(ok):
    if not ok:
        raise ValueError('WF channel hold')


def checked(module,path,pin):
    need(Path(module.__file__).resolve(strict=True)==path)
    need(sha256(path.read_bytes()).hexdigest()==pin)


class Single:
    """Construct inside the trusted PC registrar after original module verification.
    No CLI or self-authentication. One instance belongs to one signed stage.
    """
    def __init__(self,registrar,custody,relay30,stage):
        checked(custody,CUSTODY,C_SHA)
        checked(relay30,RELAY,R_SHA)
        need(RELAY.parents[3]==T5 and stage in relay30.STAGES)
        self.authority,self.c,self.r,self.stage=registrar,custody,relay30,stage
        self.entered=self.taken=False
        self.ready=None

    @contextmanager
    def consume_once(self,stage):
        need(self.entered and not self.taken and self.stage==stage)
        self.taken=True
        with self.authority.consume_once(stage) as live:
            s=self.r.validate(live.spec)
            need(s['stage']==stage and live.truth_join is False)
            need(live.pair_sha256==self.r.pair_sha(s,live.public241,live.public142))
            if stage!='project':
                p=live.prior_pins
                need(type(live.forward_exit) is int and live.forward_exit==0 and live.no_stop is True)
                need(set(p)=={'permit','access','done'} and len(set(p.values()))==3)
                need(p['done']==live.forward_done_sha256)
            for name in ('approved_binary_handles','authenticated_closure','commit_and_readback'):
                need(callable(getattr(live,name)))
            self.ready=live.pair_sha256
            yield live

    def run(self):
        need(not self.entered)
        self.entered=True
        result=self.c.relay_stage(self,self.r,self.stage)
        need(self.taken and self.ready==self.r.token(result))
        return result
