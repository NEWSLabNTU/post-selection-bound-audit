"""Hash-bound single-process launcher for the registered 710-recording conversion."""
from __future__ import annotations
import argparse,gzip,hashlib,json,os,shutil,subprocess,sys,time
from pathlib import Path
import resource

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def canonical(p): return hashlib.sha256(json.dumps(p,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
def inside(root,p):
 root,p=Path(root).resolve(),Path(p).resolve()
 if p!=root and root not in p.parents: raise RuntimeError(f"path escape: {p}")
 if p.is_symlink(): raise RuntimeError(f"symlink path: {p}")
 return p
def allocated(root):
 total=0
 if not root.exists(): return 0
 for p in [root,*root.rglob("*")]:
  if p.is_symlink(): raise RuntimeError(f"symlink in controlled root: {p}")
  s=p.stat(); total+=int(getattr(s,"st_blocks",0)*512 or s.st_size)
 return total
def event(runtime,kind,**data):
 row={"event":kind,"utc":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),**data}
 with (runtime/"run_events.jsonl").open("a",encoding="utf-8") as f: f.write(json.dumps(row,sort_keys=True)+"\n");f.flush();os.fsync(f.fileno())
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--plan",type=Path,required=True);ap.add_argument("--config",type=Path,required=True)
 ap.add_argument("--plan-sha",required=True);ap.add_argument("--config-sha",required=True);a=ap.parse_args()
 if sha(a.config)!=a.config_sha: raise RuntimeError("config hash mismatch")
 with gzip.open(a.plan,"rt",encoding="utf-8") if a.plan.suffix==".gz" else a.plan.open(encoding="utf-8") as f: plan=json.load(f)
 if canonical(plan)!=a.plan_sha: raise RuntimeError("canonical plan hash mismatch")
 cfgraw=json.loads(a.config.read_text());
 if cfgraw.get("status")!="USER_APPROVED_GATE_S_FULL_ONLY" or cfgraw["canonical_plan_sha256"]!=a.plan_sha: raise RuntimeError("full config not approved/bound")
 root=inside(plan["paths"]["project_root"],plan["paths"]["project_root"]); paths={k:inside(root,v) for k,v in plan["paths"].items()}
 writer,runtime,code=paths["writer_root"],paths["runtime_root"],paths["code_root"]
 if writer.exists() and any(writer.iterdir()): raise RuntimeError(f"new root nonempty: {writer}")
 writer.mkdir(parents=True,exist_ok=True);runtime.mkdir(parents=True,exist_ok=True)
 unexpected={p.name for p in runtime.iterdir()}-{"nohup.lock","stdout.log","failed_attempts"}
 if unexpected: raise RuntimeError(f"runtime root has unexpected preexisting entries: {sorted(unexpected)}")
 runtime=(runtime.resolve()); lock=(runtime/"singleton.lock").open("x")
 lock.write(f"pid={os.getpid()} start={Path('/proc/self/stat').read_text().split()[21]}\n");lock.flush();os.fsync(lock.fileno())
 os.environ.update({"CUDA_VISIBLE_DEVICES":"","PYTHONDONTWRITEBYTECODE":"1","OMP_NUM_THREADS":"1","MKL_NUM_THREADS":"1","OPENBLAS_NUM_THREADS":"1","NUMEXPR_NUM_THREADS":"1"})
 for key,name in (("TMPDIR","tmp"),("TMP","tmp"),("TEMP","tmp"),("XDG_CACHE_HOME","cache"),("MPLCONFIGDIR","mpl"),("NUMBA_CACHE_DIR","numba")):
  p=runtime/name;p.mkdir(exist_ok=True);os.environ[key]=str(p)
 resource.setrlimit(resource.RLIMIT_AS,(17179869184,17179869184));os.nice(19)
 cp=subprocess.run([shutil.which("ionice"),"-c3","-p",str(os.getpid())],capture_output=True,text=True)
 if cp.returncode: raise RuntimeError(cp.stderr)
 os.environ["NUPLAN_DATA_ROOT"]=str(root);os.environ["NUPLAN_MAPS_ROOT"]=str(paths["maps_root"])
 sys.path.insert(0,str(code))
 from metadrive.scenario import ScenarioDescription
 from scenarionet.converter.nuplan.utils import get_nuplan_scenarios,convert_nuplan_scenario
 from gate_s_runtime import GateSConfig
 from scenarionet_bounded_integration import run_scenarionet_converter_recording
 cfg=GateSConfig.load(code/"gate_s_full_runtime_config.json")
 event(runtime,"run_start",pid=os.getpid(),plan_sha=a.plan_sha,config_sha=a.config_sha,recordings=len(plan["recordings"]),
       code_sha256={n:sha(code/n) for n in ("gate_s_full_launcher.py","gate_s_runtime.py","scenarionet_bounded_integration.py","adapter/bounded_writer.py","adapter/format_adapters.py")})
 try:
  for rec in plan["recordings"]:
   free=shutil.disk_usage(root).free; current=allocated(writer); nonwriter=allocated(runtime)
   remaining=max(0,945_000_000_000-current)
   if free < 4_000_000_000_000+remaining+4*1024**3: raise RuntimeError("DF_ADMISSION_STOP")
   if current>900_000_000_000: raise RuntimeError("PHYSICAL_OBSERVATION_STOP")
   if nonwriter>4*1024**3: raise RuntimeError("NONWRITER_STOP")
   shards=[]
   for s in rec["shards"]:
    p=inside(paths["extracted_root"],paths["extracted_root"]/s["member_path"])
    if not p.is_file() or p.stat().st_size!=s["bytes"]: raise RuntimeError(f"input mismatch: {p}")
    shards.append(p)
   if any(p.parent!=shards[0].parent for p in shards): raise RuntimeError("recording spans archive dirs")
   event(runtime,"recording_start",ordinal=rec["ordinal"],recording_id=rec["recording_id"])
   scenarios=get_nuplan_scenarios(str(shards[0].parent),str(paths["maps_root"]),logs=[p.stem for p in shards])
   run_scenarionet_converter_recording(writer,cfg,rec["recording_id"],convert_nuplan_scenario,scenarios,"v1.1","nuplan",scenario_description=ScenarioDescription,audit_events=[{"event":"recording_start","ordinal":rec["ordinal"],"recording_id":rec["recording_id"]}])
   event(runtime,"recording_complete",ordinal=rec["ordinal"],recording_id=rec["recording_id"],writer_allocated=allocated(writer))
  event(runtime,"run_complete",exit_code=0)
 except BaseException as e:
  event(runtime,"run_failed",exit_code=1,error=type(e).__name__,message=str(e)[:2000]);raise
 return 0
if __name__=="__main__": raise SystemExit(main())
