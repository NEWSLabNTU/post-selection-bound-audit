"""Once-only local recorder; future real execution needs separate approval."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parent
OUTPUT=ROOT/'execution_v0_3_attempt1'
APPROVAL=ROOT/'USER_EXECUTION_APPROVAL.json'
TRANSPORT=ROOT/'TRANSPORT_ASCII.json'

def sha(raw):return hashlib.sha256(raw).hexdigest()

def case_summary(path):
    path=Path(path)
    if not path.exists():return {'state':'NOT_REACHED','case_directories':[]}
    return {'state':'PRESENT','case_directories':[p.name for p in sorted(path.iterdir()) if p.is_dir()]}

def entry_argv(python,root,approval,transport,output):
    return [str(python),'-B','-S',str(Path(root)/'validation_entry.py'),
            '--approval',str(approval),'--transport',str(transport),
            '--output',str(Path(output)/'cases')]

def record_entry(argv,output,cwd,timeout=615):
    output=Path(output)
    if output.exists():raise FileExistsError('new output required; no resume/overwrite')
    output.mkdir(parents=False)
    record={'argv':argv,'cwd':str(cwd),'started_ns':time.time_ns(),
        'status':'STARTING','entry_exit':None,'exit_code_unknown':True,
        'output_complete':False,'signals_sent':[],'retry':False}
    (output/'START.json').write_text(json.dumps(record,ensure_ascii=True,indent=2),encoding='ascii')
    child=None;out=b'';err=b''
    try:
        child=subprocess.Popen(argv,cwd=str(cwd),stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,stderr=subprocess.PIPE,close_fds=True,
            creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        record['local_entry_pid']=child.pid
        out,err=child.communicate(timeout=timeout)
        record.update(entry_exit=child.returncode,exit_code_unknown=False,output_complete=True,
                      status='ENTRY_EXIT_ZERO' if child.returncode==0 else 'ENTRY_EXIT_NONZERO')
    except subprocess.TimeoutExpired as exc:
        out=exc.output if isinstance(exc.output,bytes) else b''
        err=exc.stderr if isinstance(exc.stderr,bytes) else b''
        observed=child.poll() if child is not None else None
        record.update(status='TIMEOUT_INCOMPLETE',entry_exit=observed,
            exit_code_unknown=observed is None,error=repr(exc),
            stdout_partial_available=isinstance(exc.output,bytes),stderr_partial_available=isinstance(exc.stderr,bytes))
    except BaseException as exc:
        observed=child.poll() if child is not None else None
        record.update(status='LOCAL_EXCEPTION_INCOMPLETE',entry_exit=observed,
            exit_code_unknown=observed is None,error=repr(exc))
    (output/'entry.stdout').write_bytes(out)
    (output/'entry.stderr').write_bytes(err)
    record.update(finished_ns=time.time_ns(),stdout_bytes=len(out),stderr_bytes=len(err),
                  stdout_sha256=sha(out),stderr_sha256=sha(err))
    record.update(case_summary(output/'cases'))
    (output/'SUMMARY.json').write_text(json.dumps(record,ensure_ascii=True,indent=2),encoding='ascii')
    return record

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--execute',action='store_true');args=parser.parse_args()
    if not args.execute:parser.error('--execute requires a separate new approval')
    # Read the externally supplied approval before starting or creating output.
    # The ordinary candidate contains only APPROVAL_PENDING.json with false flags.
    from contract import approval
    from validation_entry import verify_files
    manifest=(ROOT/'FILES.json').read_bytes()
    record=json.loads(APPROVAL.read_text(encoding='utf-8'))
    if record.get('fixture_scope') or record.get('test_only'):
        raise PermissionError('LOCAL_TEST_FIXTURE is not executable authorization')
    approval(record,sha(manifest),'validation_v1_v8')
    verify_files(ROOT,json.loads(manifest))
    json.loads(TRANSPORT.read_text(encoding='utf-8'))
    argv=entry_argv(sys.executable,ROOT,APPROVAL,TRANSPORT,OUTPUT)
    result=record_entry(argv,OUTPUT,ROOT)
    print(json.dumps(result,ensure_ascii=True))
    return result['entry_exit'] if result['output_complete'] else 1

if __name__=='__main__':raise SystemExit(main())
