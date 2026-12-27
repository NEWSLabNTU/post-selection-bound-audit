"""CL1012 F1–F6 on the task-owned fake real branch. No real score or log paths."""
import hashlib, json, subprocess, sys
from pathlib import Path
from .stage_wrapper_r2 import sha
from .bound_launch_r4 import own_digest
from .report_r4 import L_STRATA, strata
from .l_contract import CUTS
from policy31.bindings_20261211 import make_bound_fixture_r3 as fixture
from wfledger.storage import json_new

def main():
    r=Path(sys.argv[1]).resolve()
    box=r/'runtime'; cl=box/'policy31/cl1012_r1'
    fixture.make(r,box/'policy31/bindings_20261211/FORMAL_PROFILE_CANDIDATE.json')
    profile=r/'FAKE_REAL_PROFILE.json'
    p=json.loads(profile.read_bytes())
    out=Path(p['output_root'])
    auth=r/'FABRICATED_CL1012'; auth.mkdir()
    pc=auth/'PC_FAKE_LOG.bin'
    entries={}
    with pc.open('xb') as f:
        for key in ('20261006','20261007','20261008','own','additive','loso_mean'):
            s=f'FAKE-ONLY pre-open {key}\n'.encode()
            entries[key]=dict(official_log='FABRICATED_PC_SOURCE_ONLY',byte_offset=f.tell(),
                              byte_count=len(s),record_sha256=hashlib.sha256(s).hexdigest())
            f.write(s)
    goodsha=sha(pc)
    manifest=sha(box/'RUNTIME_SHA256.txt')
    convert=dict(approved=True,stage='convert',profile_sha256=sha(profile),
                 access_snapshot_sha256=goodsha,access_reservations=entries)
    def call(stage,name,u,rc=0,needle=None,**kw):
        f=auth/f'{name}_authority.json'; json_new(f,u)
        loc=r/f'{name}_invocation'
        cmd=['bash',str(cl/f'wrap_{stage}_241_r2.sh'),'--rehearsal','--profile',str(profile),
             '--profile-sha256',sha(profile),'--authority',str(f),'--authority-sha256',sha(f),
             '--manifest-sha256',manifest,'--pc-log',str(pc),'--log-sha256',u['access_snapshot_sha256'],
             '--run-dir',str(loc)]
        for k,v in kw.items(): cmd.extend(['--'+k.replace('_','-'),str(v)])
        print('WF31_WRAPPED_TEST',name,json.dumps(cmd),flush=True)
        ran=subprocess.run(cmd)
        receipt=json.loads((loc/'EXIT.json').read_bytes())
        ts=(loc/'stdout.ts.log').read_text(encoding='utf-8')
        print('WF31_EXIT_RECORD',name,json.dumps(receipt,sort_keys=True),flush=True)
        if ran.returncode!=rc or receipt['returncode']!=rc or bool(receipt['first_error'])!=bool(rc):
            raise ValueError(f'{name}: unexpected exit {ran.returncode}; log:\n{ts}')
        if needle is not None and needle not in ts:
            raise ValueError(f'{name}: expected diagnostic missing\n{ts}')
        for line in ts.splitlines():
            if any(tag in line for tag in ('WF31_ACTUAL_','WF31_SHARED_FILES_PASS','WF31_ACCESS_SNAPSHOT_VERIFIED',
                                           'WF31_MODE_FAILED','WF31_ALL_CONVERT_PRECHECKS_PASS')):
                print(line[:200],flush=True)
        return ts
    call('convert','F5_wrong_snapshot',dict(convert,access_snapshot_sha256='0'*64),1,
         'PC access snapshot digest differs')
    assert not out.exists()
    trace=call('convert','convert_ok',convert)
    assert trace.count('WF31_ACTUAL_SCORE_OPEN')==3
    conversion=json.loads((out/'CONVERSION_RECEIPT.json').read_bytes())
    unlock=auth/'FAKE_UNLOCK.json'
    json_new(unlock,dict(format='cl162-real-label-unlock-v1',accept_real_labels=True,**conversion))
    fit=dict(convert,stage='fit',mode='all',unlock=str(unlock),unlock_sha256=sha(unlock),
             label_header_sha256=conversion['label_header_sha256'])
    # Two otherwise identical invocations on a purely fake profile whose requested
    # output root is NOT a rehearsal root. Neither command may create any outputs.
    shadow=auth/'FAKE_FORMAL_ROOT_PROFILE.json'
    target=r/'non_rehearsal_output'
    json_new(shadow,dict(p,output_root=str(target)))
    rel=auth/'FAKE_FORMAL_BRANCH_AUTH.json'
    json_new(rel,dict(fit,profile_sha256=sha(shadow)))
    invocation=r/'F7_non_rehearsal_invocation'
    base=['bash',str(cl/'wrap_fit_241_r2.sh'),'--profile',str(shadow),
          '--profile-sha256',sha(shadow),'--authority',str(rel),
          '--authority-sha256',sha(rel),'--manifest-sha256',manifest,'--pc-log',str(pc),
          '--log-sha256',goodsha,'--run-dir',str(invocation)]
    for change,why in (([],'formal profile must bind fixed 241 GPU1'),
                      (['--fake-fail-mode','additive'],'fake_fail_mode forbidden outside rehearsal output root')):
        proc=subprocess.run(base+change,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        if proc.returncode==0 or why not in proc.stdout or invocation.exists() or target.exists():
            raise RuntimeError(f'F7 wrapper was not refused before any output: {proc.stdout}')
        print('WF31_F7_REFUSED_BEFORE_OUTPUT',change,why,flush=True)
    from copy import deepcopy
    bad=deepcopy(fit); bad['access_reservations']['additive']['byte_offset']+=1
    trace=call('fit','F3_bad_additive_reservation',bad,1,'official pre-open reservation differs: additive')
    assert not (out/'fits').exists() and 'WF31_ACTUAL_FIT_TABLE_OPEN' not in trace
    trace=call('fit','fit_all_ok',fit)
    assert trace.count('WF31_ACTUAL_FIT_TABLE_OPEN')==3 and 'WF31_SHARED_FILES_PASS 12' in trace
    own=out/'fits'/'own_base'
    def keys(x):
        if isinstance(x,dict):
            return set(x)|set().union(*(keys(y) for y in x.values()))
        if isinstance(x,list): return set().union(*(keys(y) for y in x))
        return set()
    def check_report(p,expected):
        actual={k for k in keys(json.loads(p.read_bytes())) if k.startswith('L=') or k.startswith('L>=')}
        if actual!=expected: raise ValueError(f'{p.name} L bins differ: {actual} vs {expected}')
        print('WF31_REPORT_BINS',p.name,sorted(actual),flush=True)
    expectation={x[0] for x in L_STRATA}
    check_report(own/'report_P7.json',expectation)
    check_report(own/'report_P8.json',expectation-{'L=0'})
    legacy={s[0] for s in strata((26,52))}-{'L=0'}
    try:
        check_report(own/'report_P8.json',legacy)
    except ValueError as exc:
        if 'L bins differ' not in str(exc): raise
        print('WF31_F1_STALE_P8_REFUSED',flush=True)
    else: raise RuntimeError('stale P8 unexpectedly passed')
    orig=own_digest(own)
    print('WF31_ORIGINAL_OWN',orig,flush=True)
    def retry(name,rc=0,needle=None,own_sha=orig,inject=False):
        dst=out/f'fits_resume_{name}'
        release=dict(fit,mode='additive',prior_own=str(own),prior_own_sha256=own_sha,resume_dir=str(dst))
        opts=dict(mode='additive',resume_dir=dst,prior_own=own)
        if inject: opts['fake_fail_mode']='additive'
        ts=call('fit',name,release,rc,needle,**opts)
        assert own_digest(own)==orig and 'WF31_MODE_START own' not in ts
        return dst,ts
    badroot,_=retry('F4_wrong_own',1,'prior own_base digest differs',own_sha='0'*64)
    assert not badroot.exists()
    failroot,_=retry('F6_additive_fault',17,'WF31_TEST_ADDITIVE_ERROR',inject=True)
    assert failroot.is_dir()
    dst,ts=retry('F6_additive_retry')
    assert 'WF31_SHARED_FILES_PASS 6' in ts and (dst/'FIT_COMPARISON_RECEIPT.json').is_file()
    print('WF31_CL1012_REHEARSAL_COMPLETE',orig,flush=True)

if __name__=='__main__': main()
