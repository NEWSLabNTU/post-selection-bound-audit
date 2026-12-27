"""Single tmux worker for offline replay. Only journaled intents are emitted."""
from contextlib import nullcontext
from hashlib import sha256
from pathlib import Path
import json
import os
import time
from handoff import (APPROVALS, EXCEPTION, BASIS, CARD, CHILD, CONFIG, PARENT,
                     exclusive_server_locks, require, digest, verified)

def read(path):
    return json.loads(path.read_bytes())

def sha(path):
    h=sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1048576),b''):
            h.update(chunk)
    return h.hexdigest()

def claim(path, payload):
    with path.open('x',encoding='utf8') as f:
        json.dump(payload,f,sort_keys=True)
        f.flush()
        os.fsync(f.fileno())

def records(path):
    return [json.loads(line) for line in path.read_bytes().splitlines()]

def audit(root, intent):
    # Paths mirror the original runner and the unmodified lab drive receipt.
    run=root/'runs'/PARENT
    job=root/'control'/PARENT[:-6]/('runner-'+PARENT)
    folder=run/'runs'/intent['run_id']
    terminal=read(job/'terminal.json')
    end=read(folder/'run_end_record.json')
    stop=end['controlled_stop']
    require(terminal['rc']==12 and terminal['time'] and end['terminal_state']=='controlled_stopped'
            and end['run_identity']==PARENT and end['run_id']==intent['run_id']
            and end['branch_id']==intent['branch_id'],'terminal')
    request=job.parent/'controlled_stop.json'
    require(not request.is_symlink() and request.stat().st_nlink==1 and sha(request)==intent['request_sha']
            and stop['content_sha256']==intent['request_sha'] and stop['effective'] is True
            and stop['request_id']==intent['token'],'request ack')
    doc=read(request)
    require(doc['run_identity']==PARENT and doc['run_id']==end['run_id']
            and doc['branch_id']==end['branch_id'] and doc['request_id']==stop['request_id'],'request identity')
    lineage=run/'RUN_LINEAGE.jsonl'
    rows=[x for x in records(lineage) if x['kind']=='checkpoint_complete']
    epoch=intent['next_epoch']
    require(1<=epoch<40 and epoch==stop['epoch']==end['completed_epochs'] and
            [r['epoch'] for r in rows]==list(range(1,epoch+1)),'late or duplicate boundary')
    previous=None
    for row in rows:
        require(row['root_id']==PARENT and row['run_id']==end['run_id'] and
                row['branch_id']==end['branch_id'] and row['prev_same_branch']==previous and
                row['resume_origin'] is None and row['global_step']==2758*row['epoch']
                and row['publication']['sha_readback'] is True,'lineage')
        previous={k:row[k] for k in ('branch_id','epoch','checkpoint_sha256')}
    tip=rows[-1]
    for key in ('epoch','global_step','checkpoint_path','checkpoint_sha256'):
        require(end['last_complete_checkpoint'][key]==tip[key],'end disagrees')
    src=Path(tip['checkpoint_path'])
    require(src.parent==run/'checkpoints' and not src.is_symlink(),'source')
    allowed={Path(r['checkpoint_path']).name for r in rows}
    require({p.name for p in src.parent.iterdir()}==allowed|{n+'.tensor_digests.json' for n in allowed},'partial files')
    local=Path(str(src)+'.tensor_digests.json')
    proof=read(local)
    dst=Path(proof['replica'])
    nas=root/'nas'/'20261007'
    require(proof['checkpoint']==str(src) and dst.parent==nas and dst.name==src.name+'.replica'
            and not dst.is_symlink(),'replica path')
    events=[e for e in records(folder/'run_events.jsonl') if e['kind']=='checkpoint_replica' and e['epoch']==epoch]
    remote=Path(str(dst)+'.tensor_digests.json')
    require(len(events)==1 and events[0]['checkpoint_replica']==str(dst) and
            remote.read_bytes()==local.read_bytes() and sha(src)==sha(dst)==tip['checkpoint_sha256'],'archive')
    return dict(tip=tip,terminal=terminal,lineage=sha(lineage),end=sha(folder/'run_end_record.json'),
                request=sha(request),receipt=sha(local),replica=str(dst))

def worker(root,pins,frames,locks=True):
    root=Path(root).resolve()
    require(root.name.startswith('fixture_') and read(root/'offline.json')=={'synthetic':True},'offline only')
    chain=root/'mtr0708_chain/state_07'
    watch=root/'mtr0708_resume/state_07'
    log=root/'arbitration'
    held=exclusive_server_locks([chain/'lock',watch/'lock']) if locks else nullcontext()
    with held:
        log.mkdir()
        prior=0
        phase='waiting'
        intent=None
        forward_id=None
        def emit(name,**kw):
            claim(log/(name+'.json'),dict(sequence=seq,observed=stamp,recorded_ns=time.time_ns(),
                                            phase=phase,frame_sha=sha(frame),**kw))
        for frame in frames:
            data=read(frame)
            seq,stamp=data['seq'],data['observed']
            require(seq==prior+1 and data['previous']==prior and stamp>0 and
                    (not prior or stamp>last) and data['fresh_until']>=time.time(),'stale snapshot')
            prior,last=seq,stamp
            require(data['card']==CARD and data['config']==CONFIG and data['wf08_success']
                    and data['owners_quiescent'] and data['nas_ok'] and data['release07_ok']
                    and not list(watch.glob('claim_a*.json')) and not (watch/'WATCH_DONE.json').exists(),'ownership')
            control=root/'control'/PARENT[:-6]
            for p in (root/'runs'/CHILD,control/('runner-'+CHILD),control/'resume_a0002'):
                require(not os.path.lexists(p),'existing child')
            receipts={name:(root/name).read_bytes() for name in APPROVALS+EXCEPTION if (root/name).is_file()}
            verified(receipts,pins,receipts.keys())
            ready=all(k in receipts for k in APPROVALS)
            started=(chain/'launch_called').is_file()
            running=data['owner']=='07'
            idle=data['owner']=='idle' and data['empty_twice']
            if phase=='waiting':
                if started:
                    require(running and data['attempt']==PARENT,'starter race')
                    phase='training'
                else:
                    require(idle and not (root/'runs'/PARENT).exists() and
                            not (control/('runner-'+PARENT)).exists(),'occupied or duplicate')
                    if ready:
                        forward_id=data['forward_id']
                        require(forward_id,'forward ID')
                        emit('forward',attempt=forward_id,exception='void',approval=pins)
                        phase='early'
                    else:
                        emit('retain_single_starter')
                        phase='training'
                    continue
            if phase=='training':
                require(started and running and data['attempt']==PARENT and data['trainer_identity_ok']
                        and not os.path.lexists(control/'controlled_stop.json'),'stale trainer')
                if not ready:
                    continue
                verified(receipts,pins,EXCEPTION)
                require(data['decision_time']<stamp and data['no_results'] and
                        0<=data['completed']<39,'decision timing')
                intent=dict(run_id=data['run_id'],branch_id=data['branch_id'],next_epoch=data['completed']+1,
                            token=digest(frame.read_bytes()),request_sha=data['synthetic_request_sha'])
                require(intent['run_id'] and intent['branch_id'],'run identity')
                emit('offline_intent',identity=intent,approval=pins,reason=BASIS)
                phase='boundary'
                continue
            require(ready and started==(phase!='early'),'changed release or concurrent starter')
            if phase=='boundary':
                verified(receipts,pins,EXCEPTION)
                if running:
                    require(data['trainer_identity_ok'] and data['run_id']==intent['run_id'] and
                            data['branch_id']==intent['branch_id'] and data['completed']<=intent['next_epoch'],'changed trainer')
                    continue
                require(idle and data['trainer_dead'],'trainer exit')
                parent=audit(root,intent)
                forward_id=data['forward_id']
                require(forward_id,'forward ID')
                emit('forward',attempt=forward_id,parent=parent,approval=pins)
                phase='late'
                continue
            require(data['forward_id']==forward_id,'forward attempt')
            if data['owner']=='forward':
                continue
            require(idle and data['forward_dead'] and data['forward_rc']==0 and
                    data['forward_verified'] and data['forward_started']<data['forward_ended']<=stamp,'forward terminal')
            if phase=='early':
                require(not (root/'runs'/PARENT).exists() and not (control/('runner-'+PARENT)).exists(),'starter race')
                emit('initial_once',attempt=PARENT,exception='void')
            else:
                verified(receipts,pins,EXCEPTION)
                require(data['trainer_dead'] and audit(root,intent)==parent,'parent changed')
                emit('resume_once',attempt=CHILD,origin=parent,reason=BASIS,
                     next_epoch=intent['next_epoch']+1,request=intent)
            return
        raise ValueError('incomplete sequence')

if __name__=='__main__':
    import sys
    directory=Path(sys.argv[1]).resolve()
    require(directory.name.startswith('fixture_'),'offline only')
    worker(directory,read(directory/'pins.json'),sorted(directory.glob('frame_*.json')))
