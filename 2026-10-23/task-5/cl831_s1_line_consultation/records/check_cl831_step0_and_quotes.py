#!/usr/bin/env python3
"""CL831 step 0 and quote check. Read-only; prints observed against expected for every row.

Part A: digests of the dispatch, packet, send script and the two files the dispatch binds by sha; the receipts beside the
dispatch and the packet end in RESULT: PASS and record the received digests.
Part B: every file:line the pre-send review cites contains the quoted text.
Part C: the send script differs from send_packet_cl665_r2.py only in lines naming the packet, pin, review, script or header.
usage: python check_cl831_step0_and_quotes.py   (exit 1 if any row differs)
"""
import difflib, hashlib, sys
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
SHAS = [
    (HERE / "DISPATCH_CL831_PRESEND_REVIEW_AND_FABLE_CALL.md", "fc589e2c83e42bc5caaf38f3f5b283ed95ae000c7c12e34dd5fb09ccc80fd597"),
    (HERE / "CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD.md", "96c2f5657c56c4c9d14693c5c4a9519f2552f04b1c923ece30e19c91eafd5441"),
    (HERE / "send_packet_cl831.py", "8183648c8aad4eb2fe8fbf99af72107706413d87d8447637ec6d902d47ea6c9c"),
    (T5 / r"cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md", "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"),
    (T5 / r"cl665_mtr_reproducibility_packet_r4\send_packet_cl665_r2.py", "a8c56803677dca721c8ff3bb2183384ab29a11593de3351c7432f42e31200674"),
    (T5 / r"cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md", "817b12b48eae0f3a8e67216b0c354189c57f58da7bd71abbe4f2624f77630de4"),
    (T5 / r"cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md", "2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd"),
    (T5 / r"cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md", "499bdc0515d07922206719ae98b7fc9ddd2a4acf32831b0d3f3b5c01f2071d46"),
    (UT / r"models\mtr\ops\attention\attention_utils_v2.py", "e61e23b38f3d92f44fe42fdda49ab63b4fc47e1cbb55a47dda4602e61a56cc12"),
]
for p, want in SHAS:
    row(f"sha256 {p.name}", sha(p), want)
for receipt, digest in [("CLAIMS_DISPATCH_CL831_PRESEND_REVIEW_AND_FABLE_CALL.txt", SHAS[0][1]),
                        ("CLAIMS_CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD.txt", SHAS[1][1])]:
    lines = (HERE / receipt).read_text(encoding="utf-8").splitlines()
    row(f"{receipt} last line", lines[-1].strip(), "RESULT: PASS")
    row(f"{receipt} digest after fill", lines[1].split(":", 1)[1].strip(), digest)

print("== B quotes")
PK = HERE / "CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD.md"
DEV = SHAS[5][0]
D829 = SHAS[6][0]
D824 = SHAS[7][0]
WK = UT / r"models\mtr\ops\attention\src\attention_weight_computation_kernel_v2.cu"
VK = UT / r"models\mtr\ops\attention\src\attention_value_computation_kernel_v2.cu"
MTR = UT / r"models\mtr\MTR.py"
YAML = UT / r"configs\method\MTR.yaml"
MHA = UT / r"models\mtr\transformer\multi_head_attention_local.py"
DEC = UT / r"models\mtr\transformer\transformer_decoder_layer.py"
SEND = HERE / "send_packet_cl831.py"
QUOTES = [
    (PK, 5, "Read the sources listed at the end; quote file:line for any fact you use."),
    (PK, 12, "the forward output must be bit-identical with the reference swapped in"),
    (PK, 14, "This is a reviewer decision, not an owner ruling."),
    (PK, 18, "index_pair [Q, L] with -1 for absent"),
    (PK, 27, "it can be in the hundreds or more (not measured)"),
    (PK, 28, "Precision: float32 throughout, matmul precision \"medium\"; formal micro-batch 64 [C02]."),
    (PK, 32, "(R to be fixed, e.g. 10)"),
    (PK, 34, "tau to be fixed."),
    (PK, 36, "a correct reference may fail the line merely because its summation order differs"),
    (DEV, 35, "前向核不动，换上之后前向输出逐位不变"),
    (D824, 12, "确定性验收的要求与是否这样排由本会话定 [C02]"),
    (D824, 29, "卡型指 GPU 型号加分区方式"),
    (D829, 27, "所以 MTR 的正式配置开严格确定性模式，`benchmark` 为假"),
    (D829, 49, "WOMD：118 的 RTX 4090"),
    (D829, 50, "nuPlan：**142 的 GPU 1 整卡 A100（非 MIG）**"),
    (D829, 76, "每个卡型各做一套"),
    (D829, 84, "可以做参考实现的正确性测试，但参考实现与基准都用双精度算，只报是否一致"),
    (D829, 86, "不过就停下报告，不放宽"),
    (WK, 58, "key_start_idx += key_batch_cnt[i];"),
    (WK, 60, "key_start_idx += index_pair[index];"),
    (WK, 200, "shared_grad_query_features + i,"),
    (WK, 203, "grad_key_features + i,"),
    (VK, 43, "key_start_idx += key_batch_cnt[i];"),
    (VK, 201, "float gradient = grad_out[query_idx * nhead * hdim + head_idx * hdim + hdim_idx];"),
    (VK, 205, "shared_grad_attn_weight + i,"),
    (MTR, 185, "batch_cnt = batch_offsets[1:] - batch_offsets[:-1]"),
    (MTR, 505, "key_batch_cnt = num_kv * torch.ones(batch_size).int().to(kv_feature.device)"),
    (MTR, 540, "base_map_idxs = base_map_idxs[:, None, :].repeat(1, num_query,"),
    (MTR, 566, "sorted_idxs[~duplicate_mask] = -1"),
    (YAML, 15, "D_MODEL: 256"),
    (YAML, 17, "NUM_ATTN_HEAD: 8"),
    (YAML, 28, "MAP_D_MODEL: 256"),
    (YAML, 30, "NUM_BASE_MAP_POLYLINES: 256"),
    (YAML, 31, "NUM_WAYPOINT_MAP_POLYLINES: 128"),
    (MHA, 58, "self.head_dim = embed_dim // num_heads"),
    (MHA, 207, "attn_output_weights.masked_fill_(used_attn_mask, float(\"-inf\"))"),
    (MHA, 209, "attn_output_weights = F.dropout(attn_output_weights, p=self.dropout, training=self.training)"),
    (DEC, 50, "self.cross_attn = MultiheadAttentionLocal(d_model * 2, nhead, dropout=dropout, vdim=d_model,"),
    (SEND, 82, "body = {\"model\": MODEL, \"max_tokens\": MAX_TOKENS, \"messages\": [{\"role\": \"user\", \"content\": raw.decode(\"utf-8\")}]}"),
]
for p, n, text in QUOTES:
    line = p.read_text(encoding="utf-8").splitlines()[n - 1]
    row(f"{p.name}:{n} contains", text in line, True)

print("== C script derivation")
old = (T5 / r"cl665_mtr_reproducibility_packet_r4\send_packet_cl665_r2.py").read_text(encoding="utf-8").splitlines()
new = SEND.read_text(encoding="utf-8").splitlines()
changed = [l for l in difflib.unified_diff(old, new, lineterm="", n=0) if l[:1] in "+-" and not l.startswith(("+++", "---"))]
for l in changed:
    print("   diff", l)
kinds = ("PACKET", "PIN", "REVIEW", "usage", '"""', "CL831", "CL665", "Derived", "send_packet_cl665", "MTR")
outside = [l for l in changed if not any(k in l for k in kinds)]
row("changed lines outside packet/pin/review/name/header", outside, [])
body_old = [l for l in old if "body = {" in l]
body_new = [l for l in new if "body = {" in l]
row("request body line unchanged", body_new, body_old)
for key in ("MODEL =", "MAX_TOKENS =", "CAP_USD ="):
    row(f"{key} line unchanged", [l for l in new if l.startswith(key)], [l for l in old if l.startswith(key)])

print(f"ROWS_DIFFERENT={bad}")
sys.exit(1 if bad else 0)
