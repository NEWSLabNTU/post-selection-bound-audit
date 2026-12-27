"""Verify only the original local administrative receipts for the S5 P0 timing."""
import ast, hashlib, json, math, re, sys
from pathlib import Path

HOME=Path(__file__).resolve().parent
ROOT=HOME.parents[1]
CODE=ROOT/'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5/conditional_a02'
LOG=ROOT/'cl131_post_seed2_tools/phase_b/ssh_log'
A01='986250bbac807b08f51da9a73b06b5f8a1f52e0089d44db001ca9668e7c69d49'
A02='7615987716052a948da8d9c4d32acbd4ed682ad1d5de15810a9bdf21c05d869e'
COLLECT='ed298b18c454fd8371b69f99e1bdc237a2f5c11c8e47579dd9f04541941cfaf9'
GRANT='6be9c75ba6d106844fc32fe442f080c70c1236b73587219e97b9bfcf937d8175'
SEEDS=(20261006,20261007,20261008)
VIEWS=('fit_F0-29','fit_F0-36-weight6')
RUN=[(k,None) for k in ('dependencies','preflight','prior_rss_exit_verified','reserved','binding','bound')]
RUN.extend(('reference',s) for s in SEEDS)
RUN.extend((k,s) for s in SEEDS for k in ('seed',*VIEWS,'policies','seed_checked'))
RUN.extend([('joint',None),('timing_complete',None)])

def need(ok,label):
    if not ok:raise ValueError(label)

def digest(b):return hashlib.sha256(b).hexdigest()
def checked(p,pin):
    b=p.read_bytes()
    need(digest(b)==pin,p.name)
    return b

def read(n,cmd,pin=None):
    folder=LOG/(str(n)+'_10.4.42.241')
    m=json.loads((folder/'meta.json').read_bytes())
    need(m['n']==n and m['host']=='10.4.42.241' and m['rc']==0 and m['request_sha256']==cmd,'site request')
    need(not checked(folder/'stderr.txt',m['stderr_sha256']),'site stderr')
    need(pin is None or pin==m['stdout_sha256'],'output')
    return checked(folder/'stdout.txt',m['stdout_sha256']).splitlines(keepends=True)

def check_exit(lines):
    pos=lines.index(b'EXIT\n')
    need(lines.count(b'EXIT\n')==1 and pos+5==len(lines),'terminal length')
    files={b'timing.jsonl':b''.join(lines[2:pos]),b'exit.rc':lines[pos+1],b'cal.1.P0.0.0.used':lines[1]}
    need({name:h.decode() for h,name in (x.split() for x in lines[pos+2:])}==
         {name:digest(b) for name,b in files.items()},'terminal checksums')
    return pos,int(lines[pos+1])

def origin():
    ticket=json.loads(checked(HOME/'grant_s5_a02.json',GRANT))
    checked(HOME/'OWNER_S5_A02.txt',ticket['owner_sha256'])
    checked(CODE/'code/FILES.json',ticket['manifest_sha256'])
    checked(CODE/'once.sh',A02)
    checked(CODE/'observe5.sh',COLLECT)
    first=read(10316,A01)
    pos,rc=check_exit(first)
    stop=json.loads(first[pos-1])
    need(rc==1 and stop['stage']=='stopped' and stop['error']=='ResourceStop' and
         stop['where']=='fit_F0-29' and stop['frames']==[['source5.py',106],['s5_timing.py',93],
         ['s5_timing.py',216],['reader_r2.py',209],['cl298_core.py',177],['cl298_core.py',65]],'a01 cause')
    need(all(json.loads(x)['stage']!='timing_complete' for x in first[2:pos]),'a01 not complete')
    issued=read(10317,A02)
    prior=ast.literal_eval(issued[0].decode())
    need(prior['old_sha256']['timing.jsonl']==digest(b''.join(first[2:pos])) and
         prior['old_sha256']['cal.1.P0.0.0.used']==digest(first[1]),'a01 linkage')
    new=json.loads(issued[3])
    events=list(map(json.loads,issued[4:]))
    need(events[2]['previous']==prior and stop['unix_ns']<events[2]['unix_ns']<new['at_ns']<
         events[3]['unix_ns']<ticket['expires_ns'],'continuation')
    need(new['pid']==457032 and new['attempt']==ticket['attempt'] and new['grant']==events[3]['grant']==GRANT
         and events[3]['rss_limit_gib']==ticket['ram_gib']==20 and ticket['cpu']==23,'actual process limit')
    need(events[1]['manifest']==events[3]['manifest']==ticket['manifest_sha256'],'fixed manifest')
    return issued[3:]

def assess(events,rc):
    need(len(events)>=5,'no admission')
    z=events[-1]
    stopped=z['stage']=='stopped'
    prefix=events[:-1] if stopped else events
    need([(r['stage'],r['seed']) for r in prefix]==RUN[:len(prefix)],'stage order')
    for key in ('elapsed_s','cpu_s','peak_kib'):
        vals=[r[key] for r in events]
        need(all(math.isfinite(a) and a>=0 for a in vals) and vals==sorted(vals),key)
    result=dict(state='in_progress',stage=z['stage'],seed=z['seed'],seconds=z['elapsed_s'],
                cpu_s=z['cpu_s'],peak_kib=z['peak_kib'],groups_credited=0)
    if stopped:
        need(z['exit']==1 and z['where']==prefix[-1]['stage'] and rc in (None,1),'stop evidence')
        result.update(state='stopped',where=z['where'],error=z['error'])
    elif len(prefix)==len(RUN):
        need(z['exit']==0 and z['windows']==5858 and z['seeds']==3 and z['joint_checked'] is True and
             z['checked_views']==6 and z['outer_pairs']==30 and type(z['pooled_branch_checked']) is bool,'coverage')
        need(rc in (None,0),'exit conflict')
        result.update(state='timing_only' if rc==0 else 'awaiting_exit',pooled=z['pooled_branch_checked'])
    else:
        need(rc is None,'incomplete exit')
    return result

def verify(n,pin):
    need(n>10317 and re.fullmatch('[0-9a-f]{64}',pin),'receipt')
    prefix=origin()
    lines=read(n,COLLECT,pin)
    need(lines[1:1+len(prefix)]==prefix,'a02 identity')
    if b'EXIT\n' in lines:
        end,rc=check_exit(lines)
    else:
        end,rc=len(lines)-2,None
        need(lines[end].split()[:2]==[b'PID',b'PPID'] and lines[-1].split()[:2]==[b'457032',b'457030'],'live process')
    return assess([json.loads(x) for x in lines[2:end]],rc)

if __name__=='__main__':
    print(json.dumps(verify(int(sys.argv[1]),sys.argv[2]),sort_keys=True))
