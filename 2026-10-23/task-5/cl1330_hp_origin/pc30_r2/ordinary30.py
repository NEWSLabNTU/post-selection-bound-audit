"""Separate ordinary-domain collector. Invoke only after the authenticated wait and reader exit."""
import os,json,stat
from pathlib import Path
from custody30.channel import H,C,need
from custody30 import collect
from isolation import Ordinary
from relay30 import ordinary

class Collector:
    def __init__(self,t,b,policy,status,live_exit,finish):
        self.t,self.binding,self.status=t,b,status
        self.ordinary_namespace=Ordinary(t.plan,policy)
        self.caller_run,self.evaluation_id=t.independent_run,t.identity
        self.live_exit,self.finish=live_exit,finish
        self.r=b.verify(t.identity,t.plan,t.independent_run)
        self.parent_digest=self.r['parent_sha256']
        self.pins={n:h for h,n in (row.split('\t') for row in t.manifest.decode().splitlines())}
        self.path=Path(__file__).resolve().parent
        self.seen=False
    def verify_immutable_bundle(self,pin,r):
        need(pin==H(self.t.manifest)==self.t.bundle and r==self.r)
        need(self.parent_digest==self.pins['ho_label.py'])
        return self.pins['ho_evidence.py']==r['evidence_program_sha256']
    def observer_at_exit(self,pid,tick,fp):
        return self.live_exit(pid,tick,fp,self.status)
    def bound_evidence_source(self,digest):
        p=self.code/'ho_evidence.py'
        need(not p.is_symlink() and H(p.read_bytes())==digest)
        return str(p)
    def check_original_exit(self,b,rc):
        return b==self.binding and str(self.rc)==rc
    def reconcile_and_hold_if_incomplete(self,b,receipt):
        need(b==self.binding and not self.seen)
        self.seen=True
        root=Path(self.r['run_root'])
        post=Path(b.ev)/'POST_EXIT.json'
        seal=root/'MAIN_SEAL.json'
        self.ordinary_namespace.allow(str(post),str(seal),receipt)
        report=json.loads(post.read_bytes())
        need(report['label_openings']==1 and report['disagreements']==[])
        need(report['4_exit']['raw']==self.rc and report['run']['binding_sha256']==b.fingerprint())
        raw=ordinary(receipt)
        marker=ordinary(str(seal))
        fields=json.loads(marker)
        need(set(fields)=={'WRITE_RECEIPT.json','RESULTS_MAIN.json'})
        need(fields['WRITE_RECEIPT.json']==H(raw) and fields['RESULTS_MAIN.json']==report['results_main_sha256'])
        need(json.loads(raw)['readback'] is False and json.loads(raw)['status']=='written')
        return self.finish(b,self.status,H(raw),H(marker),H(post.read_bytes()))
    def once(self,code):
        self.code=Path(code)
        self.rc=os.waitstatus_to_exitcode(self.status)
        if self.rc<0:self.rc=128-self.rc
        return collect(self,self.binding,self.rc)
