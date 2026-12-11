"""Comparison-worker-only synchronous child policy; never a production path.

C's hash-bound Matplotlib font callsite plus exactly one hash-bound Python 3.10
platform._Processor.from_subprocess `uname -p` callsite. Caller source/function/
line, literal argv, keywords, resolved executable bytes and synchronous
Popen+communicate+wait are bound. All other subprocess paths still fail closed.
Import at worker top level, before C replaces _posixsubprocess.fork_exec.
"""
from __future__ import annotations
import ast
import hashlib
import io
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path
from sync_font_discovery import bound, validate_policy, _POPEN, _FORK_EXEC

if sys.platform=="linux":
    assert type(_FORK_EXEC).__name__=="builtin_function_or_method","child_policy must be imported before fork_exec is replaced"
else:
    assert _FORK_EXEC is None  # Windows local fixture only; Linux guard behaviour is tested by server probes.


def platform_callsite(source):
    """AST-bind the single literal subprocess call inside _Processor.from_subprocess."""
    tree=ast.parse(Path(source).read_text(encoding="utf-8"),filename=str(source))
    classes=[n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=="_Processor"]
    if len(classes)!=1:raise RuntimeError("platform _Processor class missing/ambiguous")
    functions=[n for n in classes[0].body if isinstance(n,ast.FunctionDef) and n.name=="from_subprocess"]
    if len(functions)!=1:raise RuntimeError("platform from_subprocess function missing/ambiguous")
    calls=[n for n in ast.walk(functions[0]) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute)
        and isinstance(n.func.value,ast.Name) and n.func.value.id=="subprocess"]
    if len(calls)!=1 or calls[0].func.attr!="check_output" or len(calls[0].args)!=1:
        raise RuntimeError("platform must contain exactly one subprocess.check_output call")
    call=calls[0]
    try:argv=ast.literal_eval(call.args[0])
    except ValueError:raise RuntimeError("literal platform argv required") from None
    if argv!=["uname","-p"]:raise RuntimeError("platform argv differs from uname -p")
    keywords={k.arg:k.value for k in call.keywords}
    stderr,text=keywords.get("stderr"),keywords.get("text")
    if (len(call.keywords)!=2 or set(keywords)!={"stderr","text"}
        or not (isinstance(stderr,ast.Attribute) and isinstance(stderr.value,ast.Name)
                and stderr.value.id=="subprocess" and stderr.attr=="DEVNULL")
        or not (isinstance(text,ast.Constant) and text.value is True)):
        raise RuntimeError("platform keywords must be exactly stderr=subprocess.DEVNULL, text=True")
    return {"line":call.lineno,"end_line":call.end_lineno,"argv":argv}


def validate_platform_policy(binding):
    policy=json.loads(bound(binding).read_text(encoding="utf-8"))
    if policy.get("schema")!="comparison-sync-platform-uname-v1":raise RuntimeError("sync platform policy schema")
    if (policy.get("production_authorized") is not False or policy.get("binding_scope")!="COMPARISON_WORKER_ONLY_NOT_PRODUCTION"
        or policy.get("class")!="_Processor" or policy.get("function")!="from_subprocess" or policy.get("command")!=["uname","-p"]
        or policy.get("keywords")!={"stderr":"subprocess.DEVNULL","text":True}):
        raise RuntimeError("only the reviewed comparison platform uname callsite allowed")
    source=bound(policy["platform_module"]);binary=bound(policy["executable"])
    if os.name=="posix" and ((binary.stat().st_mode & 0o6000) or not os.access(binary,os.X_OK)):
        raise RuntimeError("platform executable must be executable and non-setuid/non-setgid")
    if bound(policy["subprocess_module"])!=Path(subprocess.__file__).resolve():
        raise RuntimeError("synchronous subprocess implementation binding mismatch")
    if source.name!="platform.py":raise RuntimeError("only actual platform module allowed")
    if type(policy.get("timeout_seconds")) is not int or not 1<=policy["timeout_seconds"]<=30:
        raise RuntimeError("explicit bounded 1..30 second child timeout required")
    if type(policy.get("max_stdout_bytes")) is not int or not 1<=policy["max_stdout_bytes"]<=65536:
        raise RuntimeError("explicit bounded stdout size required")
    return policy,platform_callsite(source)


class SyncChildPolicy:
    """C's SyncFontDiscovery generalised to one active verified binding at a time."""
    def __init__(self,font_binding,platform_binding,runtime_guard):
        self.font_binding,self.platform_binding=font_binding,platform_binding
        self.font_policy,self.font_calls=validate_policy(font_binding)
        self.platform_policy,self.platform_call=validate_platform_policy(platform_binding)
        self.guard=runtime_guard
        self.active=None
        self.receipts=[]
        self.rejected=[]
        self.probing=False

    def _reject(self,row):
        if self.probing:row["probe"]=True
        self.rejected.append(row)

    def permit_audit(self,event,args):
        active=self.active
        if event=="subprocess.Popen" and active is not None and active["thread"]==threading.get_ident() and not active["audit_used"]:
            executable,argv,cwd,env=args
            expected=active["argv"]
            if os.name=="nt":expected=subprocess.list2cmdline(expected)
            if executable==active["executable"] and argv==expected and cwd is None and env is None:
                active["audit_used"]=True
                return True
        stack=[];frame=sys._getframe(1)
        while frame is not None and len(stack)<8:
            stack.append(f"{frame.f_code.co_filename}:{frame.f_lineno}:{frame.f_code.co_name}");frame=frame.f_back
        executable,argv=(args[0],args[1]) if event=="subprocess.Popen" and len(args)==4 else (None,args)
        self._reject({"kind":"audit","event":event,"executable":repr(executable)[:500],"argv":repr(argv)[:500],
            "stack":stack,"reason":"audit event outside verified synchronous child call","time_ns":time.time_ns()})
        return False

    def guarded_fork_exec(self,*args,**kwargs):
        active=self.active
        if (active is None or active["thread"]!=threading.get_ident() or not active["audit_used"]
            or active["fork_used"] or _FORK_EXEC is None):
            raise RuntimeError("raw fork outside verified synchronous child call")
        # Exact installed Python POSIX call shape, unchanged from C. No preexec/detach/identity change.
        if (kwargs or len(args)!=21 or args[0]!=active["argv"]
            or args[1]!=(os.fsencode(active["executable"]),)
            or args[2] is not True or args[4] is not None or args[5] is not None
            or len(args[3])!=1 or type(args[3][0]) is not int or args[3][0]<=2 or args[14] is not True
            or args[15] is not False or any(args[i] is not None for i in (16,17,18,20)) or args[19]!=-1):
            raise RuntimeError("unreviewed raw child fork options; no detach/preexec/identity change")
        active["fork_used"]=True
        return _FORK_EXEC(*args,**kwargs)

    def _font_match(self,frame,args,kwargs):
        source=self.font_policy["font_manager"]
        if (len(args)!=1 or kwargs or frame.f_code.co_name!=self.font_policy["function"]
            or frame.f_globals.get("__name__")!="matplotlib.font_manager"
            or str(Path(frame.f_code.co_filename).resolve())!=source["path"]):
            return False
        return len([c for c in self.font_calls if c["line"]<=frame.f_lineno<=c["end_line"] and args[0]==c["argv"]])==1

    def _platform_match(self,frame,args,kwargs):
        call=self.platform_call
        return (frame.f_code.co_name=="from_subprocess" and frame.f_globals.get("__name__")=="platform"
            and str(Path(frame.f_code.co_filename).resolve())==self.platform_policy["platform_module"]["path"]
            and call["line"]<=frame.f_lineno<=call["end_line"]
            and len(args)==1 and type(args[0]) is list and args[0]==["uname","-p"]
            and set(kwargs)=={"stderr","text"} and type(kwargs["stderr"]) is int
            and kwargs["stderr"]==subprocess.DEVNULL and kwargs["text"] is True)

    def check_output(self,*args,**kwargs):
        frame=sys._getframe(1)
        binding=None
        if self.active is None:
            if self._font_match(frame,args,kwargs):binding="font"
            elif self._platform_match(frame,args,kwargs):binding="platform"
        if binding is None:
            self._reject({"kind":"check_output","file":frame.f_code.co_filename,"function":frame.f_code.co_name,
                "line":frame.f_lineno,"module":frame.f_globals.get("__name__"),"args":repr(args)[:500],
                "kwargs_keys":sorted(kwargs),"reason":"active child call in progress" if self.active is not None
                else "not a verified synchronous child callsite","time_ns":time.time_ns()})
            raise RuntimeError("subprocess call is not a verified synchronous child callsite")
        return self._run(binding,args[0])

    def _run(self,binding,command):
        if binding=="font":
            policy,_=validate_policy(self.font_binding);stderr=subprocess.PIPE
        else:
            policy,_=validate_platform_policy(self.platform_binding);stderr=subprocess.DEVNULL
        self.guard.authorize_remaining()
        executable=policy["executable"]["path"]
        argv=[executable,*command[1:]]
        started=time.time_ns()
        self.active={"thread":threading.get_ident(),"binding":binding,"argv":argv,"executable":executable,
            "audit_used":False,"fork_used":False}
        try:
            process=_POPEN(argv,executable=executable,stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,stderr=stderr,close_fds=True,shell=False,
                start_new_session=False,preexec_fn=None)
        finally:
            self.active=None  # permission never spans wait or returns to SDK code.
        receipt={"binding":binding,"argv":argv,"pid":process.pid,"identity":None,"status":"SPAWNED_WAIT_REQUIRED",
            "started_unix_ns":started,"start_new_session":False,"shell":False}
        self.receipts.append(receipt)
        if sys.platform=="linux":
            from runtime_contract import proc_identity
            identity=proc_identity(process.pid)
            receipt["identity"]=identity
            current=proc_identity(os.getpid())
            if (identity["parent_pid"]!=os.getpid() or identity["session_id"]!=current["session_id"]
                or identity["process_group_id"]!=current["process_group_id"]):
                raise RuntimeError("child escaped writer session/group; no continuation")
        try:
            stdout,errout=process.communicate(timeout=policy["timeout_seconds"])
        except subprocess.TimeoutExpired:
            receipt.update(status="TIMEOUT_EXIT_UNCONFIRMED_PRESERVE_NO_SIGNAL",observed_unix_ns=time.time_ns())
            raise RuntimeError("verified child command timed out; no close/commit/retry/signal")
        receipt.update({"returncode":process.returncode,
            "status":"SYNCHRONOUS_WAIT_RETURNED","wait_return_unix_ns":time.time_ns(),
            "stdout_sha256":hashlib.sha256(stdout).hexdigest(),"stdout_bytes":len(stdout),
            "stderr_sha256":hashlib.sha256(errout).hexdigest() if errout is not None else None})
        text=None
        if binding=="platform":
            # Python 3.10 Popen(text=True) decoding: TextIOWrapper defaults, universal newlines.
            w=io.TextIOWrapper(io.BytesIO())
            receipt.update(text_encoding=w.encoding,text_errors=w.errors)
            text=stdout.decode(w.encoding,w.errors).replace("\r\n","\n").replace("\r","\n")
            receipt["stdout_text"]=text
        self.guard.authorize_remaining()
        if len(stdout)>policy["max_stdout_bytes"]:raise RuntimeError("child stdout exceeds explicit limit")
        if process.returncode:
            raise RuntimeError("verified child command nonzero exit; no continuation")
        return stdout if binding=="font" else text

    def install(self):
        self.guard.sync_font_discovery=self  # RuntimeGuard.audit reads this attribute name.
        subprocess.check_output=self.check_output
        if _FORK_EXEC is not None:
            import _posixsubprocess
            _posixsubprocess.fork_exec=self.guarded_fork_exec
            if hasattr(subprocess,"_fork_exec"):subprocess._fork_exec=self.guarded_fork_exec
        return {"policy":"comparison-sync-child-v2","font_policy_binding":self.font_binding,
            "platform_policy_binding":self.platform_binding,
            "verified_calls":{"font":self.font_calls,"platform":self.platform_call},
            "child_calls":self.receipts,"rejected_calls":self.rejected,"native_direct_syscalls_covered":False}


def install_comparison_boundary(font_binding,platform_binding,guard):
    from runtime_contract import install_no_detach_boundary
    base=install_no_detach_boundary(None,guard)  # C blocks os/posix detach and fork_exec first.
    result=SyncChildPolicy(font_binding,platform_binding,guard).install()
    result["blocked_entrypoints"]=base["blocked_entrypoints"]
    result["base_policy"]=base["policy"]
    return result
