"""Exact D42 source-function test plus local real synchronous subprocess test.

Neither is a real Linux SDK import. D must rerun the whole approved acceptance.
"""
import argparse
import ast
import functools
import hashlib
import json
import logging
import os
import subprocess
import sys
import types
import threading
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"code"))
import sync_font_discovery as sync
from runtime_contract import RuntimeGuard


def write(path,value):
    with path.open("x",encoding="utf-8") as f:json.dump(value,f,sort_keys=True)


def binding(path):return {"path":str(Path(path).resolve()),"sha256":sync.digest(path)}


class Client:
    def authorize_write(self,**kwargs):return {"fixture_rpc":True,**kwargs}


def run_case(case,root,actual_source):
    root.mkdir(parents=True,exist_ok=False)
    if case=="real_sync":
        source=root/"font_manager.py"
        with source.open("x",encoding="utf-8") as f:
            f.write("def _get_fontconfig_fonts():\n    a = subprocess.check_output(['fc-list', '--help'])\n    b = subprocess.check_output(['fc-list', '--version'])\n    return a, b\n")
        commands=[["fc-list","--help"],["fc-list","--version"]]
    else:
        source=Path(actual_source).resolve()
        assert sync.digest(source)=="e630f2e5a443227d06af60d9c3f3869cd815ab0c4958742f711e95095f31a868"
        module=ast.parse(source.read_text(encoding="utf-8"))
        function=next(n for n in module.body if isinstance(n,ast.FunctionDef) and n.name=="_get_fontconfig_fonts")
        calls=sorted((n for n in ast.walk(function) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute)
            and isinstance(n.func.value,ast.Name) and n.func.value.id=="subprocess"),key=lambda n:n.lineno)
        commands=[ast.literal_eval(c.args[0]) for c in calls]
    policy={"schema":"task-c-sync-font-discovery-v1","font_manager":binding(source),
        "subprocess_module":binding(subprocess.__file__),"executable":binding(sys.executable),
        "function":"_get_fontconfig_fonts","commands":commands,"timeout_seconds":1,"max_stdout_bytes":1<<20}
    if case=="help_only":policy["commands"]=policy["commands"][:1]
    if case=="wrong_binary_hash":policy["executable"]["sha256"]="0"*64
    pp=root/"policy.json";write(pp,policy)
    if case in ("help_only","wrong_binary_hash"):
        try:sync.validate_policy(binding(pp))
        except RuntimeError:return {"case":case,"status":"PASS","spawn_count":0}
        raise AssertionError("invalid policy accepted")
    runtime=root/"runtime";runtime.mkdir()
    guard=RuntimeGuard(Client(),{"token":"local-fixture","reserved_bytes":64<<20},runtime,root/"publication")
    runner=sync.SyncFontDiscovery(binding(pp),guard)
    if case=="raw_fork_contract":
        calls=[]
        sync._FORK_EXEC=lambda *a,**kw:calls.append(a) or 123
        argv=[policy["executable"]["path"],"--help"]
        raw=[argv,(os.fsencode(policy["executable"]["path"]),),True,(9,),None,None,1,2,3,4,5,6,7,8,True,False,None,None,None,-1,None]
        def active():runner.active={"thread":threading.get_ident(),"argv":argv,"audit_used":True,"fork_used":False}
        for index,value in ((15,True),(20,lambda:None),(2,False),(16,0)):
            active();bad=list(raw);bad[index]=value
            try:runner.guarded_fork_exec(*bad)
            except RuntimeError:pass
            else:raise AssertionError("raw escape option accepted")
        active();assert runner.guarded_fork_exec(*raw)==123
        try:runner.guarded_fork_exec(*raw)
        except RuntimeError:pass
        else:raise AssertionError("second raw fork within one permission accepted")
        assert len(calls)==1
        return {"case":case,"status":"PASS","raw_shape":"ACTUAL_D42_PYTHON39_21_ARGS","raw_syscall":"MOCKED"}
    module=ast.parse(source.read_text(encoding="utf-8"))
    node=next(n for n in module.body if isinstance(n,ast.FunctionDef) and n.name=="_get_fontconfig_fonts")
    namespace={"__name__":"matplotlib.font_manager","subprocess":subprocess,"lru_cache":functools.lru_cache,
        "Path":Path,"os":os,"_log":logging.getLogger("fixture")}
    exec(compile(ast.Module(body=[node],type_ignores=[]),str(source),"exec"),namespace)
    synthetic=[]
    if case!="real_sync":
        class FakeProcess:
            def __init__(self,argv,**kw):
                assert kw["start_new_session"] is False and kw["shell"] is False and kw["preexec_fn"] is None and kw["close_fds"] is True
                sys.audit("subprocess.Popen",kw["executable"],subprocess.list2cmdline(argv) if os.name=="nt" else argv,None,None)
                self.pid=999999;self.returncode=None;self.argv=argv
                synthetic.append(argv)
            def communicate(self,timeout=None):
                if case=="timeout":raise subprocess.TimeoutExpired(self.argv,timeout)
                self.returncode=2 if case=="nonzero" else 0
                return (b"--format support" if self.argv[1]=="--help" else b"/fonts/a.ttf\n/fonts/b.otf\n"),b""
            def kill(self):raise AssertionError("timeout must not signal")
        sync._POPEN=FakeProcess
    runner.install();sys.addaudithook(guard.audit)
    if case in ("unknown_callsite","escape_kwargs"):
        try:subprocess.check_output(["fc-list","--help"],**({"start_new_session":True} if case=="escape_kwargs" else {}))
        except RuntimeError:return {"case":case,"status":"PASS","spawn_count":0}
        raise AssertionError("unreviewed call accepted")
    try:returned=namespace["_get_fontconfig_fonts"]()
    except RuntimeError:
        if case not in ("timeout","nonzero"):raise
        assert len(runner.receipts)==1
        if case=="timeout":assert runner.receipts[0]["status"]=="TIMEOUT_EXIT_UNCONFIRMED_PRESERVE_NO_SIGNAL"
        return {"case":case,"status":"PASS","receipts":runner.receipts,"signals":0}
    if case=="real_sync":
        assert b"Python" in returned[1]
        assert len(runner.receipts)==2 and all(r["returncode"]==0 for r in runner.receipts)
    else:
        assert [x.as_posix() for x in returned]==["/fonts/a.ttf","/fonts/b.otf","."]
        assert [r[1:] for r in synthetic]==[c[1:] for c in commands]
        assert commands[1][1].endswith("\\n")  # actual source has backslash+n, not a newline byte.
    # Permission expires on return: same executable is not globally allowed.
    try:sync._POPEN([str(Path(sys.executable).resolve()),"--version"],executable=str(Path(sys.executable).resolve()),
        stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,close_fds=True,shell=False,start_new_session=False,preexec_fn=None)
    except RuntimeError:pass
    else:raise AssertionError("spawn outside exact synchronous context accepted")
    return {"case":case,"status":"PASS","receipts":runner.receipts,
        "real_process":case=="real_sync","actual_D42_function":case!="real_sync","real_SDK_import":False}


def main():
    p=argparse.ArgumentParser();p.add_argument("--case");p.add_argument("--root",required=True);p.add_argument("--actual-source",required=True)
    a=p.parse_args();root=Path(a.root).resolve()
    if a.case:
        print(json.dumps(run_case(a.case,root,a.actual_source),sort_keys=True));return
    root.mkdir(parents=True,exist_ok=False);results=[]
    for case in ("actual_source","real_sync","help_only","wrong_binary_hash","unknown_callsite","escape_kwargs","timeout","nonzero","raw_fork_contract"):
        child=subprocess.run([sys.executable,"-B",__file__,"--case",case,"--root",str(root/case),"--actual-source",a.actual_source],
            capture_output=True,text=True,timeout=30)
        assert child.returncode==0,(case,child.stdout,child.stderr)
        result=json.loads(child.stdout);results.append(result);write(root/(case+"-result.json"),result)
    final={"status":"PASS","cases":results,"server_connected":False,"production_authorized":False,
        "real_Linux_fc_list_and_full_SDK_import":"D_REQUIRED_NOT_RUN_BY_C"}
    write(root/"RESULT.json",final);print(json.dumps(final,sort_keys=True))

if __name__=="__main__":main()
