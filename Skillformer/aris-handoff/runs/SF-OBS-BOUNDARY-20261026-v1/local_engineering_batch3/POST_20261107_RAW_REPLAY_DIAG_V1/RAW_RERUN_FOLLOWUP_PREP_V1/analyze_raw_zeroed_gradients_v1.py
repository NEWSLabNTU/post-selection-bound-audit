"""Analyze returned formal raw v4 zeroed-gradient evidence locally."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
sys.path[:0] = [str(RUN),str(RUN.parent/"POST_20261106_SHARED_GPU_V1")]
from raw_rerun_artifacts_v1 import FAILURE_LOG_CAP, validate_events

UPDATES = 19200
MAX_LR = 3e-4
FAILED_UPDATE = 9560
EXPECTED_COUNT = 1087
PROGRESS = (RUN.parent / "POST_20261106_DETACHED_LAUNCH_V1/RAW_DIVERGENCE_REPLAY_V1"
            / "RAW_DIVERGENCE_PROGRESS_V1.csv")
REPLAY = (RUN / "A4_ACTIONS/a4_raw_replay_readback_20261107_v2/ATTEMPT2/RETURNED/replay/diag.json")
CLAUDE = RUN / "CLAUDE_RAW_REPLAY_DIAGNOSIS_V1.md"
PROGRESS_SHA = "f5bb189147a4600c27650cf6baf29ab03b17ddb9064328d487abfe411820df2d"
REPLAY_SHA = "31ee0fe781e556168a4f5651a5259700ef5cd3628c07463d890438949a68fc80"
CLAUDE_SHA = "8d8b93937c34c8474d093445adb721350449f8d1b8e6906c539dabdf69f61dfa"


def bounded(path, cap, expected=None):
    with path.open("rb") as stream:
        data=stream.read(cap+1)
    if len(data)>cap:
        raise ValueError(f"file exceeds {cap} byte limit: {path.name}")
    sha=hashlib.sha256(data).hexdigest()
    if expected is not None and sha!=expected:
        raise ValueError(f"SHA-256 differs: {path.name}")
    return data,dict(path=str(path.resolve()),sha256=sha,bytes=len(data))


def rate_for_update(update):
    """Reconstruct rate read immediately before optimizer.step in trainer v4."""
    if type(update) is not int or not 1<=update<=UPDATES:
        raise ValueError("step outside the pinned schedule")
    epoch=update-1
    peak=0.3*UPDATES-1
    initial=MAX_LR/25.0
    if epoch<=peak:
        start,end,frac=initial,MAX_LR,epoch/peak
    else:
        start,end,frac=MAX_LR,initial/10000.0,(epoch-peak)/(UPDATES-1-peak)
    return end+(start-end)/2.0*(math.cos(math.pi*frac)+1.0)


def module_for(name):
    parts=name.split(".")
    for part in parts:
        if part in {"pos_emb","pos_emb_interact","pos_emb_road"} and "state_encoder" not in parts:
            return f"Fourier.{part}"
    if "roadgraph" in parts:
        return "roadgraph"
    if "encoder" in parts:
        i=parts.index("encoder")
        if i+2<len(parts) and parts[i+1]=="blocks" and parts[i+2].isdigit():
            return f"encoder.block_{int(parts[i+2])}"
        return "encoder.other"
    for component in ("state_encoder","decoder","regressor","query","projection1","projection2"):
        if component in parts:
            return component
    return "unclassified"


def read_events(raw):
    stop=raw.rfind(b"\n")+1
    complete=raw[:stop]
    events=validate_events(complete,FAILED_UPDATE-1) if complete else []
    return events,len(raw)-stop


def bins(steps, size):
    counts=Counter((step-1)//size for step in steps)
    return [dict(start=i*size+1,end=min((i+1)*size,FAILED_UPDATE-1),zeroed_records=counts[i])
            for i in range((FAILED_UPDATE-2)//size+1)]


def progress_table(data):
    rows=list(csv.DictReader(io.StringIO(data.decode("utf-8"),newline="")))
    by_step=defaultdict(list)
    for row in rows:
        step=int(row["step"])
        rate=float(row["learning_rate"])
        if not math.isclose(rate_for_update(step),rate,rel_tol=0,abs_tol=1e-14):
            raise ValueError(f"diagnostic LR disagrees with pinned OneCycle convention at step {step}")
        norm=float(row["gradient_norm_before_clip"])
        ade=float(row["V0_ADE"]) if row["V0_ADE"] else None
        by_step[step].append(dict(step=step,event=row["event"],loss=float(row["loss"]),
                                  norm=norm if math.isfinite(norm) else str(norm),
                                  learning_rate=rate,V0_ADE=ade))
    evaluations=[row for at_step in by_step.values() for row in at_step if row["V0_ADE"] is not None]
    first_exceeds={str(cut):next((step for step in sorted(by_step)
                                  if any(float(row["norm"])>cut for row in by_step[step])),None)
                   for cut in (10,100,10000)}
    failure=next(row for at_step in by_step.values() for row in at_step
                 if row["event"]=="nonfinite_gradient_norm")
    return by_step,dict(rows=len(rows),unique_sampled_steps=len(by_step),failure=failure,
                        first_sampled_norm_exceeds=first_exceeds,validation_points=len(evaluations),
                        best_sampled_validation=min(evaluations,key=lambda row:row["V0_ADE"]))


def analyze(log, expected=None):
    raw,source=bounded(log,FAILURE_LOG_CAP,expected)
    progress,progress_pin=bounded(PROGRESS,2<<20,PROGRESS_SHA)
    replay,replay_pin=bounded(REPLAY,1<<20,REPLAY_SHA)
    _,claude_pin=bounded(CLAUDE,128<<10,CLAUDE_SHA)
    events,tail=read_events(raw)
    sampled,diag=progress_table(progress)
    replay=json.loads(replay)
    if replay["diagnostic_only"] is not True or replay["eligible_for_u"] is not False:
        raise ValueError("replay scope differs")
    parameters=Counter()
    modules=Counter()
    affected=Counter()
    trace=[]
    for event in events:
        step=event["update"]
        groups=set()
        for item in event["top_parameter_norms"]:
            name=item["parameter"]
            parameters[name]+=1
            group=module_for(name)
            modules[group]+=1
            groups.add(group)
        affected.update(groups)
        trace.append(dict(update=step,learning_rate=rate_for_update(step),
                          schedule_phase="rise" if step<=5760 else "decay",
                          top_parameters=[item["parameter"] for item in event["top_parameter_norms"]],
                          diagnostic_samples_at_same_update=sampled.get(step,[])))
    steps=[event["update"] for event in events]
    highlighted=["Fourier.pos_emb_interact","encoder.block_0","encoder.block_1"]
    comparison=[
        dict(source="formal_raw_v4_zeroed_log",event_count=len(steps),first_zeroed=steps[0] if steps else None,
             failure_kind="element-level non-finite gradient",failure_update=FAILED_UPDATE,
             failure_learning_rate_reconstructed=rate_for_update(FAILED_UPDATE),
             top10_overlap_with_replay={key:affected[key] for key in highlighted},
             note="Count and ranks are for returned complete log records only."),
        dict(source="diagnostic_raw_progress",**diag,
             note="Sampled training norms, not a complete event log; comparison by update index only."),
        dict(source="fixed_point_replay",reproduction=replay["reproduction"],
             first_nonfinite_step=replay["first_nonfinite_step"],
             precision_path_status=replay["precision_health"]["status"],
             cuda_rng_and_scheduler_missing=replay["cuda_rng_and_scheduler_missing"],
             criterion_comparisons=replay["comparisons"],highlighted_parameter_modules=highlighted,
             additional_observation="Roadgraph logits near 4.4e4 are a separate observation, not a top-10 rank or causal attribution.",
             note="Claude reported interaction Fourier and first two encoder blocks at replay spikes; eval disables dropout. No causal or precision conclusion."),
    ]
    return dict(schema="skillformer_raw_zeroed_gradient_analysis_v1",
                sources=dict(zeroed_log=source,diagnostic_progress=progress_pin,replay_diag=replay_pin,
                             replay_review=claude_pin),
                record_count=len(steps),expected_count_from_failure_stderr=EXPECTED_COUNT,
                count_matches_failure_stderr=len(steps)==EXPECTED_COUNT,
                ignored_unterminated_tail_bytes=tail,
                first_zeroed_update=steps[0] if steps else None,last_zeroed_update=steps[-1] if steps else None,
                scheduled_updates=UPDATES,observed_step_range=[1,FAILED_UPDATE-1],
                schedule=dict(max_lr=MAX_LR,pct_start=0.3,div_factor=25.0,final_div_factor=10000.0,
                              anneal="cos",index="update - 1 before optimizer.step and scheduler.step",
                              lr_values="reconstructed; diagnostic CSV values independently cross-checked"),
                bins_100=bins(steps,100),bins_960=bins(steps,960),zeroed_updates=trace,
                parameter_frequency=[dict(parameter=name,appearances=count,module=module_for(name))
                                     for name,count in sorted(parameters.items(),key=lambda p:(-p[1],p[0]))],
                module_frequency=[dict(module=name,parameter_appearances=count,affected_steps=affected[name])
                                  for name,count in sorted(modules.items(),key=lambda p:(-p[1],p[0]))],
                comparison_table=comparison,eligible_for_u=False)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log",type=Path)
    parser.add_argument("--expected-sha256",help="optional SHA-256 from accepted readback evidence")
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    try:
        report=analyze(args.log,args.expected_sha256)
        with args.output.open("x",encoding="utf-8") as stream:
            json.dump(report,stream,indent=2,sort_keys=True,allow_nan=False)
            stream.write("\n")
    except (OSError,ValueError,KeyError,TypeError) as exc:
        parser.exit(2,f"REFUSED: {exc}\n")
    print(json.dumps({k:report[k] for k in ("record_count","first_zeroed_update",
                                         "count_matches_failure_stderr","ignored_unterminated_tail_bytes")}))


if __name__=="__main__":
    main()

