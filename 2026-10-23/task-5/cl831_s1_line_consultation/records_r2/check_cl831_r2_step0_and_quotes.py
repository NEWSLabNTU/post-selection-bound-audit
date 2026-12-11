#!/usr/bin/env python3
"""CL831 r2 step 0, quote and excerpt check. Read-only; prints observed against expected for every row.

A: digests of the r2 dispatch, r2 packet, r2 send script and the files the dispatch binds; receipts end in RESULT: PASS
   and record the received digests.
B: every file:line the r2 review cites contains the quoted text.
C: the section-3 code excerpts of the packet equal the kernel source once whitespace is removed (token stream check).
D: send_packet_cl831_r2.py differs from send_packet_cl831.py only in header, usage, PACKET, PIN and REVIEW lines.
usage: python check_cl831_r2_step0_and_quotes.py   (exit 1 if any row differs)
"""
import difflib, hashlib, re, sys
from pathlib import Path

T5 = Path(r"D:\Codex\2026-10-23\task-5")
HERE = T5 / "cl831_s1_line_consultation"
UT = T5 / r"cl649_three_model_tech_survey\repos\UniTraj\unitraj"
bad = 0


def row(name, observed, expected):
    global bad
    ok = observed == expected
    bad += not ok
    print(f"{'OK  ' if ok else 'DIFF'} {name}: observed {observed!r} expected {expected!r}")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


print("== A step 0")
DISP = HERE / "DISPATCH_CL831_PRESEND_REVIEW_AND_FABLE_CALL_r2.md"
PK = HERE / "CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD_r2.md"
SEND = HERE / "send_packet_cl831_r2.py"
SHAS = [
    (DISP, "3823ca8b51f89c8cc2199254bd030156ec2bb7abdb2693d983591d51fbbaa6c3"),
    (PK, "ed77390391844ea6c4fbef1e3b6134c018721edf86fb1526198d6a2cd8318c25"),
    (SEND, "aaccb0fe0dffe2fbbfc19f32603f6e4052b5ed18cebc70be538e5f8eaab0db37"),
    (T5 / r"cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md", "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"),
    (T5 / r"cl665_mtr_reproducibility_packet_r4\send_packet_cl665_r2.py", "a8c56803677dca721c8ff3bb2183384ab29a11593de3351c7432f42e31200674"),
    (HERE / "PRE_SEND_REVIEW_CL831.md", "5e3da9b4784ab31262d79eef467b12e7ee8a03a0f61542c27d8e8b756b2a31bd"),
    (HERE / "DISPATCH_CL831_PRESEND_REVIEW_AND_FABLE_CALL.md", "fc589e2c83e42bc5caaf38f3f5b283ed95ae000c7c12e34dd5fb09ccc80fd597"),
    (HERE / "send_packet_cl831.py", "8183648c8aad4eb2fe8fbf99af72107706413d87d8447637ec6d902d47ea6c9c"),
    (HERE / "CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD.md", "96c2f5657c56c4c9d14693c5c4a9519f2552f04b1c923ece30e19c91eafd5441"),
    (T5 / r"cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md", "817b12b48eae0f3a8e67216b0c354189c57f58da7bd71abbe4f2624f77630de4"),
]
for p, want in SHAS:
    row(f"sha256 {p.name}", sha(p), want)
for receipt, digest in [("CLAIMS_DISPATCH_CL831_PRESEND_REVIEW_AND_FABLE_CALL_r2.txt", SHAS[0][1]),
                        ("CLAIMS_CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD_r2.txt", SHAS[1][1])]:
    lines = (HERE / receipt).read_text(encoding="utf-8").splitlines()
    row(f"{receipt} last line", lines[-1].strip(), "RESULT: PASS")
    row(f"{receipt} digest after fill", lines[1].split(":", 1)[1].strip(), digest)

print("== B quotes")
D829 = T5 / r"cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md"
D824 = T5 / r"cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md"
WK = UT / r"models\mtr\ops\attention\src\attention_weight_computation_kernel_v2.cu"
VK = UT / r"models\mtr\ops\attention\src\attention_value_computation_kernel_v2.cu"
MTR = UT / r"models\mtr\MTR.py"
YAML = UT / r"configs\method\MTR.yaml"
MHA = UT / r"models\mtr\transformer\multi_head_attention_local.py"
QUOTES = [
    (PK, 5, "It replaces the first version [C01], which failed its pre-send review [C02]."),
    (PK, 9, "Everything you need is meant to be in this text."),
    (PK, 10, "If you cannot read files, cite sections of this packet."),
    (PK, 21, "the forward kernels stay the original ones"),
    (PK, 26, "The owner delegated the determinism acceptance requirements to the reviewer session [C05]."),
    (PK, 29, "Testing the reference's correctness with both the reference and the baseline computed in float64"),
    (PK, 31, "a single-precision S1 failure stops the work; the line is not relaxed [C08]."),
    (PK, 33, "nuPlan trains on a whole NVIDIA A100-PCIE-40GB (not MIG); WOMD trains on an NVIDIA RTX 4090 [C09]."),
    (PK, 34, "strict deterministic algorithms on, cuDNN benchmark off"),
    (PK, 35, "The two operators are hand-written CUDA kernels doing plain float32 multiply-adds (section 3)"),
    (PK, 40, "up to 32 agents plus up to 768 map polylines"),
    (PK, 54, "Decoder: each query lists a key at most once, so a key's element has at most 64 terms."),
    (PK, 55, "up to the number of tokens in that scene"),
    (PK, 110, "Each candidate is applied to each of the four gradient outputs, on each card type."),
    (PK, 125, "The original kernel's ratio is reported beside it."),
    (PK, 128, "A correct reference may fail the line because its summation order differs from the original kernel's."),
    (PK, 141, "Which of these faults would the float64 correctness test of section 1 catch, and which would the single-precision line have to catch?"),
    (D829, 24, "768 条折线，对象上限 32，微批 64 × 梯度累积 4"),
    (D829, 24, "精度 `32-true`、matmul `medium`"),
    (D829, 50, "142 的 GPU 1 整卡 A100（非 MIG）"),
    (D829, 84, "参考实现与基准都用双精度算，只报是否一致"),
    (D824, 12, "确定性验收的要求与是否这样排由本会话定"),
    (WK, 197, "float gradient = grad_out[index * nhead + head_idx];"),
    (WK, 201, "gradient * key_features[i]);"),
    (VK, 59, "cur_key_idx += key_start_idx;"),
    (VK, 60, "shared_value_indices[i] = cur_key_idx;"),
    (MTR, 540, "base_map_idxs = base_map_idxs[:, None, :].repeat(1, num_query,"),
    (MTR, 566, "sorted_idxs[~duplicate_mask] = -1"),
    (YAML, 15, "D_MODEL: 256"),
    (YAML, 28, "MAP_D_MODEL: 256"),
    (MHA, 207, "attn_output_weights.masked_fill_(used_attn_mask, float(\"-inf\"))"),
    (SEND, 82, "body = {\"model\": MODEL, \"max_tokens\": MAX_TOKENS, \"messages\": [{\"role\": \"user\", \"content\": raw.decode(\"utf-8\")}]}"),
]
for p, n, text in QUOTES:
    line = p.read_text(encoding="utf-8").splitlines()[n - 1]
    row(f"{p.name}:{n} contains", text in line, True)
row("packet mentions PCIE only on line 33",
    [i + 1 for i, l in enumerate(PK.read_text(encoding="utf-8").splitlines()) if "PCIE" in l], [33])
row("CL829 r2 text mentions PCIE", "PCIE" in D829.read_text(encoding="utf-8"), False)

print("== C excerpts")


def squash(s):
    return re.sub(r"\s+", "", s)


pk_lines = PK.read_text(encoding="utf-8").splitlines()
wk_src = squash("\n".join(WK.read_text(encoding="utf-8").splitlines()[185:205]))
vk_src = squash("\n".join(VK.read_text(encoding="utf-8").splitlines()[200:210]))
row("weight excerpt (packet 78-90) == kernel 186-206", squash("\n".join(pk_lines[77:90])), wk_src[:len(squash(chr(10).join(pk_lines[77:90])))])
row("value excerpt (packet 96-103) == kernel 201-210", squash("\n".join(pk_lines[95:103])), vk_src[:len(squash(chr(10).join(pk_lines[95:103])))])

print("== D script derivation")
old = (HERE / "send_packet_cl831.py").read_text(encoding="utf-8").splitlines()
new = SEND.read_text(encoding="utf-8").splitlines()
changed = [l for l in difflib.unified_diff(old, new, lineterm="", n=0) if l[:1] in "+-" and not l.startswith(("+++", "---"))]
for l in changed:
    print("   diff", l)
kinds = ("PACKET =", "PIN =", "REVIEW =", "usage:", "and script names and this header")
row("changed lines outside header/usage/PACKET/PIN/REVIEW", [l for l in changed if not any(k in l for k in kinds)], [])
row("changed line count", len(changed), 10)

print(f"ROWS_DIFFERENT={bad}")
sys.exit(1 if bad else 0)
