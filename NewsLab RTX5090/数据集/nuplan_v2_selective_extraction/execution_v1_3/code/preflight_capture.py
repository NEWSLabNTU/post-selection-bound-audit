"""Capture a read-only lab preflight locally. Importing this module never connects."""
import argparse
import base64
from datetime import datetime, timezone, timedelta
import json
from pathlib import Path
import subprocess
import sys
import uuid

HOST = "thsxw@10.4.42.243"
WINDOWS_IDENTITY = r"C:\Users\12254\.ssh\id_ed25519"
WSL_IDENTITY = "/home/thsxw/.ssh/id_ed25519"
BEGIN, END = "PREFLIGHT_V13_JSON_BEGIN", "PREFLIGHT_V13_JSON_END"
GPU_MARKER = "PREFLIGHT_V13_GPU_RC="

# This code runs only after the literal first remote command nvidia-smi.
REMOTE_PYTHON = r'''
import ctypes, datetime, json, os, platform, pwd, stat, subprocess, time
ROOT="/mnt/disk1/thsxw/unitraj_av2_v1"
commands={}
def command(name, argv, optional=False):
    try:
        p=subprocess.run(argv,capture_output=True,text=True,timeout=15)
        value={"argv":argv,"returncode":p.returncode,"stdout":p.stdout,"stderr":p.stderr}
    except (OSError,subprocess.TimeoutExpired) as exc:
        value={"argv":argv,"returncode":None,"error":str(exc)}
    value["optional"]=optional
    commands[name]=value
    return value
def cpu():
    with open("/proc/stat") as h:
        vals=[int(v) for v in h.readline().split()[1:9]]
    return {"total":sum(vals),"iowait":vals[4],"monotonic":time.monotonic()}
def guarded(path):
    current="/"
    for part in path.strip("/").split("/"):
        current=os.path.join(current,part)
        st=os.lstat(current)
        if stat.S_ISLNK(st.st_mode):
            raise RuntimeError("SYMLINK_REFUSED:"+current)
    return os.lstat(path)
def small_task_file(path):
    st=guarded(path)
    if not stat.S_ISREG(st.st_mode) or st.st_uid!=os.getuid() or st.st_nlink!=1 or st.st_size>2000000:
        raise RuntimeError("TASK_FILE_REFUSED")
    fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
    with os.fdopen(fd) as h:
        return h.read()
uid=os.getuid()
result={"uid":uid,"user":pwd.getpwuid(uid).pw_name,"hostname":platform.node(),
        "python":platform.python_version(),"machine":platform.machine(),
        "server_epoch":time.time(),"server_utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}
command("date",["date","--iso-8601=seconds"])
command("id",["id"])
command("pwd",["pwd"])
command("uptime",["uptime"])
gpu=command("gpu_compute_pids",["nvidia-smi","--query-compute-apps=pid","--format=csv,noheader,nounits"])
result["gpu_processes"]=[]
if gpu["returncode"]==0:
    for p in gpu["stdout"].splitlines():
        if p.strip().isdigit():
            result["gpu_processes"].append(command("gpu_pid_"+p.strip(),
                 ["ps","-p",p.strip(),"-o","user,pid,ppid,stat,etime,comm"],optional=True))
before=cpu()
command("vmstat",["vmstat","1","5"])
command("iostat",["iostat","-xz","1","5"],optional=True)
after=cpu()
total,wa=after["total"]-before["total"],after["iowait"]-before["iowait"]
valid=total>0 and 0<=wa<=total
result["iowait_baseline_pct"]=100*wa/total if valid else None
result["baseline_interval"]={"before":before,"after":after,
                            "method":"delta /proc/stat over preflight sampling; not first cumulative vmstat row"}
command("df_bytes",["df","-B1","/mnt/disk1"])
command("df_human",["df","-h","/mnt/disk1"])
with open("/proc/net/dev") as h: result["network_raw"]=h.read()
with open("/proc/diskstats") as h: result["diskstats_raw"]=h.read()
result["task_paths"]={}
for rel in ["data/raw/nuplan/zips","data/extracted/nuplan_v1.1_split_v2",
            "data/extracted/nuplan_v1.1_split_v2_manifest"]:
    path=ROOT+"/"+rel
    try:
        st=guarded(path)
        result["task_paths"][rel]={"dev":st.st_dev,"ino":st.st_ino,"uid":st.st_uid,"mode":st.st_mode}
        if rel.endswith("/zips"):
            result["zip_file_metadata"]=[{"name":e.name,"bytes":e.stat(follow_symlinks=False).st_size,
                "mode":e.stat(follow_symlinks=False).st_mode}
                for e in os.scandir(path)]
    except FileNotFoundError:
        result["task_paths"][rel]={"absent":True}
    except Exception as exc:
        result["task_paths"][rel]={"refused":str(exc)}
result["task_download_status"]={}
for name in ["resilient_manager.pid","resilient_manager_state.json"]:
    try:
        content=small_task_file(ROOT+"/data/raw/nuplan/manifest/"+name)
        if name.endswith(".pid"):
            result["task_download_status"][name]={"recorded_pid":content.strip(),
              "note":"Historical PID alone is not process ownership evidence."}
            if content.strip().isdigit():
                try:
                    owner=os.stat("/proc/"+content.strip()).st_uid
                    result["task_download_status"][name]["current_process_uid"]=owner
                    if owner==uid:
                        result["task_download_status"][name]["same_uid_basic_status"]=command(
                          "task_recorded_pid",["ps","-p",content.strip(),"-o","user,pid,ppid,stat,etime,comm"],True)
                    else:
                        result["task_download_status"][name]["foreign_process_details_skipped"]=True
                except FileNotFoundError:
                    result["task_download_status"][name]["pid_not_running"]=True
        else:
            result["task_download_status"][name]=json.loads(content)
    except Exception as exc:
        result["task_download_status"][name]={"unavailable":str(exc)}
priority=command("priority_probe",["nice","-n","19","ionice","-c3","python3","-I","-S","-B","-c",
 "import ctypes,json,os,platform; v=ctypes.CDLL(None,use_errno=True).syscall(252,1,0) if platform.machine()=='x86_64' else -1; "
 "print(json.dumps({'nice':os.getpriority(os.PRIO_PROCESS,0),'io_class':v>>13 if v>=0 else None}))"])
try:
    pv=json.loads(priority["stdout"])
    priority_ok=pv["nice"]==19 and pv["io_class"]==3
except Exception:
    priority_ok=False
required=["date","id","pwd","uptime","gpu_compute_pids","vmstat","df_bytes","df_human","priority_probe"]
result["required_queries_ok"]=all(commands[n]["returncode"]==0 for n in required) and valid and priority_ok
result["required_queries_ok"]=result["required_queries_ok"] and platform.machine()=="x86_64" and tuple(map(int,platform.python_version_tuple()[:2]))>=(3,10)
result["required_queries_ok"]=result["required_queries_ok"] and not any(
    "refused" in value for value in result["task_paths"].values())
result["commands"]=commands
result["workload_started"]=False
print("PREFLIGHT_V13_JSON_BEGIN")
print(json.dumps(result,ensure_ascii=False,separators=(",",":")))
print("PREFLIGHT_V13_JSON_END")
'''


def remote_command():
    encoded = base64.b64encode(REMOTE_PYTHON.encode("utf-8")).decode("ascii")
    return ("nvidia-smi\n"
            "preflight_gpu_rc=$?\n"
            "printf '\\nPREFLIGHT_V13_GPU_RC=%s\\n' \"$preflight_gpu_rc\"\n"
            "if [ \"$preflight_gpu_rc\" -ne 0 ]; then exit \"$preflight_gpu_rc\"; fi\n"
            "python3 -I -S -B -c \"import base64;exec(base64.b64decode('" + encoded + "'))\"\n")


def connection(transport):
    key = WINDOWS_IDENTITY if transport == "windows" else WSL_IDENTITY
    prefix = ["ssh.exe"] if transport == "windows" else ["wsl.exe","-d","Ubuntu-22.04","--","ssh"]
    flags = ["-o","BatchMode=yes","-i",key,
             "-o","IdentitiesOnly=yes","-o","IdentityAgent=none",
             "-o","PasswordAuthentication=no","-o","KbdInteractiveAuthentication=no",
             "-o","StrictHostKeyChecking=yes","-o","ConnectTimeout=15",HOST]
    return prefix + flags, key


def classify(stdout, stderr, returncode, transport):
    text = stdout.decode("utf-8",errors="replace")
    gpu = None
    for line in text.splitlines():
        if line.startswith(GPU_MARKER):
            try:
                gpu = int(line[len(GPU_MARKER):])
            except ValueError:
                pass
    snapshot = None
    if text.count(BEGIN)==1 and text.count(END)==1:
        try:
            snapshot = json.loads(text.split(BEGIN,1)[1].split(END,1)[0].strip())
        except (ValueError,IndexError):
            pass
    _, key = connection(transport)
    return {"transport":transport,"identity_file":key,"ssh_returncode":returncode,
            "planned_first_remote_command":"nvidia-smi","first_query_return_observed":gpu is not None,
            "first_query_returncode":gpu,
            "remote_execution_evidence":"FIRST_QUERY_RETURNED" if gpu is not None else "NOT_CONFIRMED",
            "structured_snapshot_received":snapshot is not None,
            "required_preflight_queries_passed":bool(returncode==0 and gpu==0 and snapshot and
                                                      snapshot.get("required_queries_ok") is True),
            "resource_review_approved":False,"workload_started":False}, snapshot


def main():
    parser=argparse.ArgumentParser(description="Read-only lab preflight; --capture explicitly required.")
    parser.add_argument("--capture",action="store_true",required=True)
    parser.add_argument("--transport",choices=["windows","wsl"],default="windows")
    parser.add_argument("--output-root",type=Path,default=Path(__file__).parent.parent/"preflight_attempts")
    args=parser.parse_args()
    stamp=datetime.now(timezone(timedelta(hours=8))).strftime("%Y%m%dT%H%M%S%z")
    attempt_id="client_"+stamp+"_"+uuid.uuid4().hex[:8]
    out=args.output_root/attempt_id
    out.mkdir(parents=True,exist_ok=False)
    argv,key=connection(args.transport)
    started=datetime.now(timezone.utc).isoformat()
    try:
        result=subprocess.run(argv+[remote_command()],capture_output=True,timeout=65)
        stdout,stderr,code=result.stdout,result.stderr,result.returncode
    except subprocess.TimeoutExpired as exc:
        stdout,stderr,code=exc.stdout or b"",exc.stderr or b"",124
    record,snapshot=classify(stdout,stderr,code,args.transport)
    record.update(attempt_id=attempt_id,client_started_utc=started,
                  client_ended_utc=datetime.now(timezone.utc).isoformat())
    pub=key+".pub"
    fingerprint_argv=(["ssh-keygen.exe","-lf",pub] if args.transport=="windows" else
                      ["wsl.exe","-d","Ubuntu-22.04","--","ssh-keygen","-lf",pub])
    try:
        fingerprint=subprocess.run(fingerprint_argv,capture_output=True,timeout=10)
        record["public_key_fingerprint_output"]=fingerprint.stdout.decode(errors="replace").strip()
        record["fingerprint_returncode"]=fingerprint.returncode
    except (OSError,subprocess.TimeoutExpired) as exc:
        record["public_key_fingerprint_unavailable"]=str(exc)
    for name,data in [("stdout.txt",stdout),("stderr.txt",stderr)]:
        with (out/name).open("xb") as handle: handle.write(data)
    with (out/"client_record.json").open("x",encoding="utf-8") as handle:
        json.dump(record,handle,ensure_ascii=False,indent=2)
    if snapshot is not None:
        with (out/"preflight.json").open("x",encoding="utf-8") as handle:
            json.dump(snapshot,handle,ensure_ascii=False,indent=2)
    print(json.dumps(dict(record,local_directory=str(out)),ensure_ascii=False))
    return 0 if record["required_preflight_queries_passed"] else 2


if __name__=="__main__":
    raise SystemExit(main())

