"""Only hash-bound Matplotlib font-discovery check_output calls may spawn.

Not an executable-name whitelist. Exact caller source/function/line, literal
argv, resolved executable bytes and synchronous Popen+communicate+wait are
bound. All other subprocess paths still fail closed. No shell or detach.
"""
from __future__ import annotations
import ast
import hashlib
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

_POPEN = subprocess.Popen
try:
    import _posixsubprocess
    _FORK_EXEC = _posixsubprocess.fork_exec  # actual bound Python 3.9 uses this module attribute.
except ImportError:
    _FORK_EXEC = None  # Windows local fixture only; no claim to exercise Linux raw fork.


def digest(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda:f.read(1<<20),b""):h.update(block)
    return h.hexdigest()


def bound(binding):
    raw=Path(binding["path"]).absolute()
    if raw != raw.resolve() or not raw.is_file() or any(p.is_symlink() for p in (raw,*raw.parents)):
        raise RuntimeError("sync font policy requires explicit resolved regular paths")
    if digest(raw) != binding["sha256"]:raise RuntimeError("sync font file SHA mismatch: "+str(raw))
    return raw


def validate_policy(binding):
    policy=json.loads(bound(binding).read_text(encoding="utf-8"))
    if policy.get("schema")!="task-c-sync-font-discovery-v1":raise RuntimeError("sync font policy schema")
    source=bound(policy["font_manager"]);binary=bound(policy["executable"])
    if os.name=="posix" and ((binary.stat().st_mode & 0o6000) or not os.access(binary,os.X_OK)):
        raise RuntimeError("font executable must be executable and non-setuid/non-setgid")
    if bound(policy["subprocess_module"])!=Path(subprocess.__file__).resolve():
        raise RuntimeError("synchronous subprocess implementation binding mismatch")
    if source.name!="font_manager.py" or policy.get("function")!="_get_fontconfig_fonts":
        raise RuntimeError("only actual Matplotlib font-discovery callsite allowed")
    if type(policy.get("timeout_seconds")) is not int or not 1<=policy["timeout_seconds"]<=60:
        raise RuntimeError("explicit bounded 1..60 second child timeout required")
    if type(policy.get("max_stdout_bytes")) is not int or not 1<=policy["max_stdout_bytes"]<=16*(1<<20):
        raise RuntimeError("explicit bounded stdout size required")
    tree=ast.parse(source.read_text(encoding="utf-8"),filename=str(source))
    functions=[n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name==policy["function"]]
    if len(functions)!=1:raise RuntimeError("font-discovery function missing/ambiguous")
    calls=[]
    for node in ast.walk(functions[0]):
        if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and isinstance(node.func.value,ast.Name) and node.func.value.id=="subprocess":
            if node.func.attr!="check_output" or len(node.args)!=1 or node.keywords:
                raise RuntimeError("unreviewed font subprocess API/options")
            argv=ast.literal_eval(node.args[0])
            if not isinstance(argv,list) or not argv or argv[0]!="fc-list" or any(type(x) is not str for x in argv):
                raise RuntimeError("literal actual fc-list argv required")
            calls.append({"line":node.lineno,"end_line":node.end_lineno,"argv":argv})
    calls.sort(key=lambda r:r["line"])
    if not calls or policy["commands"]!=[x["argv"] for x in calls]:
        raise RuntimeError("policy must bind ALL actual literal font-discovery command calls")
    return policy,calls


class SyncFontDiscovery:
    def __init__(self,binding,runtime_guard):
        self.binding=binding
        self.policy,self.calls=validate_policy(binding)
        self.guard=runtime_guard
        self.active=None
        self.receipts=[]

    def permit_audit(self,event,args):
        active=self.active
        if event!="subprocess.Popen" or active is None or active["thread"]!=threading.get_ident() or active["audit_used"]:
            return False
        executable,argv,cwd,env=args
        expected=active["argv"]
        if os.name=="nt":expected=subprocess.list2cmdline(expected)
        if executable!=self.policy["executable"]["path"] or argv!=expected or cwd is not None or env is not None:
            return False
        active["audit_used"]=True
        return True

    def guarded_fork_exec(self,*args,**kwargs):
        active=self.active
        if (active is None or active["thread"]!=threading.get_ident() or not active["audit_used"]
            or active["fork_used"] or _FORK_EXEC is None):
            raise RuntimeError("raw fork outside verified synchronous font call")
        # Exact installed Python 3.9 POSIX call shape from D42 source. Do not
        # infer a different interpreter's raw argument layout or allow preexec.
        if (kwargs or len(args)!=21 or args[0]!=active["argv"]
            or args[1]!=(os.fsencode(self.policy["executable"]["path"]),)
            or args[2] is not True or args[4] is not None or args[5] is not None
            or len(args[3])!=1 or type(args[3][0]) is not int or args[3][0]<=2 or args[14] is not True
            or args[15] is not False or any(args[i] is not None for i in (16,17,18,20)) or args[19]!=-1):
            raise RuntimeError("unreviewed raw font fork options; no detach/preexec/identity change")
        active["fork_used"]=True
        return _FORK_EXEC(*args,**kwargs)

    def check_output(self,*args,**kwargs):
        frame=sys._getframe(1)
        source=self.policy["font_manager"]
        if (self.active is not None or len(args)!=1 or kwargs or frame.f_code.co_name!=self.policy["function"]
            or frame.f_globals.get("__name__")!="matplotlib.font_manager"
            or str(Path(frame.f_code.co_filename).resolve())!=source["path"]):
            raise RuntimeError("subprocess call is not the verified synchronous font callsite")
        matching=[c for c in self.calls if c["line"]<=frame.f_lineno<=c["end_line"] and args[0]==c["argv"]]
        if len(matching)!=1:raise RuntimeError("font command/call line differs from bound source")
        validate_policy(self.binding)  # exact source/binary bytes remain bound at each launch.
        self.guard.authorize_remaining()
        argv=[self.policy["executable"]["path"],*args[0][1:]]
        started=time.time_ns()
        self.active={"thread":threading.get_ident(),"argv":argv,"audit_used":False,"fork_used":False}
        try:
            process=_POPEN(argv,executable=self.policy["executable"]["path"],stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,stderr=subprocess.PIPE,close_fds=True,shell=False,
                start_new_session=False,preexec_fn=None)
        finally:
            self.active=None  # permission never spans wait or returns to SDK code.
        identity=None
        receipt={"argv":argv,"pid":process.pid,"identity":None,"status":"SPAWNED_WAIT_REQUIRED",
            "started_unix_ns":started,"start_new_session":False,"shell":False}
        self.receipts.append(receipt)
        if sys.platform=="linux":
            from runtime_contract import proc_identity
            identity=proc_identity(process.pid)
            receipt["identity"]=identity
            current=proc_identity(os.getpid())
            if (identity["parent_pid"]!=os.getpid() or identity["session_id"]!=current["session_id"]
                or identity["process_group_id"]!=current["process_group_id"]):
                raise RuntimeError("font child escaped writer session/group; no continuation")
        try:
            stdout,stderr=process.communicate(timeout=self.policy["timeout_seconds"])
        except subprocess.TimeoutExpired:
            receipt.update(status="TIMEOUT_EXIT_UNCONFIRMED_PRESERVE_NO_SIGNAL",observed_unix_ns=time.time_ns())
            raise RuntimeError("verified font command timed out; no close/commit/retry/signal")
        receipt.update({"returncode":process.returncode,
            "status":"SYNCHRONOUS_WAIT_RETURNED","started_unix_ns":started,"wait_return_unix_ns":time.time_ns(),
            "stdout_sha256":hashlib.sha256(stdout).hexdigest(),"stdout_bytes":len(stdout),
            "stderr_sha256":hashlib.sha256(stderr).hexdigest()})
        self.guard.authorize_remaining()
        if len(stdout)>self.policy["max_stdout_bytes"]:raise RuntimeError("font stdout exceeds explicit limit")
        if process.returncode:
            raise RuntimeError("verified font command nonzero exit; no continuation")
        return stdout

    def install(self):
        self.guard.sync_font_discovery=self
        subprocess.check_output=self.check_output
        if _FORK_EXEC is not None:
            _posixsubprocess.fork_exec=self.guarded_fork_exec
            if hasattr(subprocess,"_fork_exec"):subprocess._fork_exec=self.guarded_fork_exec
        return {"policy":"controlled-sync-font-child-v1","policy_binding":self.binding,
            "verified_calls":self.calls,"child_calls":self.receipts,"native_direct_syscalls_covered":False}


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--policy",required=True);parser.add_argument("--policy-sha256",required=True)
    a=parser.parse_args();p,c=validate_policy({"path":a.policy,"sha256":a.policy_sha256})
    print(json.dumps({"status":"READONLY_PREFLIGHT_PASS_NO_RESERVE","policy":p,"calls":c},sort_keys=True))
