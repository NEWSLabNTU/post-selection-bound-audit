"""Dormant 241 MTR administrative adapter for the authenticated original parent.
No loop, CLI, issuer or acceptance logic. Call only on actual terminal delivery.
Parent supplies independently authenticated decision bytes and their binding
to the returned evidence. It keeps exclusive custody through actual scheduling.
"""
import hashlib, os, re, socket, stat, subprocess
from pathlib import Path
from datetime import datetime

HOME=Path('/home/thsxw')
F=HOME/'cl1284_mtr06_gpu0'
C=HOME/'cl1286_mtr06_gpu0'
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
FILES=('RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json')

def need(x):
    if not x:
        raise ValueError('HOLD MTR06 administrative evidence')

def sha(b):
    return hashlib.sha256(b).hexdigest()

def admin(p):
    a=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(a.st_mode) and a.st_uid==os.getuid())
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        before=os.fstat(f.fileno())
        need((a.st_dev,a.st_ino)==(before.st_dev,before.st_ino))
        b=f.read()
        after=os.fstat(f.fileno())
    need(before.st_ctime_ns==after.st_ctime_ns and len(b)==before.st_size)
    return b

def terminal():
    need(socket.gethostname()=='newslab-server-241' and os.geteuid()==os.getuid()==1000090)
    out={}
    for tag,root,arm in [('F',F,'formal'),('C',C,'certificate')]:
        raw=admin(root/'EXIT.txt')
        need(re.fullmatch(rb'EXIT 0 [^\s]+\n',raw))
        end=datetime.fromisoformat(raw.decode().split()[2])
        need(end.tzinfo is not None)
        out[tag+'_exit']=raw
        # Only the two administrative logs. Never open a ledger, shard,
        # private readback, comparison or diagnostic. Retain receipt lines only.
        lines=admin(root/'run.log').splitlines(keepends=True)
        if tag=='C':
            start=[i for i,x in enumerate(lines) if x.startswith(b'RESUME_CL1310_SHARED ')]
            need(len(start)==1)
            lines=lines[start[0]:]
        marker=('READBACK_PASS '+arm+' 5858 3150786\n').encode()
        need(lines.count(marker)==1)
        at=lines.index(marker)
        need(any(x.startswith((tag+'_END ').encode()) for x in lines[:at]))
        paths=[root/arm/n for n in FILES]
        if tag=='C':
            paths.extend([C/'comparison.json',C/'formal_pins.json'])
        tail=lines[at+1:]
        need(len(tail)==len(paths)+1)
        for line,p in zip(tail,paths):
            need(re.fullmatch(rb'[0-9a-f]{64}  '+re.escape(os.fsencode(p))+rb'\n',line))
        need(re.fullmatch((tag+'_VERIFIED ').encode()+rb'[^\s]+\n',tail[-1]))
        stamp=datetime.fromisoformat(tail[-1].decode().split()[1])
        need(stamp.tzinfo is not None and stamp<=end)
        out[tag+'_readback']=b''.join(lines[at:])
    return out

# #9830 verified these four administrative originals using terminal().
TERMINAL29 = {'C_exit': '3fd10a2726a2214d04a66b22b9f53b950f306ca6a967cba73bfe3cb4261b22af', 'C_readback': '9bb1e649223a400e635800bc02995001c9ef3877cdbf5b871e174c19f0bee437', 'F_exit': '0e916b6be685ef2753d3de280a8629c3f1d5a42f22e52c807fb8fe20ea3a5f8d', 'F_readback': 'e7539ef7cc1ba4578303afd352495419845ef4db5758b7350fb25a017b753c43'}
RULING29 = 'a37a19c0a767d20ebefab6e5ebf34862bab4ac6448df31c419393342886562ea'

def release_bytes(originals, common, site, schedule):
    import json
    need(set(originals)==set(TERMINAL29))
    need(all(type(b) is bytes and sha(b)==TERMINAL29[k] for k,b in originals.items()))
    need(set(common)=={'device','inputs','environment'})
    need(all(type(v) is bytes and v for v in common.values()))
    need(site['run']==schedule['run']==schedule['assigned']=='HP07-a01')
    need(site['gpu_uuid']==GPU and site['gpu_index']==0 and site['boot']==schedule['boot'])
    need(site['compute_pids'] in ([],()))
    flags=site['controls']
    need('mtr06_accepted' not in flags and flags['mtr06_resource_clear'] is True)
    need(flags['gpu0_released'] is True)
    # The legacy digest slot binds resource handback with science pending.
    return json.dumps(dict(scope='HP07-a01/resources-only',ruling=RULING29,
        mtr06_science='pending',terminal=TERMINAL29,gpu=GPU,boot=site['boot'],
        begin=schedule['start_ns'],end=schedule['end_ns'],
        common_clear={k:sha(v) for k,v in common.items()}),
        sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')

def bind(originals,decisions,authenticate,site,schedule):
    need(set(decisions)=={'device','inputs','environment','release'})
    common={k:v for k,v in decisions.items() if k!='release'}
    raw=release_bytes(originals,common,site,schedule)
    need(type(decisions['release']) is bytes and decisions['release']==raw)
    out={**originals,**decisions}
    pins={k:sha(v) for k,v in out.items()}
    need(site['evidence']['mtr_accept_release']==schedule['release_basis']==pins['release'])
    # Independent authority verifies all three common-fault exclusions.
    need(authenticate('HP07-a01/MTR06-resource-clear',GPU,dict(out),dict(pins)) is True)
    def gpu(query):
        return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0',query,
            '--format=csv,noheader,nounits'],timeout=6).strip()
    need(gpu('--query-gpu=uuid')==GPU.encode() and gpu('--query-compute-apps=pid')==b'')
    need(int(gpu('--query-gpu=memory.free'))*1048576>=19327352833)
    return out,pins['release']

def wf_inputs(other,bound):
    proofs,basis=bound
    need(not set(other).intersection(proofs) and sha(proofs['release'])==basis)
    return {**other,**proofs}

def hp_check(site,schedule,bound):
    proofs,basis=bound
    need(sha(proofs['release'])==basis==site['evidence']['mtr_accept_release']==schedule['release_basis'])
    need(site['controls']['mtr06_resource_clear'] is True and site['controls']['gpu0_released'] is True)
    need(site['compute_pids'] in ([],()))
    return basis
