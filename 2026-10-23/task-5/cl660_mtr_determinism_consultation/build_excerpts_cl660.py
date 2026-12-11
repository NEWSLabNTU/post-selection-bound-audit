#!/usr/bin/env python3
"""CL660: print source excerpts for the MTR-determinism consultation packet. Every excerpt is read from the
original file by this script (path relative to T5, line numbers 1-based). Also: a keyword scan of the MTR
model path for operators, and a file-set digest comparison of models/mtr between two repositories.
Read-only. usage: build_excerpts_cl660.py <out.md>"""
import hashlib, os, re, subprocess, sys
T5 = os.path.expanduser("~/mnt/task-5")
R = "cl649_three_model_tech_survey/repos/"
UT = R + "UniTraj/unitraj/"
SPEC = [
 ("F01 owner ruling 2026-10-30 14:03 (verbatim, item 1)", "cl86_training_gate_prep/RULINGS_2026-10-30_1403_entrypoint_rules.md", [(9, 9)]),
 ("F02 our training entry (AutoBot line): how strict mode is enforced", "cl117_port_entry/rev11/src/entry_determinism.py", [(49, 51), (59, 61)]),
 ("F03 Wayformer replication plan v1.0: numeric gates, training budget, double launch", "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md", [(3, 3), (318, 319), (365, 365)]),
 ("F04 MTR config in the UniTraj commit we use", UT + "configs/method/MTR.yaml", [(7, 7), (18, 19), (41, 43), (51, 51), (55, 55)]),
 ("F05 local attention uses the v2 CUDA op by default", UT + "models/mtr/transformer/multi_head_attention_local.py", [(50, 50)]),
 ("F06 v2 attention-weight kernel: forward write and backward accumulation", UT + "models/mtr/ops/attention/src/attention_weight_computation_kernel_v2.cu", [(70, 70), (197, 205)]),
 ("F07 v2 attention-value kernel: forward sum and backward accumulation", UT + "models/mtr/ops/attention/src/attention_value_computation_kernel_v2.cu", [(66, 72), (201, 210)]),
 ("F08 upstream UniTraj train.py (seed, loader, strategy, precision, checkpoint monitor)", UT + "train.py", [(4, 4), (18, 18), (32, 36), (42, 44), (58, 58)]),
 ("F09 torch version recorded by our AutoBot run on server 241 (server 142 not read)", "cl645_cl417_mx_v3_terminal/originals_3030/run_record.json", [(511, 511)]),
 ("F10 owner ruling 2026-11-23 on CL417 (v3 vs v2 checkpoint comparison) and the registered sequence", "cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT.md", [(10, 10), (24, 24), (30, 31), (34, 34)]),
 ("F11 owner ruling 2026-10-30 13:57 on sample order under distributed strategies", "cl86_training_gate_prep/RULINGS_2026-10-30_1357_training_config.md", [(21, 21)]),
 ("F12 our practice as given to the survey executor (roster, actions, metric, determinism requirement)", "cl649_three_model_tech_survey/DISPATCH_CL649_THREE_MODEL_TECH_SURVEY.md", [(15, 19)]),
 ("F13 owner 2026-11-27 20:20 (server, epochs) and 20:29 (which models on which dataset)", "cl656_third_model_line_handoff/HANDOFF_THIRD_MODEL_LINE_20261127.md", [(16, 16)]),
 ("F13b", "cl659_supplement_to_cl656/SUPPLEMENT_01_TO_CL656_HANDOFF.md", [(9, 9)]),
 ("F14 exposure retraining for MTR: recorded as undecided", "cl656_third_model_line_handoff/HANDOFF_THIRD_MODEL_LINE_20261127.md", [(25, 25)]),
 ("F15 MTR forward: token filtering, KNN, write-back, valid mask, eval output", UT + "models/mtr/MTR.py", [(52, 55), (179, 179), (187, 189), (208, 208), (240, 240), (783, 783)]),
 ("F16 MTR polyline encoder MLP uses BatchNorm; pooling", UT + "models/mtr/MTR_utils.py", [(36, 36), (93, 93)]),
]
out = []
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
for title, rel, ranges in SPEC:
    p = os.path.join(T5, rel); L = open(p, encoding="utf-8", errors="replace").read().splitlines()
    out.append(f"\n**{title}**\nsource `T5/{rel}` sha256 {sha(p)[:16]}")
    for a, b in ranges:
        for n in range(a, b + 1):
            out.append(f"- L{n} | {L[n-1].strip()[:900]}")
# keyword scan
KW = re.compile(r"cumsum|scatter|index_add|index_put|\.gather\(|bincount|interpolate|grid_sample|\.topk\(|argsort|\.sort\(|kthvalue|median|unique|repeat_interleave|embedding_bag|put_\(|masked_scatter|nonzero|\[[^\]]*mask[^\]]*\]\s*=[^=]|Upsample|max_pool|histc|searchsorted|cdist|BatchNorm|Dropout|dropout|nn\.GRU|nn\.LSTM|atomicAdd|\.max\(dim|torch\.max\(")
root = os.path.join(T5, UT, "models", "mtr"); hits = 0; files = 0
out.append("\n**F17 keyword scan of every .py/.cu/.cpp file under models/mtr (machine-generated; code reading only, nothing was run)**\npattern: `" + KW.pattern + "`")
for d, _, fs in sorted(os.walk(root)):
    for f in sorted(fs):
        if not f.endswith((".py", ".cu", ".cpp", ".h")): continue
        files += 1; rel = os.path.relpath(os.path.join(d, f), os.path.join(T5, UT))
        for i, line in enumerate(open(os.path.join(d, f), encoding="utf-8", errors="replace").read().splitlines(), 1):
            if KW.search(line) and not line.strip().startswith(("#", "//")):
                hits += 1; out.append(f"- {rel} L{i} | {line.strip()[:160]}")
out.append(f"- scan total: files={files} hits={hits}")
# models/mtr identity UniTraj vs Beyond Accuracy repo (git blobs at HEAD)
def blobs(repo, sub):
    o = subprocess.run(["git", "-C", os.path.join(T5, R, repo), "ls-tree", "-r", "HEAD", sub], capture_output=True, text=True).stdout
    return {l.split("\t")[1]: l.split()[2] for l in o.splitlines()}
a, b = blobs("UniTraj", "unitraj/models/mtr"), blobs("beyond_accuracy", "unitraj/models/mtr")
same = sum(1 for k in a if b.get(k) == a[k])
out.append(f"\n**F18 models/mtr in our UniTraj commit vs the Beyond Accuracy repository (git blob ids at each HEAD)**\n- files ours={len(a)} theirs={len(b)} identical_blobs={same} only_ours={len(set(a)-set(b))} only_theirs={len(set(b)-set(a))} differing={sum(1 for k in a if k in b and b[k]!=a[k])}")
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("excerpt blocks", len(SPEC), "scan files", files, "hits", hits, "mtr identical", same, "of", len(a))
