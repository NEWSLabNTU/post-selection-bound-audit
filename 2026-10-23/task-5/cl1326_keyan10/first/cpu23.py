"""PC draft for the trusted original 241 operator. No CLI, authority creation or output release."""
import json, math, os, time
from pathlib import Path
from .server23 import HOME,BOX,OP,need,ready,sync,held,exact,sha,digest,put,wire,wait_shell

CODE='819c094e3e76bbf8d1d200c9588be980e5d00cab73f6900efd02965f433c47ad'
BOOT='f4d7bd1827cc2abd29dbfa29a02feb608ca85cd00a0da999b54572ef14aa353c'
MAP='cc5bfb4300728588b9c7584364465474b33cab2049e87e798be3df29f5da6073'
METHOD='9787b49800905fb8175a39717609744f3d5a73c9c359151371d6a8a9d9ef7712'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
EXE='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
MAIN='WF-MAIN-CL1313-a01'
ROOT=HOME/MAIN
TREE=HOME/(MAIN+'.entry26')
RECORD=HOME/(MAIN+'.server23')
GRANT=HOME/(MAIN+'.grant.json')
EVIDENCE=set('owner_transfer review deployment isolation parent transport owner_use reader_review final_freeze owner_main walk evidence root39 O_readback positive transfer_exit reader private_sink'.split())

def eligible_numbers(x):
    return type(x) in (float,int) and math.isfinite(x) and x>=0

def check_packet(auth,packet,received,numbers):
    # The actual grant hash, authenticated signed tolerance tuple and evidence
    # come from the original issuer, never from the candidate or synthetic pair.
    g=json.loads(packet)
    p=g['plan']
    e=p['evidence']
    need(g['operator']==OP and g['run']==MAIN and g['package']=='wf16')
    need(g['attempt']==1 and g['status']=='ACTIVE_ONCE' and g['role']=='first_read_W3_12b')
    need(g['additional_purposes']==[] and g['downstream_release'] is False)
    need(g['valid_from_ns']<=time.time_ns()<g['expires_ns'])
    need(p['reads']==METHOD and p['code_root']==str(TREE) and p['positive_pass'] is True)
    need(len(p['code'])==81 and sha(wire(p['code']))==CODE and sha(wire(p))==g['plan_sha'])
    need(set(e)==EVIDENCE and all(digest(v) for v in e.values()))
    need(len(p['p7'])==len(set(p['p7']))==39 and all(digest(v) for v in p['p7']))
    need(g['A']==dict(decision='APPROVED',scope='freeze_three',record=e['final_freeze'],reads=METHOD))
    need(g['B']==dict(decision='APPROVED',scope='first_read_W3_12b',record=e['owner_main'],
                       table_use=e['owner_use'],seeds=[20261006,20261007,20261008],attempt=1))
    need(set(numbers)=={'tol_mm','tol_feature','eps'} and all(eligible_numbers(v) for v in numbers.values()))
    need(p['tolerance']==[numbers['tol_mm'],numbers['tol_feature']] and p['eps']==numbers['eps'])
    need(all(eligible_numbers(v) for v in p['tolerance']+[p['eps']]))
    r=json.loads(received)
    need(r['downstream_release'] is False and len(r['o_pins'])==39)
    need(all(p[k]==r[k] for k in ('o_pins','o_wait','o_priority')))
    need(auth.check_evidence_and_site(packet,received,numbers,MAP,BOOT) is True)
    return g

# Enter only after the original issuer authenticates the grant. Integrity is
# rechecked inside the received bootstrap and by every original child.
CALL="""import hashlib,sys
try:
 data=open(sys.argv[1],'rb').read()
 if hashlib.sha256(data).hexdigest()!=sys.argv[2]:raise ValueError()
 ns={'__name__':'_checked_bootstrap'}
 exec(compile(data,sys.argv[1],'exec'),ns)
 result=ns['enter'](sys.argv[3])
 if not isinstance(result,str) or len(result)!=64:raise ValueError()
except BaseException:sys.exit(41)
"""
SHELL="""set -eu
umask 077
ulimit -c 0
rc=0
/usr/bin/nice -n 19 "$1" -I -B -c "$2" "$3" "$4" "$5" </dev/null >/dev/null 2>/dev/null || rc=$?
printf 'RAW_OUTER_EXIT %s %s\\n' "$rc" "$(date -Is)"
exit "$rc"
"""
def first_once(auth,bootstrap):
    ready()
    held(BOX)
    held(TREE)
    need(not os.path.lexists(ROOT) and not os.path.lexists(RECORD))
    approval,receipt,numbers=auth.authenticate_original_decisions(OP,MAIN,MAP,BOOT)
    need(digest(approval) and digest(receipt))
    packet=exact(GRANT)
    accepted=exact(BOX/'received.json')
    need(sha(packet)==approval and sha(accepted)==receipt)
    g=check_packet(auth,packet,accepted,numbers)
    need(sha(exact(bootstrap))==BOOT and sha(Path(PY).read_bytes())==EXE)
    need(auth.exclusive_main_slot(OP,MAIN,approval) is True)
    RECORD.mkdir(mode=0o700)
    sync(HOME)
    try:
        cmd=['/bin/bash','--noprofile','--norc','-c',SHELL,'wf',PY,CALL,str(bootstrap),BOOT,approval]
        env=dict(HOME=str(HOME),PATH='/usr/bin:/bin',LC_ALL='C.UTF-8',CUDA_VISIBLE_DEVICES='',
                 OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1')
        put(RECORD/'start.json',dict(authority=approval,at=time.time_ns(),plan=g['plan_sha'],argv=sha(wire(cmd)),pid=os.getpid()))
        waits=wait_shell(RECORD,cmd,env,TREE,approval)
        internal=exact(ROOT/'internal.json')
        record=json.loads(internal)
        need(record['plan']==g['plan_sha'] and record['downstream_release'] is False)
        need(len(record['exits'])==len(set(record['exits']))==5 and all(digest(v) for v in record['exits']))
        need(not os.path.lexists(ROOT/'HOLD.json'))
        return put(RECORD/'internal_wait.json',dict(waits=waits,internal=sha(internal),at=time.time_ns(),downstream_release=False))
    except BaseException:
        put(RECORD/'HOLD.json',dict(at=time.time_ns(),authority=approval))
        raise
