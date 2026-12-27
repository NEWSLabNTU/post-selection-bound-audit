"""CL1321 distinct PC-only disposition. In-memory administrative projections only.
No CLI, data, access, signature, registration, ticket, issue, scheduler or retry.
This cannot call linked08.boundary or return an eligible pre-spawn state.
Original authenticated custody must independently verify the raw evidence. Do
not open private logs for this draft. Unavailable proof leaves the case unknown.
"""
from hashlib import sha256
import json,re

R2='0ff830ded961471952a148495457f842ded9479114652290241253afd2f2df03'
START='be8b3c41f5d3afe5e15c58459fd44eb870af7d93223271688ab766a8439f6c40'
INDEX='7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
DEVICES=('GPU-24d17003-cd42-7adc-fa80-2da689e6f151','GPU-911e7491-9515-5b40-860a-2a3e24c60be8')
# Original R2 frames, normalized to basename and line in order. Last frame is b12.ok.
CHILD=[['boot.py',161],['boot.py',160]]
ASSIGN=CHILD+[['control.py',184],['site118.py',112],['b12.py',78],['control.py',126]]
ROOM=ASSIGN+[['control.py',39],['b12.py',19]]
PEER=ASSIGN+[['control.py',37],['b12.py',19]]
EARLY=CHILD+[['control.py',182],['control.py',25],['b12.py',19]]
PAIR={f'{s}.{i}' for s in (20261006,20261007) for i in range(3)}
WORK=('20261008.0','20261008.1')
MISSING={'before_load','after_load','actual','end','model','windows','result'}

def require(ok):
    if not ok:raise ValueError('HOLD unknown or outside post-spawn disposition')
def pin(x):
    require(type(x) is str and re.fullmatch('[0-9a-f]{64}',x) and len(set(x))>1)
def digest(obj):
    return sha256(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def disposition(proof,independent_digest):
    """Inputs from a separately permitted, authenticated administrative determination.
    Frame projections require original file paths and hashes matched in custody.
    A prior snapshot, blank window count or missing result is not a trace.
    This intentionally handles only both entered workers, no close worker.
    """
    pin(independent_digest)
    require(digest(proof)==independent_digest)
    require(proof['attempt']=='DT-B1-CL1307-a01' and proof['folder']=='all')
    require(proof['manifest']==R2 and proof['start']==START and proof['index']==INDEX)
    require(proof['wave']==[20261006,20261007,20261008])
    for k in ('ticket','root_identity','assignment','outer_exit','outer_failure','stop',
              'failed_attempt_register','pair_acceptance','process_close','absence_evidence','runtime_review'):
        pin(proof[k])
    for k in ('originals_retained','parent_and_children_exited','no_other_writer','pair_accepted',
              'all_complete_absent','yield_absent','close08_never_spawned','no_08_files_either_root',
              'original_sources_and_entry_verified','stop_matches_first_failed_exit','only_two_08_workers',
              'no_unaccounted_access','no_conflicting_evidence'):
        require(proof[k] is True)
    require(type(proof['outer_rc']) is int and proof['outer_rc']==1)
    require(set(proof['pair'])==PAIR and set(proof['workers'])==set(WORK))
    exits=set()
    for name,x in proof['pair'].items():
        require(x['lane']==name and x['ticket']==proof['ticket'] and x['verified'] is True)
        require(type(x['rc']) is int and x['rc']==0)
        for h in ('exit','result','identity'):pin(x[h])
        exits.add(x['exit'])
    require(len(exits)==6)
    pids=set()
    causes={}
    reads={}
    for j,name in enumerate(WORK):
        x=proof['workers'][name]
        require(x['lane']==name and x['ticket']==proof['ticket'] and x['uuid']==DEVICES[j])
        require(type(x['pid']) is int and x['pid']>0)
        pids.add(x['pid'])
        for k in ('spawn','entered','exit','command','trace_digest','trace_review','phase_inventory'):
            pin(x[k])
        exits.add(x['exit'])
        require(type(x['rc']) is int and x['rc']==1 and x['result'] is None)
        require(x['exit_pid']==x['pid']==x['spawn_pid']==x['entered_pid'])
        require(x['parent']==proof['start_pid'] and x['attested_command_and_env'] is True)
        require(x['exact_trace'] is True and x['exception']=='ValueError: unaccepted source')
        require(set(x['absent'])==MISSING)
        trace=x['frames']
        if trace==ROOM:
            causes[name]='available bytes OR inode predicate'
        else:
            require(trace in (PEER,EARLY) and x['after_peer_stop_proven'] is True)
            # At L25 the parent-PID predicate must independently be accounted for.
            if trace==EARLY:require(x['original_parent_still_live_at_check'] is True)
            causes[name]='peer STOP'
        reads[name]=0 if trace==EARLY else 1
    require(len(pids)==2 and len(exits)==8)
    primary=proof['stop_lane']
    require(primary in WORK and proof['workers'][primary]['frames']==ROOM)
    require(proof['workers'][primary]['exit']==proof['stop'])
    return dict(status='HOLD-SEPARATE-OWNER-DECISION',evidence=independent_digest,
                attempts_consumed=[proof['attempt']],causes=causes,index_reads=reads,
                volume_and_shortage='not recorded by room L39',checkpoint_reads=0,
                history_payload_reads=0,forwards=0,new_products=0,
                proposed_same_index_reads={'parameter_derivation':1,'workers':2,'independent_close':1},
                eligible_for_prespawn=False,authorized=False)
