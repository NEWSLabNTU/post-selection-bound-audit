"""Offline CL1207B controller. Effects are records in a synthetic journal only."""
from pathlib import Path
from hashlib import sha256
import json
import os
from contextlib import ExitStack

PARENT = 'cl829-mtr-nuplan-s20261007-a0001'
CHILD = PARENT[:-1] + '2'
CARD = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'
BASIS = '一次事先安排的排程暂停'
APPROVALS = ('owner7b','build','keys','mask','forward_release')
EXCEPTION = ('signed_cl1207','engineering_release','decision_before_results')
CONFIG = '395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4'

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def digest(data):
    return sha256(data).hexdigest()

def exclusive_server_locks(paths):
    # Reviewed server integration point only. Existing tmux owners must yield first.
    import fcntl
    with ExitStack() as stack:
        for path in paths:
            handle = stack.enter_context(open(path,'rb'))
            fcntl.flock(handle,fcntl.LOCK_EX | fcntl.LOCK_NB)
        return stack.pop_all()

def verified(receipts, pins, names):
    for name in names:
        require(name in pins and name in receipts, name)
        raw = receipts[name]
        require(digest(raw)==pins[name] and json.loads(raw)['approved'] is True,name)

def checkpoint(row, original, replica, receipts, request):
    require(row['kind']=='checkpoint_complete' and row['root_id']==PARENT,'lineage')
    for key in ('run_id','branch_id'):
        require(row[key]==request[key], key)
    require(row['epoch']==request['next_epoch'] and row['global_step']==2758*row['epoch'],'boundary')
    require(row['publication']['sha_readback'] is True,'publication')
    require(digest(original)==digest(replica)==row['checkpoint_sha256'],'checkpoint')
    require(len(receipts)==2 and receipts[0] and receipts[0]==receipts[1],'receipts')
    return dict(row,receipt_sha=digest(receipts[0].encode('utf-8') if isinstance(receipts[0], str) else receipts[0]))

class Offline:
    def __init__(self, folder, pins):
        self.path=Path(folder)/'synthetic.jsonl'
        self.pins=dict(pins)
        with self.path.open('x') as f:
            f.write(json.dumps({'phase':'waiting','pins':pins})+'\n')
        self.phase='waiting'
        self.seq=0
        self.time=0

    def advance(self, event, obs, receipts):
        require(self.phase!='blocked','blocked')
        previous=self.phase
        self.phase='blocked'
        require(obs['seq']==self.seq+1 and obs['time']>self.time,'stale')
        require(obs['gpu']==CARD and obs['config']==CONFIG and obs['exclusive']
                and obs['predecessor_success'] and not obs['foreign_claim'],'ownership')
        require(obs['owner']=={'training':'07','requested':'idle','forward_first':'idle',
                               'forward_after':'idle'}.get(previous,'idle'),'gpu owner')
        require(obs['watcher_quiescent'] and obs['starter_quiescent'],'legacy owners')
        detail={'event':event,'snapshot':obs,'receipts':{k:digest(v) for k,v in receipts.items()}}
        if previous=='waiting':
            require(not obs['attempt_exists'],'duplicate')
            if event=='forward_first':
                verified(receipts,self.pins,APPROVALS)
                self.forward_id=obs['forward_id']
                detail['exception']='void'
                phase='forward_first'
            else:
                require(event=='keep_starter' and not all(n in receipts for n in APPROVALS),'priority')
                phase='training'
        elif previous=='training':
            require(event=='intent' and obs['attempt']==PARENT and obs['attempt_exists'],'parent')
            verified(receipts,self.pins,APPROVALS+EXCEPTION)
            require(obs['decision_time']<obs['time'] and obs['no_results'] and
                    0<=obs['completed']<39 and not obs['request_exists'],'decision or boundary')
            self.intent=dict(run_id=obs['run_id'],branch_id=obs['branch_id'],
                             next_epoch=obs['completed']+1, token=digest(json.dumps(detail,sort_keys=True).encode()))
            require(self.intent['run_id'] and self.intent['branch_id'],'identity')
            detail['offline_intent']=self.intent
            phase='requested'
        elif previous=='requested':
            verified(receipts,self.pins,APPROVALS+EXCEPTION)
            require(event=='published' and obs['rc']==12 and obs['dead'] and obs['accepted']==self.intent
                    and obs['attempt']==PARENT and obs['request_exists'],'controlled exit')
            self.parent=checkpoint(obs['tip'],obs['source'].encode(),obs['replica'].encode(),
                                   obs['proof'],self.intent)
            detail['parent']=self.parent
            self.forward_id=obs['forward_id']
            phase='forward_after'
        elif previous in ('forward_first','forward_after'):
            verified(receipts,self.pins,APPROVALS)
            require(event=='returned' and obs['forward_id']==self.forward_id and self.forward_id
                    and obs['rc']==0 and obs['verified'] and obs['dead'],'forward terminal')
            if previous=='forward_first':
                require(not obs['attempt_exists'],'late starter')
                phase='start_once'
            else:
                verified(receipts,self.pins,EXCEPTION)
                require(obs['fresh_child'] and obs['child']==CHILD and obs['request_exists']
                        and obs['accepted']==self.intent and obs['attempt']==PARENT,'ancestry')
                require(checkpoint(obs['tip'],obs['source'].encode(),obs['replica'].encode(),
                                   obs['proof'],self.intent)==self.parent,'changed parent')
                detail.update(reason=BASIS,parent=self.parent,next_epoch=self.parent['epoch']+1)
                phase='resume_once'
        else:
            raise ValueError('consumed')
        with self.path.open('a') as f:
            f.write(json.dumps(dict(detail,phase=phase),sort_keys=True)+'\n')
            f.flush()
            os.fsync(f.fileno())
        self.phase=phase
        self.seq=obs['seq']
        self.time=obs['time']
        return phase
