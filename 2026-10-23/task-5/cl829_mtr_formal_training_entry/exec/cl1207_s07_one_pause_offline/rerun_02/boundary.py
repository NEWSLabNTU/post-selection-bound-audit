"""Offline comparison of captured state digests and actual rank-zero training logs."""
import json
import math
import struct
import sys
from pathlib import Path
from collections import deque
from itertools import islice
from handoff import digest, require

def compare_state(saved, restored, visible, order, epoch, amp=False):
    # Input digests from the checkpoint and matching restore hooks, before draws.
    for key in ('weights','optimizer','scheduler','python','numpy','torch_cpu','loader_generator'):
        value=saved[key]
        require(len(bytes.fromhex(value))==32 and restored[key]==value,key)
    require(saved['cuda']==restored['cuda'] and len(saved['cuda'])==visible
            and all(len(bytes.fromhex(v))==32 for v in saved['cuda']),'cuda')
    if amp:
        require(saved['scaler']==restored['scaler'] and len(bytes.fromhex(saved['scaler']))==32,'scaler')
    else:
        require(saved['scaler'] is None and restored['scaler'] is None
                and saved['precision']==restored['precision']=='32-true','inactive scaler')
    require(saved['epoch']==epoch and restored['sampler_epoch']==epoch+1,'epoch')
    require(saved['step']==restored['step'] and saved['lr_hex']==restored['lr_hex']
            and saved['lr_hex'] and saved['scheduler_last_epoch']==restored['scheduler_last_epoch'],'progress')
    require(order and restored['indices']==order,'full order')

def capture(path, before):
    with Path(path).open('rb') as f:
        raw=list(deque(f,maxlen=5) if before else islice(f,5))
    return [dict(raw=line.decode(),sha256=digest(line)) for line in raw]

def check(before, after, meta, batches=11029, accumulation=4):
    require(len(before)==len(after)==5,'incomplete window')
    epoch=meta['epoch_completed']
    step=meta['global_step']
    require(meta['at_epoch_boundary'] is True and 1<=epoch<40,'parent')
    losses=[]
    for side, rows in enumerate((before,after)):
        for i,record in enumerate(rows):
            row=json.loads(record['raw'])
            batch=i if side else batches-5+i
            expected=step+(i+1)//accumulation if side else step-math.ceil(batches/accumulation)+(batch+1)//accumulation
            if not side and batch==batches-1:
                expected=step
            require((row['epoch'],row['batch_idx'],row['global_step'])==(epoch+side,batch,expected),'step gap')
            require(row['loss_dtype']=='torch.float32','loss type')
            loss,=struct.unpack('<f',bytes.fromhex(row['loss_hex']))
            require(math.isfinite(loss),'nonfinite')
            require(row['lr_hex'] and all(math.isfinite(float.fromhex(x)) for x in row['lr_hex']),'lr')
            if side:
                require(row['lr_hex']==meta['lr_hex'],'restored learning rate')
            losses.append(loss)
    return dict(losses=losses,delta=losses[5]-losses[4],status='HOLD_OWNER_REVIEW')

def report(parent_log, child_log, meta_path, output):
    result={'status':'HOLD_INCOMPLETE'}
    try:
        result['before']=capture(parent_log,True)
        result['after']=capture(child_log,False)
        raw=Path(meta_path).read_bytes()
        result['meta_sha256']=digest(raw)
        result.update(check(result['before'],result['after'],json.loads(raw)))
    except (OSError,ValueError,KeyError,TypeError,struct.error) as exc:
        result['error']=str(exc)
    with Path(output).open('x',encoding='utf8') as f:
        json.dump(result,f,indent=2)
    return result

if __name__=='__main__':
    print(report(*sys.argv[1:])['status'])
    sys.exit(2)
