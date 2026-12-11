"""Local CPU timings for the pinned v2 and v4 S6 update paths on synthetic inputs."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import statistics
import sys
from pathlib import Path
from time import perf_counter_ns

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
BUNDLE = RUN / "RAW_RERUN_V1/bundle"
sys.path.insert(0,str(BUNDLE))
import formal_s6_train_v2 as v2
import formal_s6_train_v4 as v4
from formal_native_model_v2 import SceneModel, native_types, pack_inputs


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def measure(function, before, samples, warmup=3):
    results=[]
    for i in range(samples+warmup):
        before()
        started=perf_counter_ns()
        function()
        elapsed=perf_counter_ns()-started
        if i>=warmup:
            results.append(elapsed/1e6)
    return results


def stats(times):
    return dict(median_ms=statistics.median(times),min_ms=min(times),max_ms=max(times),
                sample_count=len(times),samples_ms=times)


def baseline_clip(model):
    # Exact v2 gradient clipping expression. The shared loss check and update
    # order below follow the original train_s6 loop for both versions.
    return torch.nn.utils.clip_grad_norm_(model.parameters(),5.0,error_if_nonfinite=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    torch.set_float32_matmul_precision("highest")
    device=torch.device("cpu")
    manifest=json.loads((RUN/"RAW_RERUN_V1/STATIC_BUNDLE_MANIFEST.json").read_bytes())
    files=manifest["bundle"]["files"]
    paths={name:BUNDLE/name for name in ("model_utils.py","model_fourier.py","model_state.py","model_codec.py",
                 "formal_s6_train_v2.py","formal_s6_train_v4.py","formal_native_model_v2.py")}
    pins={name:sha(path) for name,path in paths.items()}
    assert all(pins[name]==files[name]["sha256"] for name in pins)
    assert Path(v2.__file__)==paths["formal_s6_train_v2.py"] and Path(v4.__file__)==paths["formal_s6_train_v4.py"]
    ns,config=native_types({key:dict(path=str(paths[f"model_{key}.py"]),sha256=pins[f"model_{key}.py"])
                             for key in ("utils","fourier","state","codec")})
    rng=np.random.default_rng(1001)
    batch_size=2
    rows=[dict(agents=rng.normal(size=(2,20,9)).astype(np.float32),
               matrix=rng.normal(size=(3,20,32)).astype(np.float32),
               agent_valid_mask=np.ones((2,20),dtype=np.bool_),
               map_valid_mask=np.ones((3,20),dtype=np.bool_)) for _ in range(batch_size)]
    packed=pack_inputs(rows,device)
    truth=torch.from_numpy(rng.normal(size=(batch_size,30,2)).astype(np.float32))

    def create():
        torch.manual_seed(1001)
        return SceneModel(ns,config,"full","raw_waypoint",None).train()

    def full_update(variant):
        model=create()
        optimizer=torch.optim.AdamW([p for p in model.parameters() if p.requires_grad],
                                    lr=3e-4,weight_decay=1e-4,eps=1e-4)
        scheduler=torch.optim.lr_scheduler.OneCycleLR(optimizer,max_lr=3e-4,total_steps=20)
        losses=[]
        def step():
            optimizer.zero_grad(set_to_none=True)
            loss=model.loss(packed,truth)
            assert bool(torch.isfinite(loss))
            loss.backward()
            if variant=="v2":
                baseline_clip(model)
            else:
                assert v4.clip_s6_gradients(model,len(losses)+1) is None
            optimizer.step()
            scheduler.step()
            losses.append(loss.item())
        times=measure(step,lambda:None,5,warmup=1)
        checksum=sum(float(p.detach().double().sum()) for p in model.parameters())
        return times,losses,checksum

    paired=[]
    for order in (("v2","v4"),("v4","v2"),("v2","v4")):
        results={key:full_update(key) for key in order}
        assert results["v2"][1:]==results["v4"][1:], "paired finite trajectories differ"
        paired.append(dict(order=list(order),timing={key:stats(results[key][0]) for key in order},
                           loss_trace=results["v2"][1],final_weight_checksum=results["v2"][2]))

    model=create()
    model.loss(packed,truth).backward()
    named=[(name,p) for name,p in model.named_parameters() if p.grad is not None]
    grads=[p.grad for _,p in named]
    finite=[g.clone() for g in grads]
    assert all(g.device.type=="cpu" and g.dtype==torch.float32 for g in grads)
    largest=max(range(len(grads)),key=lambda i:grads[i].numel())

    def reset(overflow=False):
        for grad,original in zip(grads,finite):
            grad.copy_(original)
        if overflow:
            grads[largest].fill_(1e20)

    def scan():
        assert bool(torch.stack([torch.isfinite(g).all() for g in grads]).all())

    def probe():
        return torch.nn.utils.get_total_norm(grads).item()

    def diagnostics():
        norms=[(name,torch.linalg.vector_norm(p.grad.detach(),dtype=torch.float64).item()) for name,p in named]
        return sorted(norms,key=lambda pair:(-pair[1],pair[0]))[:10]

    reset(True)
    assert math.isinf(probe())
    try:
        baseline_clip(model)
    except RuntimeError as exc:
        assert "non-finite" in str(exc)
    else:
        raise AssertionError("v2 accepted synthetic overflow")
    reset(True)
    event=v4.clip_s6_gradients(model,1)
    assert event["total_gradient_norm"]=="+inf" and all(not bool(g.any()) for g in grads)

    # Compare v2/v4 with identical restored gradients. Time candidate extra
    # phases separately to avoid inclusive profiler double counting.
    micro={}
    for label,op,overflow in (
            ("v2_clip_finite",lambda:baseline_clip(model),False),
            ("v4_clip_finite",lambda:v4.clip_s6_gradients(model,1),False),
            ("v4_clip_forced_overflow",lambda:v4.clip_s6_gradients(model,1),True),
            ("element_finiteness_scan",scan,False),
            ("extra_total_norm_probe",probe,False),
            ("fp64_top10_on_forced_overflow",diagnostics,True)):
        micro[label]=stats(measure(op,lambda:reset(overflow),20))

    output=dict(schema="skillformer_raw_v4_cpu_timing_v1",synthetic=True,device=str(device),
                runtime=dict(python=platform.python_version(),torch=torch.__version__,platform=platform.platform(),
                             threads=torch.get_num_threads(),interop_threads=torch.get_num_interop_threads()),
                source_sha256=pins,parameter_gradient_tensors=len(grads),
                parameter_gradient_elements=sum(g.numel() for g in grads),
                inputs=dict(batch=batch_size,valid_agents_per_sample=2,valid_lanes_per_sample=3,
                            padded_shapes=[list(t.shape) for t in packed]),
                update_timing=dict(iterations_per_run=6,timed_per_run=5,paired_runs=paired,
                                   v2=stats([x for p in paired for x in p["timing"]["v2"]["samples_ms"]]),
                                   v4=stats([x for p in paired for x in p["timing"]["v4"]["samples_ms"]])),
                gradient_microbench=micro,
                validation="same finite loss trace and final parameter checksum per pair",
                exclusions=["input packing","data I/O","V0 evaluation","FLOPs accounting","log disk writes","GPU"])
    with args.output.open("x",encoding="utf-8") as stream:
        json.dump(output,stream,indent=2,sort_keys=True,allow_nan=False)
        stream.write("\n")
    print(json.dumps(dict(output=str(args.output),v2_ms=output["update_timing"]["v2"]["median_ms"],
                          v4_ms=output["update_timing"]["v4"]["median_ms"],
                          micro={k:v["median_ms"] for k,v in micro.items()})))


if __name__=="__main__":
    main()

