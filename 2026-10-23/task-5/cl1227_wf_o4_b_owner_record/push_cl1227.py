"""CL1227. One new three-line checksum file. No task data or administrative journal."""
import os, sys, hashlib, subprocess, datetime, re
from pathlib import Path
here = Path(__file__).resolve().parent
root = here.parent
repo = root / "cl141_timestamp_repo" / "repo"
verify = here / "remote_1227"
url = "https://github.com/YatmingLuk/agent-selection-audit-registrations.git"
base = "d6fb6d062842733f4d7775a77f3878f5c4437f50"
cl148 = "b16c4bd2a1c320a4375d0ba569f339a57fdb217b"
wf = "277c9aaa9762d675dc0961a467c34eb978656388"
wfpath = "push57_2026-11-21/cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md"
target = "SHA256_CL1227.txt"
want = "d04e9766357ad0e8e4252ba7ed0509394db62f632a167d76cd464a092def36c7"
inputs = [
    (r"cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md", "25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf"),
    (r"cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md", "56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237"),
    (r"cl1227_wf_o4_b_owner_record\OWNER_CL1227_O4_B_SIGN.txt", "1d1dfec134e25a62fd8e3b29c589d89fafdc2eca9c3b80b1bb7a7f46f1821b4f"),
]
env = {**os.environ, "GIT_TERMINAL_PROMPT":"0", "GCM_INTERACTIVE":"Never"}
def require(ok, desc):
    if not ok:
        raise RuntimeError(desc)
def git(*args, at=repo):
    p = subprocess.run(["git","-C",str(at),"-c","push.followTags=false","-c","push.recurseSubmodules=no",*args],
                       check=True, stdout=subprocess.PIPE, env=env, timeout=100)
    return p.stdout
def text(*a, at=repo):
    return git(*a,at=at).decode("utf-8").strip()
def digest(b):
    return hashlib.sha256(b).hexdigest()
def source():
    b = (here / target).read_bytes()
    require(digest(b)==want, "manifest")
    rows = []
    for path,h in inputs:
        require(digest((root / path).read_bytes())==h, "source differs")
        rows.append(h+"  "+Path(path).name+"\n")
    require(b=="".join(rows).encode("ascii") and len(rows)==3, "unexpected payload")
    return b
def pins():
    require(text("rev-parse","--show-toplevel")==repo.as_posix(),"root")
    require(text("symbolic-ref","HEAD")=="refs/heads/main","branch")
    for opts in [[],["--push"]]:
        require(text("remote","get-url",*opts,"--all","origin")==url,"origin")
    require(text("config","--get","core.autocrlf")=="false","line endings")
    require(not text("status","--porcelain=v1","--untracked-files=all"),"worktree")
    git("merge-base","--is-ancestor",cl148,wf)
    git("merge-base","--is-ancestor",wf,base)
    require(digest(git("show",wf+":"+wfpath))=="405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e","Wayformer identity")
    require(not text("ls-tree","--name-only",base,"--",target),"existing target")
def remote(expected):
    line = text("ls-remote","--exit-code",url,"refs/heads/main")
    require(line==expected+"\trefs/heads/main","remote main changed")
    print("REMOTE",line,flush=True)
def verify_rev(rev, folder):
    require(re.fullmatch("[0-9a-f]{40}",rev) is not None,"commit format")
    require(text("rev-parse","HEAD",at=folder)==rev,"head")
    require(text("show","-s","--format=%P",rev,at=folder)==base,"parent")
    require(text("diff","--name-status","--no-renames",base,rev,at=folder)=="A\t"+target,"unexpected tree")
    require(git("show",rev+":"+target,at=folder)==source(),"blob")
    print("VERIFIED",rev,text("show","-s","--format=%cI",rev,at=folder),base,target,want,flush=True)
def gate():
    src=here/"PLAN_CL1227_PUSH.md"
    receipt=(here/"CLAIMS_PLAN_CL1227_PUSH.txt").read_text(encoding="utf-8").splitlines()
    require(receipt[-1]=="RESULT: PASS" and "draft sha256 after fill: "+digest(src.read_bytes()) in receipt,"gate")
    require(("| "+digest(Path(__file__).read_bytes())) in src.read_text(encoding="utf-8"),"script")
def main():
    action=sys.argv[1]
    if action=="verify":
        rev=sys.argv[2]
        remote(rev)
        require(not verify.exists(), "verification destination must be new")
        git("clone","--no-checkout","--depth=2","--single-branch","--branch","main","--no-tags",url,str(verify),at=here)
        require(text("remote","get-url","origin",at=verify)==url,"verify origin")
        verify_rev(rev, verify)
        print("OBSERVED_UTC",datetime.datetime.now(datetime.timezone.utc).isoformat())
        return
    pins()
    b=source()
    if action=="inspect":
        require(text("rev-parse","HEAD")==base and not (repo/target).exists(),"preconditions")
        print("LOCAL_PRE",url,base,wf,cl148,want,"OK")
        return
    gate()
    if action=="commit":
        require(text("rev-parse","HEAD")==base,"base")
        with (repo/target).open("xb") as f:
            f.write(b)
        git("add","--",target)
        require(text("diff","--cached","--name-status")=="A\t"+target and git("show",":"+target)==b,"index")
        git("commit","--only","-m","Timestamp CL1227","--",target)
        verify_rev(text("rev-parse","HEAD"),repo)
    elif action=="push":
        rev=sys.argv[2]
        verify_rev(rev,repo)
        remote(base)
        print("PUSH_BEGIN_UTC",datetime.datetime.now(datetime.timezone.utc).isoformat(),flush=True)
        print(text("push","--porcelain","--no-follow-tags","--recurse-submodules=no","origin",rev+":refs/heads/main"))
        print("PUSH_END_UTC",datetime.datetime.now(datetime.timezone.utc).isoformat(),flush=True)
    else:
        raise ValueError(action)
if __name__=="__main__":
    main()
