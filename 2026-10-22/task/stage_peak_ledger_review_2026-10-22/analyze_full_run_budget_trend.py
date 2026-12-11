"""Bounded budget trend report from immutable plan, pilot evidence and remote budget state."""
from __future__ import annotations
import base64, csv, gzip, json, subprocess, datetime, shlex
from collections import defaultdict
from pathlib import Path

HERE=Path(__file__).resolve().parent
PLAN=HERE/"GATE_S_FULL_PLAN_CANDIDATE_V0_1.json.gz"
FINAL=HERE/"GATE_S_PILOT_FINAL_VALIDATION_REPORT_V0_1.json"
PILOT=Path(r"D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\cache_conversion_pilot_manifest.csv")
OUT=HERE/"FULL_RUN_BUDGET_TREND_2026-10-23.md"
with gzip.open(PLAN,"rt",encoding="utf-8") as f: plan=json.load(f)
with FINAL.open(encoding="utf-8") as f: final=json.load(f)
with PILOT.open(encoding="utf-8-sig",newline="") as f: pilot={r["recording_id"]:r for r in csv.DictReader(f)}
pilot_actual={r["recording_id"]:r for r in final["recordings"]}

remote=r'''import json,pathlib,shutil,subprocess,time
w=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/nuplan_train_dev_v2_full_v0_1')
r=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/runtime/gate_s_full_v0_1')
p=json.loads((w/'budget_state.json').read_text())
res=p.get('reservations',{})
staging=0
if res:
 x=next(iter(res.values())); q=w/'.staging'/x['staging_name']
 cp=subprocess.run(['du','-s','-B1',str(q)],text=True,capture_output=True)
 if cp.returncode==0: staging=int(cp.stdout.split()[0])
print(json.dumps({'utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'published':p.get('published',{}),'reservations':res,'staging_allocated_bytes':staging,'free_bytes':shutil.disk_usage(w).free,'events_mtime_ns':(r/'run_events.jsonl').stat().st_mtime_ns}))'''
bootstrap="import base64;exec(base64.urlsafe_b64decode('"+base64.urlsafe_b64encode(remote.encode()).decode()+"').decode())"
command=" ".join(shlex.quote(x) for x in ["python3","-c",bootstrap])
cp=subprocess.run(["ssh.exe","-o","BatchMode=yes","-o","ConnectTimeout=15","-i",r"C:\Users\12254\.ssh\id_ed25519","thsxw@10.4.42.243",command],capture_output=True,text=True,timeout=40)
if cp.returncode: raise SystemExit(cp.stderr)
snap=json.loads(cp.stdout)
published=snap["published"]

def layer(split,city):
    city = city if city in {"boston","las_vegas","pittsburgh","singapore"} else "city_unverified"
    return split,city
pilot_sums=defaultdict(lambda:[0,0,0])
for rid,row in pilot.items():
 a=pilot_actual[rid]; k=layer(row["source_split"],row["city"])
 pilot_sums[k][0]+=int(a["input_bytes"]); pilot_sums[k][1]+=int(a["logged_output_bytes"]); pilot_sums[k][2]+=1

stats=defaultdict(lambda:{"full_n":0,"full_in":0,"done_n":0,"done_in":0,"done_out":0,"remain_in":0})
for rec in plan["recordings"]:
 k=layer(rec["split"],rec["city"]); s=stats[k]; s["full_n"]+=1;s["full_in"]+=rec["input_bytes"]
 if rec["recording_id"] in published:
  s["done_n"]+=1;s["done_in"]+=rec["input_bytes"]
  s["done_out"]+=int(published[rec["recording_id"]]["actual_file_bytes"])
 else:s["remain_in"]+=rec["input_bytes"]

lines=[]; total_frozen=total_observed=actual=0
for k in sorted(stats):
 s=stats[k]; pin,pout,pn=pilot_sums[k]; frozen=pout/pin
 planned=s["done_out"]+s["remain_in"]*frozen
 observed=None if not s["done_in"] else s["done_out"]/s["done_in"]
 sensitivity=None if observed is None else s["done_out"]+s["remain_in"]*observed
 total_frozen+=planned; actual+=s["done_out"]
 if sensitivity is not None: total_observed+=sensitivity
 else: total_observed+=planned
 lines.append((k,s,frozen,observed,planned,sensitivity,pn))

md=["# Full-run budget trend", "",f"Snapshot UTC: `{snap['utc']}`. Published data are complete recordings only; current staging is separate.","",
"| Layer | Done/full | Done input GB | Remaining input GB | Actual published GB | Pilot n | Frozen pilot ratio | Current layer ratio | Frozen-rate total GB | Current-rate sensitivity GB |",
"|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
for (sp,city),s,fr,ob,pl,se,pn in lines:
 md.append(f"| {sp}/{city} | {s['done_n']}/{s['full_n']} | {s['done_in']/1e9:.2f} | {s['remain_in']/1e9:.2f} | {s['done_out']/1e9:.2f} | {pn} | {fr:.4f} | {'—' if ob is None else f'{ob:.4f}'} | {pl/1e9:.2f} | {'—' if se is None else f'{se/1e9:.2f}'} |")
md += ["",f"- Published: **{len(published)}/710**, actual file bytes **{actual/1e9:.2f} GB**.",
f"- Current staging allocated bytes: **{snap['staging_allocated_bytes']/1e9:.2f} GB** (excluded from published actuals and estimators).",
f"- Updated frozen-algorithm total: **{total_frozen/1e9:.2f} GB** = completed actual + remaining layer input × original pilot layer ratio.",
f"- Current-layer-rate sensitivity total: **{total_observed/1e9:.2f} GB**; this is not a bound or confidence interval.",
f"- Free disk: **{snap['free_bytes']/1e12:.3f} TB**; 4 TB floor headroom **{(snap['free_bytes']-4_000_000_000_000)/1e12:.3f} TB**.","",
"The 900 GB stop risk is assessed against the frozen-algorithm update, not recording-count extrapolation. Layers with few or no completed recordings retain their original pilot rate; current-rate sensitivities are diagnostic only."]
OUT.write_text("\n".join(md)+"\n",encoding="utf-8")
print(json.dumps({'report':str(OUT),'snapshot':snap['utc'],'published':len(published),'staging_bytes':snap['staging_allocated_bytes'],'frozen_total_bytes':round(total_frozen),'observed_sensitivity_bytes':round(total_observed),'free_bytes':snap['free_bytes']}))
