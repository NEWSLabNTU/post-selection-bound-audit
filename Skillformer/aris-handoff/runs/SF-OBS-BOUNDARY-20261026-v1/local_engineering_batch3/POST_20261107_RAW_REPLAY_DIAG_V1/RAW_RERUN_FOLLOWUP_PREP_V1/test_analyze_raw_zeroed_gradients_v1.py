"""Synthetic analyzer CLI tests and optional PyTorch 2.7 schedule verification."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import analyze_raw_zeroed_gradients_v1 as analysis
from a4_action_wire_v3 import canonical


def event(step,*names):
    return canonical(dict(update=step,total_gradient_norm="+inf",
                          top_parameter_norms=[dict(parameter=name,norm=float(10-i))
                                               for i,name in enumerate(names)]))


def run_cli(root,data,name,expect=0,expected_sha=None):
    src,dst=root/(name+".jsonl"),root/(name+".json")
    src.write_bytes(data)
    command=[sys.executable,"-I","-B",str(HERE/"analyze_raw_zeroed_gradients_v1.py"),
             str(src),"--output",str(dst)]
    if expected_sha is not None:
        command.extend(["--expected-sha256",expected_sha])
    done=subprocess.run(command,timeout=20,capture_output=True)
    assert done.returncode==expect,(done.stdout,done.stderr)
    if expect:
        assert not dst.exists()
        return done.stderr.decode("utf-8")
    return json.loads(dst.read_bytes())


def torch_lr_check():
    import torch
    p=torch.nn.Parameter(torch.zeros(1,device="cpu"))
    optimizer=torch.optim.AdamW([p],lr=3e-4,weight_decay=1e-4,eps=1e-4)
    scheduler=torch.optim.lr_scheduler.OneCycleLR(optimizer,max_lr=3e-4,total_steps=19200)
    diffs=[]
    for step in range(1,19201):
        diffs.append(abs(optimizer.param_groups[0]["lr"]-analysis.rate_for_update(step)))
        optimizer.step()
        scheduler.step()
    assert max(diffs)<=1e-15
    return dict(torch=torch.__version__,steps=len(diffs),max_abs_lr_difference=max(diffs))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output",type=Path,required=True)
    ap.add_argument("--check-torch",action="store_true")
    args=ap.parse_args()
    fourier="backbone.pos_emb_interact.freqs.weight"
    enc="backbone.encoder.blocks.0.tfm_layer.self_attn.in_proj_weight"
    enc_bias="backbone.encoder.blocks.0.tfm_layer.self_attn.in_proj_bias"
    road="backbone.roadgraph.model.layers.0.self_attn.in_proj_weight"
    steps=[100,101,960,961,5760,5761,9559]
    tail=b'{"update":9559,'
    raw=(event(100,fourier,enc,enc_bias)+event(101,fourier)+event(960,road)+event(961,road)+
         event(5760,enc)+event(5761,enc)+event(9559,"unknown.weight")+tail)
    with TemporaryDirectory() as tmp:
        root=Path(tmp)
        report=run_cli(root,raw,"valid",expected_sha=hashlib.sha256(raw).hexdigest())
        assert report["first_zeroed_update"]==100 and report["record_count"]==len(steps)
        assert [row["update"] for row in report["zeroed_updates"]]==steps
        assert report["ignored_unterminated_tail_bytes"]==len(tail) and not report["count_matches_failure_stderr"]
        assert [b["zeroed_records"] for b in report["bins_100"][:2]]==[1,1]
        assert [b["zeroed_records"] for b in report["bins_960"][:2]]==[3,1]
        assert report["bins_960"][-1]["end"]==9559
        counts={row["module"]:row for row in report["module_frequency"]}
        assert counts["encoder.block_0"]["parameter_appearances"]==4
        assert counts["encoder.block_0"]["affected_steps"]==3
        assert counts["roadgraph"]["affected_steps"]==2 and counts["unclassified"]["affected_steps"]==1
        assert len(report["comparison_table"])==3 and report["comparison_table"][2]["reproduction"]=="NOT_REPRODUCED"
        assert report["zeroed_updates"][0]["diagnostic_samples_at_same_update"][0]["step"]==100
        assert abs(analysis.rate_for_update(1)-1.2e-5)<1e-16
        assert analysis.rate_for_update(5760)==3e-4
        assert analysis.rate_for_update(5761)<3e-4
        assert abs(analysis.rate_for_update(19200)-1.2e-9)<1e-20
        assert run_cli(root,b"","empty")["first_zeroed_update"] is None
        assert "zeroed-gradient event differs" in run_cli(root,event(100,road)*2,"duplicate",2)
        assert "zeroed-gradient event differs" in run_cli(root,event(9560,road),"after_failure",2)
        assert "SHA-256 differs" in run_cli(root,raw,"bad_sha",2,"0"*64)
        assert "REFUSED" in run_cli(root,raw+b"\n","bad_interior_record",2)
    check_torch=torch_lr_check() if args.check_torch else None
    payload=dict(status="PASS_LOCAL_ONLY",synthetic_records=len(steps),bad_cases_rejected=4,
                 torch_lr_oracle=check_torch,comparison_sources=report["sources"],
                 synthetic_module_counts=counts,synthetic_bins_100_first_two=report["bins_100"][:2],
                 synthetic_bins_960_first_two=report["bins_960"][:2],synthetic_input_steps=steps)
    with args.output.open("x",encoding="utf-8") as stream:
        json.dump(payload,stream,sort_keys=True,indent=2,allow_nan=False)
        stream.write("\n")
    print(json.dumps(dict(status=payload["status"],torch_lr_oracle=check_torch)))


if __name__=="__main__":
    main()

