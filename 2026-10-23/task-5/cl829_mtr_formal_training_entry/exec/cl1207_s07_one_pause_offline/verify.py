from pathlib import Path
import json,struct
from handoff import (Offline, CARD, CONFIG, PARENT, CHILD, APPROVALS, EXCEPTION, digest, require)
from boundary import check,compare_state,capture,report
root=Path(__file__).resolve().parent/'synthetic'
root.mkdir()
receipts={n:json.dumps(dict(name=n,approved=True)).encode() for n in APPROVALS+EXCEPTION}
pins={k:digest(v) for k,v in receipts.items()}
def new(name):
    path=root/name
    path.mkdir()
    return Offline(path,pins)
def obs(i,owner='idle',**kw):
    row=dict(seq=i,time=i+10,gpu=CARD,config=CONFIG,exclusive=True,predecessor_success=True,
             foreign_claim=False,owner=owner,watcher_quiescent=True,starter_quiescent=True,
             attempt_exists=i>1,attempt=PARENT,forward_id='synthetic-wf',verified=True,dead=True,rc=0)
    row.update(kw)
    return row
def reject(name,func):
    try:
        func()
    except (ValueError,FileExistsError) as exc:
        print('REFUSED',name,str(exc))
        return
    raise RuntimeError(name)
first=new('early')
require(first.advance('forward_first',obs(1),receipts)=='forward_first','first')
require(first.advance('returned',obs(2,attempt_exists=False),receipts)=='start_once','starter')
print('EARLY void then start once')
reject('duplicate',lambda:Offline(root/'early',pins))
reject('occupied',lambda:new('occupied').advance('forward_first',obs(1,'07'),receipts))
reject('active watcher',lambda:new('watcher').advance('forward_first',obs(1,watcher_quiescent=False),receipts))
reject('stale',lambda:new('stale').advance('forward_first',obs(0),receipts))
reject('missing approval',lambda:new('missing').advance('forward_first',obs(1),{}))
def late(name):
    flow=new(name)
    flow.advance('keep_starter',obs(1),{})
    flow.advance('intent',obs(2,'07',decision_time=1,no_results=True,completed=1,request_exists=False,
                               run_id='fake',branch_id='fixture'),receipts)
    return flow
def terminal(flow,i,rc,copy='synthetic'):
    tip=dict(kind='checkpoint_complete',root_id=PARENT,run_id='fake',branch_id='fixture',
             epoch=2,global_step=5516,publication=dict(sha_readback=True),checkpoint_sha256=digest(b'synthetic'))
    return obs(i,rc=rc,accepted=flow.intent,request_exists=True,tip=tip,source='synthetic',replica=copy,
               proof=['digest','digest'],fresh_child=True,child=CHILD)
flow=late('normal')
flow.advance('published',terminal(flow,3,12),receipts)
require(flow.advance('returned',terminal(flow,4,0),receipts)=='resume_once','resume')
print('LATE epoch 2 -> 3 once')
reject('duplicate resume',lambda:flow.advance('returned',terminal(flow,5,0),receipts))
bad=late('copy')
reject('replica',lambda:bad.advance('published',terminal(bad,3,12,'other'),receipts))
bad=late('forward')
bad.advance('published',terminal(bad,3,12),receipts)
reject('failed forward',lambda:bad.advance('returned',terminal(bad,4,1),receipts))
state={k:digest(k.encode()) for k in ('weights','optimizer','scheduler','python','numpy','torch_cpu','loader_generator')}
state.update(cuda=[digest(b'gpu')],scaler=None,precision='32-true',epoch=2,step=5516,lr_hex=[float.hex(0.0001)],scheduler_last_epoch=2)
order=list(range(128))
restored=dict(state,sampler_epoch=3,indices=order)
compare_state(state,restored,1,order,2)
reject('order',lambda:compare_state(state,dict(restored,indices=order[::-1]),1,order,2))
reject('lost CUDA',lambda:compare_state(state,dict(restored,cuda=[]),1,order,2))
compare_state(dict(state,scaler=digest(b'amp'),precision='mixed'),dict(restored,scaler=digest(b'amp'),precision='mixed'),1,order,2,True)
print('STATE synthetic digest contract, inactive and active scaler')
meta=dict(epoch_completed=2,global_step=5516,lr_hex=state['lr_hex'],at_epoch_boundary=True)
(root/'meta').write_text(json.dumps(meta))
for side in range(2):
    with (root/str(side)).open('x') as f:
        for j in range(6):
            batch=j if side else 11023+j
            step=([5514,5514,5514,5514,5515,5516],[5516,5516,5516,5517,5517,5517])[side][j]
            row=dict(epoch=2+side,batch_idx=batch,global_step=step,loss_dtype='torch.float32',
                     loss_hex=struct.pack('<f',1+j/10).hex(),lr_hex=meta['lr_hex'])
            f.write(json.dumps(row)+'\n')
result=report(root/'0',root/'1',root/'meta',root/'window.json')
require(result['status']=='HOLD_OWNER_REVIEW','loss window')
print('LOSS paired five plus five',result['status'])
reject('step gap',lambda:check(result['before'],result['after'],dict(meta,global_step=5517)))
print('PASS offline only')

