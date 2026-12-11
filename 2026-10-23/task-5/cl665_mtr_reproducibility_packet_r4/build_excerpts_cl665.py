#!/usr/bin/env python3
"""CL665: print the source excerpts and machine scans for the MTR reproducibility consultation packet (r4).

Every excerpt line is read from the original file by this script (path relative to T5, 1-based line numbers,
lines split exactly as commit_gate.py splits them). Nothing is typed by hand. Read-only on every source.
Blocks F01.. are excerpts; M1..M4 are machine scans of the local UniTraj clone:
  M1 operator keyword scan of every .py/.cu/.cpp/.h file under unitraj/models/mtr
  M2 every atomicAdd line in the .cu files, with the kernel function it sits in
  M3 autograd Function subclasses, lines containing the token "deterministic", lines containing "dropout"
  M4 git HEAD of the two clones, blob comparison of unitraj/models/mtr, line diff of configs/method/MTR.yaml
usage: build_excerpts_cl665.py <out.md>      (refuses to overwrite an existing file)
"""
import difflib, hashlib, os, re, subprocess, sys

T5 = os.path.realpath(os.environ.get("T5_ROOT", os.path.expanduser("~/mnt/task-5")))
R = "cl649_three_model_tech_survey/repos/"
UT = R + "UniTraj/unitraj/"
MTR = UT + "models/mtr/"
ATT = MTR + "ops/attention/"
KNN = MTR + "ops/knn/"
END = 10 ** 9
RUL1403 = "cl86_training_gate_prep/RULINGS_2026-10-30_1403_entrypoint_rules.md"
PLAN = "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md"
CL417 = "cl612_cl417_measured_init_refit/"
HANDOFF = "cl656_third_model_line_handoff/HANDOFF_THIRD_MODEL_LINE_20261127.md"

SPEC = [
 ("F01", "owner ruling 2026-10-30 14:03, record title and items 1 and 2 (items 3 and 4 not excerpted)", RUL1403,
  [(1, 1), (5, 5), (7, 20)]),
 ("F02", "same record, the reviewer's annotation (marked in the record as not the owner's words), rows for items 1 and 2", RUL1403,
  [(35, 35), (37, 38)]),
 ("F03", "our training-entry code line, module entry_determinism.py (revision 11): how strict mode is switched on and read back",
  "cl117_port_entry/rev11/src/entry_determinism.py", [(2, 6), (48, 62)]),
 ("F04", "reviewer's dispatch of 2026-11-27 to a survey executor: paper sentence, owner's words, our practice, the one-sentence paraphrase",
  "cl649_three_model_tech_survey/DISPATCH_CL649_THREE_MODEL_TECH_SURVEY.md", [(9, 9), (11, 11), (15, 19)]),
 ("F05", "owner ruling 2026-10-30 13:57 (training configuration): lines on validation, checkpoints, sample order, seeds",
  "cl86_training_gate_prep/RULINGS_2026-10-30_1357_training_config.md", [(1, 1), (10, 11), (14, 15), (21, 21), (24, 24)]),
 ("F06", "Wayformer replication plan, second freeze-candidate draft: title, scope line, three rows of the table in its section 3",
  PLAN, [(1, 1), (3, 3), (297, 297), (301, 302), (308, 308), (318, 319)]),
 ("F07", "ruling record 2026-11-23 on CL417 (M_X v3 against v2)", CL417 + "RULING_CL417_INIT_MEASURED_REFIT.md",
  [(1, 1), (5, 5), (7, 7), (9, 12), (14, 14), (16, 16), (18, 22), (24, 24), (26, 26), (28, 35)]),
 ("F08", "addendum 01 to that record: the owner's confirmation of S1 to S6", CL417 + "RULING_CL417_INIT_MEASURED_REFIT_ADDENDUM_01.md",
  [(1, 1), (5, 5), (7, 12)]),
 ("F09", "our gate record of 2026-11-27 on the final v3-against-v2 comparison readout",
  "cl645_cl417_mx_v3_terminal/GATE_CL417_MX_V3_TERMINAL_AND_S1_FINAL_r2.md", [(1, 1), (7, 7), (9, 9), (25, 25), (38, 38), (40, 42)]),
 ("F10", "handoff of 2026-11-27 for the third-model line: the owner's words of 20:20, the required content of this packet, the five questions as set",
  HANDOFF, [(13, 13), (16, 16), (25, 31)]),
 ("F11", "supplement to that handoff: the owner's words of 20:29 on which model is trained on which dataset",
  "cl659_supplement_to_cl656/SUPPLEMENT_01_TO_CL656_HANDOFF.md", [(7, 7), (9, 9)]),
 ("F12", "MTR configuration in the local UniTraj clone (whole file)", UT + "configs/method/MTR.yaml", [(1, END)]),
 ("F13", "MTR.py: MotionTransformer.forward", MTR + "MTR.py", [(44, 59)]),
 ("F14", "MTR.py: encoder, local-attention path and the choice between local and global", MTR + "MTR.py",
  [(104, 104), (162, 211), (247, 255), (257, 262)]),
 ("F15", "MTR.py: decoder construction (cross-attention layers, MLP heads)", MTR + "MTR.py",
  [(286, 309), (318, 336), (340, 356), (390, 393), (395, 408)]),
 ("F16", "MTR.py: dynamic map collection and the decoder layer loop", MTR + "MTR.py", [(527, 568), (570, 650)]),
 ("F17", "MTR.py: decoder loss, dense-prediction loss (first lines), get_loss, final prediction, tail of decoder forward", MTR + "MTR.py",
  [(652, 667), (674, 693), (723, 725), (769, 779), (781, 797), (829, 845)]),
 ("F18", "MTR_utils.py: build_mlps and the polyline encoder", MTR + "MTR_utils.py", [(24, 99)]),
 ("F19", "motion_utils.py: batch_nms", MTR + "motion_utils.py", [(12, 12), (26, 60)]),
 ("F20", "loss_utils.py: nearest-mode selection in the GMM loss", MTR + "loss_utils.py", [(28, 40)]),
 ("F21", "transformer/multi_head_attention_local.py: constructor and forward (docstring omitted)",
  MTR + "transformer/multi_head_attention_local.py", [(44, 65), (152, 226)]),
 ("F22", "transformer/transformer_encoder_layer.py: attention choice and forward_post", MTR + "transformer/transformer_encoder_layer.py",
  [(38, 41), (59, 78)]),
 ("F23", "transformer/transformer_decoder_layer.py: attention choice and forward", MTR + "transformer/transformer_decoder_layer.py",
  [(26, 53), (102, 191), (208, 215)]),
 ("F24", "ops/attention/attention_utils_v2.py: the two autograd Functions (docstrings omitted)", ATT + "attention_utils_v2.py",
  [(5, 15), (19, 19), (29, 36), (50, 76), (78, 79), (88, 103), (106, 106), (109, 109), (119, 126), (140, 166), (168, 169), (178, 193), (196, 196)]),
 ("F25", "ops/attention/src/attention_func_v2.cpp: input checks and the two weight wrappers", ATT + "src/attention_func_v2.cpp",
  [(6, 18), (21, 25), (33, 58), (62, 66), (76, 105)]),
 ("F26", "ops/attention/src/attention_weight_computation_kernel_v2.cu: forward kernel, backward kernel, launch lines",
  ATT + "src/attention_weight_computation_kernel_v2.cu", [(10, 11), (15, 23), (32, 71), (88, 101), (137, 145), (148, 156), (167, 213), (232, 246), (282, 290)]),
 ("F27", "ops/attention/src/attention_value_computation_kernel_v2.cu: forward kernel, backward kernel, launch lines",
  ATT + "src/attention_value_computation_kernel_v2.cu", [(15, 23), (32, 73), (90, 103), (139, 147), (150, 158), (168, 216), (235, 248), (284, 292)]),
 ("F28", "ops/knn/knn_utils.py: the k-nearest-neighbour Functions", KNN + "knn_utils.py", [(7, 17), (20, 22), (55, 57), (68, 87)]),
 ("F29", "ops/knn/src/knn_gpu.cu: the mlogk kernel and its launcher", KNN + "src/knn_gpu.cu", [(11, 12), (60, 135), (163, 183)]),
 ("F30", "ops/knn/src/knn.cpp: the mlogk wrapper", KNN + "src/knn.cpp", [(28, 39)]),
 ("F31", "ops/attention/src/attention_value_computation_kernel.cu (v1): forward kernel", ATT + "src/attention_value_computation_kernel.cu",
  [(17, 23), (33, 62)]),
 ("F32", "ops/attention/src/attention_weight_computation_kernel.cu (v1): forward kernel", ATT + "src/attention_weight_computation_kernel.cu",
  [(17, 23), (33, 62)]),
 ("F33", "ops/attention/__init__.py (whole file)", ATT + "__init__.py", [(1, END)]),
 ("F34", "upstream UniTraj train.py (whole file)", UT + "train.py", [(1, END)]),
 ("F35", "UniTraj setup.py at the repository root (whole file)", R + "UniTraj/setup.py", [(1, END)]),
 ("F36", "run record of the CL417 M_X v3 run fetched from server 241: the torch entry (path and digest lines not excerpted)",
  "cl645_cl417_mx_v3_terminal/originals_3030/run_record.json", [(509, 509), (511, 511), (514, 514)]),
 ("F37", "text extracted with pdftotext from the Beyond Accuracy paper PDF kept in our refs folder: appendix A.1",
  "cl649_three_model_tech_survey/refs/ba_pdftotext_layout.txt", [(862, 868), (871, 879), (882, 887)]),
]


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def read_lines(p):  # the same split as commit_gate.py
    return open(p, "rb").read().decode("utf-8", "replace").replace("\r\n", "\n").split("\n")


out = []
n_lines = 0
for fid, title, rel, ranges in SPEC:
    p = os.path.join(T5, rel)
    L = read_lines(p)
    total = len(L) - (1 if L and L[-1] == "" else 0)
    out.append(f"\n**{fid} {title}**")
    out.append(f"source `T5/{rel}` sha256 {sha(p)[:16]} file_lines={total}")
    for a, b in ranges:
        assert a >= 1 and a <= total, (fid, a, total)
        for n in range(a, min(b, total) + 1):
            t = L[n - 1].rstrip()
            if t.strip():
                out.append(f"- L{n} | {t}")
                n_lines += 1

# ---- scans over the MTR model path ----
root = os.path.join(T5, MTR)
EXT = (".py", ".cu", ".cpp", ".h")
files = []
for d, _, fs in sorted(os.walk(root)):
    for f in sorted(fs):
        if f.endswith(EXT):
            files.append(os.path.join(d, f))
rel_ut = lambda p: os.path.relpath(p, os.path.join(T5, UT)).replace(os.sep, "/")

KW = re.compile(r"cumsum|scatter|index_add|index_put|\.gather\(|bincount|interpolate|grid_sample|\.topk\(|argsort|\.sort\(|kthvalue|median|"
                r"unique|repeat_interleave|embedding_bag|put_\(|masked_scatter|masked_fill|nonzero|\[[^\]]*mask[^\]]*\]|Upsample|max_pool|histc|"
                r"searchsorted|cdist|BatchNorm|nn\.GRU|nn\.LSTM|\.max\(dim|\.min\(dim|torch\.max\(|argmax|argmin|\[torch\.arange|cross_entropy|F\.pad")
out.append(f"\n**M1 operator keyword scan of every .py/.cu/.cpp/.h file under unitraj/models/mtr (machine-generated; code reading, nothing was run; "
           f"comment lines skipped; dropout and atomicAdd are counted in M3 and M2)**")
out.append("pattern: `" + KW.pattern + "`")
hits = 0
for p in files:
    for i, line in enumerate(read_lines(p), 1):
        if KW.search(line) and not line.strip().startswith(("#", "//")):
            hits += 1
            out.append(f"- {rel_ut(p)} L{i} | {line.strip()}")
out.append(f"- M1 total: files_scanned={len(files)} hit_lines={hits}")

out.append("\n**M2 every line containing atomicAdd in the .cu files under unitraj/models/mtr, with the kernel function it sits in (machine-generated)**")
FN = re.compile(r"__global__\s+void\s+(\w+)")
cu = [p for p in files if p.endswith(".cu")]
per_file = {}
for p in cu:
    cur = "(none)"
    per_file[rel_ut(p)] = 0
    for i, line in enumerate(read_lines(p), 1):
        m = FN.search(line)
        if m:
            cur = m.group(1)
        if "atomicAdd" in line and not line.strip().startswith("//"):
            per_file[rel_ut(p)] += 1
            out.append(f"- {rel_ut(p)} L{i} | in kernel {cur}")
for k in sorted(per_file):
    out.append(f"- M2 count: {k} atomicAdd_lines={per_file[k]}")

out.append("\n**M3 autograd Function subclasses; lines containing the token \"deterministic\" (any case); lines containing \"dropout\" (any case); same file set as M1 (machine-generated)**")
CLS = re.compile(r"^class\s+\w+\((?:torch\.autograd\.)?Function\)")
n_det = n_drop = 0
drop_files = set()
for p in files:
    for i, line in enumerate(read_lines(p), 1):
        if CLS.search(line):
            out.append(f"- {rel_ut(p)} L{i} | {line.strip()}")
        if re.search(r"deterministic", line, re.I):
            n_det += 1
            out.append(f"- {rel_ut(p)} L{i} | {line.strip()}")
        if re.search(r"dropout", line, re.I):
            n_drop += 1
            drop_files.add(rel_ut(p))
out.append(f"- M3 total: files_scanned={len(files)} lines_with_deterministic={n_det} lines_with_dropout={n_drop} in_files={len(drop_files)}")


def git(repo, *args):
    return subprocess.run(["git", "-C", os.path.join(T5, R, repo), *args], capture_output=True, text=True, check=True).stdout


def blobs(repo, sub):
    return {l.split("\t")[1]: l.split()[2] for l in git(repo, "ls-tree", "-r", "HEAD", sub).splitlines()}


out.append("\n**M4 the two local clones: git HEAD, blob ids under unitraj/models/mtr, and a line diff of unitraj/configs/method/MTR.yaml (machine-generated)**")
out.append(f"- UniTraj clone HEAD {git('UniTraj', 'rev-parse', 'HEAD').strip()}")
out.append(f"- Beyond Accuracy clone HEAD {git('beyond_accuracy', 'rev-parse', 'HEAD').strip()}")
a, b = blobs("UniTraj", "unitraj/models/mtr"), blobs("beyond_accuracy", "unitraj/models/mtr")
same = sum(1 for k in a if b.get(k) == a[k])
out.append(f"- models/mtr files: unitraj_clone={len(a)} beyond_accuracy_clone={len(b)} same_blob={same} "
           f"missing_in_beyond_accuracy={len(set(a) - set(b))} missing_in_unitraj={len(set(b) - set(a))} different_blob={sum(1 for k in a if k in b and b[k] != a[k])}")
ya = read_lines(os.path.join(T5, R, "UniTraj/unitraj/configs/method/MTR.yaml"))
yb = read_lines(os.path.join(T5, R, "beyond_accuracy/unitraj/configs/method/MTR.yaml"))
for line in difflib.unified_diff(ya, yb, "UniTraj/MTR.yaml", "beyond_accuracy/MTR.yaml", n=0, lineterm=""):
    if line.strip() and line.strip() not in ("-", "+"):
        out.append(f"- yaml diff | {line}")

dst = sys.argv[1]
with open(dst, "x", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print(f"excerpt_blocks={len(SPEC)} excerpt_lines={n_lines} m1_files={len(files)} m1_hits={hits} same_blob={same}/{len(a)} out_sha256={sha(dst)}")
