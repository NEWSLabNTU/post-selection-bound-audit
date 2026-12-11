"""Small identity-domain tests; Windows fixtures, or D-only real Linux controls.

Linux control creates ONLY two new workers and one short-lived owned descendant.
No ledger, signals, process-name exceptions, permission changes or GPU use.
D must place its tiny evidence/files inside its accounted isolation namespace.
"""
import argparse
import copy
import json
import os
import subprocess
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
import runtime_contract as contract


def evidence(worker, returncode=0):
    return {"worker":worker,"mechanism":"Popen.communicate_wait_returned",
            "returncode":returncode,"wait_return_unix_ns":time.time_ns()}


def local_fixtures():
    original_scan, original_required = contract._same_uid_identities, contract.require_linux
    original_link = os.readlink
    worker={"pid":100,"start_ticks":1000,"session_id":100,"process_group_id":100,"parent_pid":os.getpid()}
    # Numeric identity from D40, with synthetic worker tick later than it.
    worker["start_ticks"]=700000000
    old={"pid":1722555,"start_ticks":529841779,"session_id":1722553,"process_group_id":1722553,"parent_pid":1722553}
    cases=[]
    try:
        contract.require_linux=lambda:None
        def forbidden_sensitive_read(*args,**kwargs):
            raise AssertionError("unrelated cwd/fd must not be read")
        os.readlink=forbidden_sensitive_read
        contract._same_uid_identities=lambda:[old]
        result=contract.no_writers(worker,[],evidence(worker))
        assert result["older_unrelated_identities_excluded"]==1 and result["unrelated_cwd_fd_reads"]==0
        cases.append({"case":"old_unrelated_unreadable_cwd_fd_not_accessed","status":"PASS"})
        child={"pid":101,"start_ticks":700000001,"session_id":100,"process_group_id":100,"parent_pid":1}
        escaped={"pid":102,"start_ticks":700000002,"session_id":102,"process_group_id":102,"parent_pid":101}
        for name, rows, proof in (
            ("orphaned_session_descendant_rejected",[old,child],evidence(worker)),
            ("traceable_changed_session_descendant_rejected",[old,child,escaped],evidence(worker)),
            ("original_writer_identity_live_rejected",[old,worker],evidence(worker)),
            ("missing_wait_rejected",[old],{}),
            ("nonzero_wait_rejected",[old],evidence(worker,1))):
            contract._same_uid_identities=lambda rows=rows:rows
            try:contract.no_writers(worker,[],proof)
            except RuntimeError:cases.append({"case":name,"status":"PASS"})
            else:raise AssertionError(name)
        def unreadable():raise PermissionError("synthetic identity EACCES")
        contract._same_uid_identities=unreadable
        try:contract.no_writers(worker,[],evidence(worker))
        except PermissionError:cases.append({"case":"identity_permission_error_not_ignored","status":"PASS"})
        else:raise AssertionError("identity permission was ignored")
        reused={**worker,"start_ticks":700000010,"session_id":99,"process_group_id":99,"parent_pid":1}
        contract._same_uid_identities=lambda:[old,reused]
        contract.no_writers(worker,[],evidence(worker))
        cases.append({"case":"different_start_identity_not_claimed_old_writer","status":"PASS"})
        members,_=contract._domain_members(worker,[child,escaped])
        assert {p["pid"] for p in members}=={101,102}
    finally:
        contract._same_uid_identities=original_scan;contract.require_linux=original_required;os.readlink=original_link
    return {"status":"PASS","mode":"LOCAL_SYNTHETIC_IDENTITY_ONLY","cases":cases,
            "real_linux_controls":"D_REQUIRED_NOT_RUN","production_authorized":False}


def linux_controls(isolation_root, output_root):
    contract.require_linux()
    isolation=Path(isolation_root).resolve(strict=True);root=Path(output_root).resolve()
    if isolation not in root.parents or "isolation" not in isolation.parts or root.exists():
        raise RuntimeError("new leaf under explicit existing isolation namespace required")
    root.mkdir()
    module_root=str(Path(contract.__file__).parent)
    holder="import sys,time; f=open(sys.argv[1],'xb'); f.write(b'owned fence test\\n'); f.flush(); time.sleep(6); f.close()"
    negative="""import sys,subprocess,json,os,time
sys.path.insert(0,sys.argv[1]); from runtime_contract import proc_identity
sys.stdin.readline()
p=subprocess.Popen([sys.executable,'-B','-c',sys.argv[3],sys.argv[2]],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,close_fds=True)
identity=proc_identity(p.pid)
for _ in range(200):
 if os.path.isfile(sys.argv[2]): break
 time.sleep(.005)
else: raise RuntimeError('owned descendant did not open test file')
print(json.dumps({'descendant':identity}),flush=True)
"""
    p=subprocess.Popen([sys.executable,"-B","-c",negative,module_root,str(root/"owned-holder.txt"),holder],
        stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True)
    worker=contract.proc_identity(p.pid)
    out,err=p.communicate(b"go\n"); proof=evidence(worker,p.returncode)
    if p.returncode!=0:raise RuntimeError(err.decode(errors="replace"))
    descendant=json.loads(out)["descendant"]
    try:contract.no_writers(worker,[root],proof)
    except RuntimeError as exc:
        if "controlled writer domain not exited" not in str(exc):raise
        denial=str(exc)
    else:raise AssertionError("live owned holder was accepted")
    # Normal lifetime expiry only. Never signal this or any other process.
    deadline=time.monotonic()+15
    while time.monotonic()<deadline:
        try:current=contract.proc_identity(descendant["pid"])
        except (FileNotFoundError,ProcessLookupError):break
        if current["start_ticks"]!=descendant["start_ticks"]:break
        time.sleep(.1)
    else:raise RuntimeError("owned descendant has not disappeared after normal expiry; preserve evidence, no signal")
    positive="""import sys,json
sys.path.insert(0,sys.argv[1]); from runtime_contract import install_no_detach_boundary
sys.stdin.readline(); boundary=install_no_detach_boundary()
import os,posix,_posixsubprocess
denied=[]
for name,fn,args in [('os.setsid',os.setsid,()),('posix.setpgid',posix.setpgid,(0,0)),('posix.fork',posix.fork,()),('_posixsubprocess.fork_exec',_posixsubprocess.fork_exec,())]:
 try: fn(*args)
 except RuntimeError: denied.append(name)
 else: raise RuntimeError('process boundary did not reject '+name)
print(json.dumps({'boundary':boundary,'denied_calls':denied}),flush=True)
"""
    q=subprocess.Popen([sys.executable,"-B","-c",positive,module_root],stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True)
    who=contract.proc_identity(q.pid)
    stdout,stderr=q.communicate(b"go\n"); positive_proof=evidence(who,q.returncode)
    if q.returncode!=0:raise RuntimeError(stderr.decode(errors="replace"))
    accepted=contract.no_writers(who,[root],positive_proof)
    return {"status":"PASS","mode":"REAL_LINUX_OWNED_CONTROLS","negative":{"worker":worker,
        "wait":proof,"owned_descendant":descendant,"fence_denial":denial,"normal_expiry_observed":True},
        "positive":{"wait":positive_proof,"fence":accepted,"worker_controls":json.loads(stdout)},
        "unrelated_permissions_modified":False,"signals_sent":0,"ledger_calls":0,"production_authorized":False}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--linux-controls",action="store_true")
    parser.add_argument("--isolation-root");parser.add_argument("--output-root")
    args=parser.parse_args()
    result=linux_controls(args.isolation_root,args.output_root) if args.linux_controls else local_fixtures()
    print(json.dumps(result,sort_keys=True))
