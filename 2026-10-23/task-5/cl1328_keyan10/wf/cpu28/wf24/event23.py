"""Server scheduling adapter. Only the authenticated original operator may call.
The event is the original issuer's trusted in-process capability, never JSON.
Uses its real slot transaction and original adjudicated records, no signing key.
"""
from .server23 import (HOME,OP,RUN,OWNER23,PINS,PRIORITY,MH,ZH,GPU,need,sha,
                       wire,put,sync,held,exact,issue_once)
from pathlib import Path
import json,time

SLOT=HOME/(RUN+'.issue23')
class Origin:
    def __init__(self,event):
        self.event=event
    def verify_origin(self,op,run,owner,pins,entry):
        self.entry=entry
        return self.event.authenticate(op,run,owner,pins,entry,sha(Path(__file__).read_bytes()))
    def server_is_sole_issuer_and_pc_disabled(self,run):
        return self.event.exclusive_source(run,'241',legacy_pc_disabled=True)
    def authenticated_scheduling_records(self,run,gpu):
        need((run,gpu)==(RUN,GPU))
        self.raw=dict(self.event.originals(RUN,PRIORITY[:4]))
        need(set(self.raw)==set(PRIORITY[:4]))
        # pc_prerecord is the historic schema key. Never attribute this to a PC.
        self.scope=dict(issuer='server-241',operator=OP,run=RUN,owner=OWNER23,
            authority=PINS,manifest=MH,zip=ZH,gpu=GPU,entry=self.entry,
            inputs={k:sha(v) for k,v in self.raw.items()},at=time.time_ns())
        self.pre=wire(self.scope)
        return dict(self.raw,pc_prerecord=self.pre)
    def validate_full_sequence(self,packet,records):
        need(records==dict(self.raw,pc_prerecord=self.pre))
        seq=json.loads(self.raw['priority_confirmation'])
        need(seq==json.loads(packet)['sequence'])
        need(self.event.verify_approved_revision(RUN,packet,self.pre) is True)
        for key in ('both_original_readbacks','both_true_exits','full_and_32_accepted',
                    'actual_release','continuous_interval','HP07_order','resources_and_limits',
                    'site_and_runtime','unused_scope','technical_pass','private_outputs',
                    'operator_and_review_bindings'):
            need(self.event.verify_fact(key,packet,dict(self.raw)) is True)
        self.gh=sha(packet)
        return True
    def claim_single_slot(self,run,gh,records):
        need((run,gh)==(RUN,self.gh) and records==dict(self.raw,pc_prerecord=self.pre))
        need(self.event.claim_exclusive_once(RUN,GPU,gh,sha(self.pre)) is True)
        SLOT.mkdir(mode=0o700)
        sync(HOME)
        held(SLOT)
        need(put(SLOT/'ACTIVE.json',self.scope)==sha(self.pre))
        return self.slot_still_valid(run,gh)
    def slot_still_valid(self,run,gh):
        need((run,gh)==(RUN,self.gh) and exact(SLOT/'ACTIVE.json')==self.pre)
        return self.event.exclusive_live(RUN,GPU,gh)
    def commit_receipt_and_handover(self,run,pin):
        need(run==RUN)
        return self.event.finish_and_release(RUN,GPU,self.gh,pin)
def on_release(root,event):
    return issue_once(root,Origin(event))
