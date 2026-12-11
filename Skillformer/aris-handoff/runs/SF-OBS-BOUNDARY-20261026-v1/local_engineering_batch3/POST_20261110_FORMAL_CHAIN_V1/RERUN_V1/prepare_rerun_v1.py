# -*- coding: utf-8 -*-
"""Prepare one rerun's bindings (design RERUN_CHAIN_DESIGN_V10_1.md §2, §3.1, §5.1; chain v24).

From the original batch's launch plan (pinned by SHA in common v24) and an amended_state_v1 output saying
NEXT_ATTEMPT(R, k), it writes into a new folder `BINDINGS_<entry>/`:
- task/: request_R.json, policy_R.json, task_spec.json, changed from the original only in the allowed fields
  (cap 57,600 s, attempt ID, output path, bundle-root path prefix, request SHA, the given expiry);
- MANIFEST.json (run, k, amended_state pin, ledger view SHA, W, action seconds);
- LAUNCH_FINAL.json, READBACK_R1..R3_FINAL.json and, with --with-upload, UPLOAD_FINAL.json (READY plans);
- the request documents and APPROVAL_REQUEST_DRAFT.md (every plan SHA, the manifest SHA, the scopes word for word,
  limits, storage and the read-only steps per invocation); after the per-action review, `finalize` writes
  APPROVAL_REQUEST_TEXT.md, the exact message to send the user, adding the review request and response SHAs and the
  reply token derived from the whole body (code review round 2, item 3).
Every plan is then validated by common v24 itself (task_config / validate_plan). No server action, no policy write.
Amendment v5.2 (RERUN_BATCH_APPROVAL_DESIGN_V1): one approval for the ordered first extra attempts.
- `batch-spec`: from the first NEXT_ATTEMPT output, W, the authorization expiry and a batch folder that already holds
  the user's window confirmation and the coexistence records, writes RERUN_BATCH_SPEC.json (common v24
  check_batch_spec validates it);
- `batch-item`: the bindings of one item, exactly as for a single attempt, with W, expiry and upload taken from the
  spec (refused unless the output is NEXT_ATTEMPT of an item), and the batch's window and coexistence records copied;
- `batch-draft` / `batch-finalize`: the batch request (spec SHA, every item, W, expiry, window, first plans, scopes),
  then, after the review, the exact text with the body-bound token;
- `member`: once the user's batch approval record exists, an item's RERUN_APPROVAL.json as a member record.
usage: python -I -B prepare_rerun_v1.py finalize <bindings> <review dir>
       python -I -B prepare_rerun_v1.py <amended_state.json> <W_hours> <auth_expires_iso_server> [--with-upload]
       [--out=<dry-run folder>]
       python -I -B prepare_rerun_v1.py batch-spec <amended_state.json> <W_hours> <auth_expires_iso_server> <batch dir>
       [--with-upload]
       python -I -B prepare_rerun_v1.py batch-item <spec.json> <amended_state.json> [--out=<dry-run folder>]
       python -I -B prepare_rerun_v1.py batch-draft <spec.json> <item 1 bindings>
       python -I -B prepare_rerun_v1.py batch-finalize <batch dir> <review dir>
       python -I -B prepare_rerun_v1.py member <bindings> <batch approval.json>
"""
from __future__ import annotations

import copy
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v24 as c  # noqa: E402
import coexistence_evidence_v2 as coexist  # noqa: E402
from a4_action_wire_v3 import canonical, digest, new_file, require  # noqa: E402

READBACK_LIMITS = {"action_seconds": 1800, "gate_overhead_seconds": 60, "output_bytes": None,
                   "return_bytes": c.BATCH_WIRE_CAP}


def pin(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": digest(path.read_bytes())}


def save(path, value):
    raw = canonical(value) if not isinstance(value, bytes) else value
    new_file(path, raw)
    return pin(path)


def controls(task_dir, identity, auth_expires, bundle_root):
    launch, _ = c.original()
    op = launch["payload"]
    run = identity["run_id"]
    old_root = op["bundle"]["root"]
    req = copy.deepcopy(c.json_pin(op["files"]["request_%s.json" % run]))
    req["limits"]["seconds"] = c.RERUN_SECONDS
    req.update(attempt_id=identity["attempt_id"], output_dir=identity["output_dir"])
    for item in req["model_sources"].values():
        item["path"] = c.rebase(item["path"], old_root, bundle_root)
    req_pin = save(task_dir / ("request_%s.json" % run), req)
    pol = copy.deepcopy(c.json_pin(op["files"]["policy_%s.json" % run]))
    auth = pol["calibration_pilot"]
    auth["limits"] = dict(auth["limits"], seconds=c.RERUN_SECONDS)
    auth.update(request_sha256=req_pin["sha256"], expires_at=auth_expires)
    pol_pin = save(task_dir / ("policy_%s.json" % run), pol)
    spec = copy.deepcopy(c.json_pin(op["files"]["task_spec.json"]))
    spec.update(schema=c.SPEC_SCHEMA, stage=c.STAGE, batch_output_dir=c.path_for(identity["task_root"], "batch"),
                max_parallel=1, module_root=bundle_root,
                runs=[{"run_id": run, "policy": {"path": identity["policy"], "sha256": pol_pin["sha256"]},
                       "request": {"path": identity["request"], "sha256": req_pin["sha256"]},
                       "output_dir": identity["output_dir"]}],
                run_heads={run: spec["run_heads"][run]},
                plan={"path": c.rebase(spec["plan"]["path"], old_root, bundle_root), "sha256": spec["plan"]["sha256"]},
                shared={k: {"path": c.rebase(v["path"], old_root, bundle_root), "sha256": v["sha256"]}
                        for k, v in spec["shared"].items()})
    spec_pin = save(task_dir / "task_spec.json", spec)
    return {"task_spec.json": spec_pin, "policy_%s.json" % run: pol_pin, "request_%s.json" % run: req_pin}


def bundle_files():
    _, upload = c.original()
    files = dict(upload["payload"]["files"])
    for old, new in c.REPLACED.items():
        del files[old]
        files[new] = pin(c.HERE / new)
    return files


def plan(entry, action, root, limits, payload):
    return {"schema": c.PLAN_SCHEMA, "contract_id": c.CONTRACT, "status": "READY_FOR_SEPARATE_USER_APPROVAL",
            "entry": entry, "action": action, "remote_root": root, "chain_sha256": c.chain_pins(), "limits": limits,
            "payload": payload}


def main(argv):
    state_path, w_hours, auth_expires = argv[0], float(argv[1]), argv[2]
    with_upload = "--with-upload" in argv[3:]
    out_arg = next((a.split("=", 1)[1] for a in argv[3:] if a.startswith("--out=")), None)  # dry runs only
    state = json.loads(Path(state_path).read_bytes())
    require(state.get("outcome") == "NEXT_ATTEMPT", "amended_state does not say NEXT_ATTEMPT")
    identity = c.rerun_identity(state["run_id"], state["k"], c.WORK)
    w_seconds = int(round(w_hours * 3600))
    require(c.W_MIN <= w_seconds <= c.W_MAX, "W outside [4 h, 24 h]")
    out = Path(out_arg) if out_arg else c.HERE / ("BINDINGS_%s" % identity["entry"])
    out.mkdir(exist_ok=False)
    (out / "task").mkdir()
    state_copy = save(out / "AMENDED_STATE.json", state)  # canonical copy of the output; the manifest pins it
    bundle_root = c.path_for(c.WORK, c.BUNDLE)
    files = controls(out / "task", identity, auth_expires, bundle_root)
    action_seconds = c.RERUN_SECONDS + c.GUARD_MARGIN + w_seconds
    manifest = {"schema": c.MANIFEST_SCHEMA, "stage": c.STAGE, "run_id": identity["run_id"], "k": identity["k"],
                "entry": identity["entry"], "amended_state": state_copy, "view_sha256": state["view_sha256"],
                "W_seconds": w_seconds, "action_seconds": action_seconds}
    manifest_pin = save(out / "MANIFEST.json", manifest)
    launch, _ = c.original()
    bfiles = bundle_files()
    launch_plan = plan(identity["entry"], "task-launch", identity["task_root"],
                       {"action_seconds": action_seconds, "gate_overhead_seconds": c.GATE_OVERHEAD_SECONDS,
                        "output_bytes": c.batch_output_bytes(), "return_bytes": launch["limits"]["return_bytes"]},
                       {"stage": c.STAGE, "bundle": {"entry": c.BUNDLE, "root": bundle_root, "files": bfiles},
                        "role_stores": launch["payload"]["role_stores"], "codec_task": launch["payload"]["codec_task"],
                        "files": files, "manifest": manifest_pin})
    c.validate_plan(launch_plan)
    shas = {}
    launch_pin = save(out / "LAUNCH_FINAL.json", launch_plan)
    shas["launch"] = launch_pin["sha256"]
    for i, name in enumerate(identity["readbacks"], 1):
        rb = plan(name, "task-readback", identity["task_root"], dict(READBACK_LIMITS),
                  {"target_plan": launch_pin, "target_entry": identity["entry"],
                   "target_plan_sha256": launch_pin["sha256"], "legacy": False, "proc_scope": c.PROC_SCOPE})
        c.validate_plan(rb)
        shas["readback%d" % i] = save(out / ("READBACK_R%d_FINAL.json" % i), rb)["sha256"]
    if with_upload:
        _, upload = c.original()
        up = plan(c.BUNDLE, "upload", bundle_root, dict(upload["limits"]), {"kind": "a4_bundle", "files": bfiles})
        c.validate_plan(up)
        shas["upload"] = save(out / "UPLOAD_FINAL.json", up)["sha256"]
    for name, key in (("UPLOAD", "upload"), ("LAUNCH", "launch"), ("READBACK_R1", "readback1"),
                      ("READBACK_R2", "readback2"), ("READBACK_R3", "readback3")):
        if key in shas:
            save(out / ("%s_REQUEST.md" % name), ("Rerun action %s of %s: plan SHA %s. Approval per "
                                                  "APPROVAL_REQUEST_TEXT.md.\n" % (name, identity["entry"], shas[key])).encode())
    text = approval_body(identity, manifest_pin["sha256"], shas, w_seconds, c.rerun_storage_scope(c.batch_output_bytes()))
    save(out / "APPROVAL_REQUEST_DRAFT.md", text.encode("utf-8"))  # finalized after the per-action review
    print(json.dumps({"bindings": str(out), "plans": shas, "manifest": manifest_pin["sha256"]}, indent=1))
    return 0


def approval_body(identity, manifest_sha, shas, w_seconds, storage):
    """The user-facing body before the review: every plan SHA, the manifest, window, limits, scopes and storage."""
    plans = "\n".join("- %s: `%s`" % (k, v) for k, v in sorted(shas.items()))
    return ("# 重跑批准请求：%s（第 %d 次预留）\n\n"
            "请批准以下动作（时限修订 v5 第一节第 3 条：每次额外尝试单独批准）：\n\n%s\n\n"
            "manifest SHA：`%s`。窗口：GPU 等待余量 %.1f h，16 h 上限，动作上限 %d s。\n\n"
            "每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；写入范围：新 bundle 根目录（仅首次上传）和任务根目录 `%s`。\n\n"
            "范围（逐字）：\n- %s\n- %s\n- %s\n- %s\n- %s\n- %s\n\n"
            "安静期问题（窗口确认单独回复）：%s" % (
                identity["run_id"], identity["k"], plans, manifest_sha, w_seconds / 3600,
                c.RERUN_SECONDS + c.GUARD_MARGIN + w_seconds, identity["task_root"], c.SIGNAL_SCOPE, c.UNKNOWN_SCOPE,
                c.PROC_SCOPE, c.RERUN_EVIDENCE_SCOPE, c.MONITOR_SCOPE, storage, coexist.WINDOW_QUESTION))


def finalize(bindings, review_dir):
    """Round 2 item 3: after the per-action review, the request body also names the review request record and the
    review response by SHA; the reply token is derived from this whole body (common v24 approval_token), so a changed
    plan, scope, limit or review changes the reply the user must give. Writes APPROVAL_REQUEST_TEXT.md once."""
    bindings, review_dir = Path(bindings), Path(review_dir)
    draft = (bindings / "APPROVAL_REQUEST_DRAFT.md").read_text(encoding="utf-8")
    request, response = pin(review_dir / "REQUEST_RECORD.json"), pin(review_dir / "RESPONSE_TEXT.md")
    require(c.review_passes((review_dir / "RESPONSE_TEXT.md").read_bytes()), "the review is not a strict PASS")
    body = draft + "\n\n审查：请求记录 `%s`；审查回复 `%s`（VERDICT: PASS）。" % (request["sha256"], response["sha256"])
    text = (body + c.APPROVAL_MARKER + "仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`%s`。"
            "任何其他回复都视为不批准。\n" % c.approval_token(body))
    c.approval_body(text)
    save(bindings / "APPROVAL_REQUEST_TEXT.md", text.encode("utf-8"))
    print(json.dumps({"request_text": str(bindings / "APPROVAL_REQUEST_TEXT.md"), "token": c.approval_token(body),
                      "review_request": request, "review_response": response}, ensure_ascii=False, indent=1))
    return 0


# ------------------------------------------------------------------------------------- amendment v5.2 batch
BATCH_SPEC = "RERUN_BATCH_SPEC.json"
BATCH_DRAFT = "BATCH_APPROVAL_REQUEST_DRAFT.md"
BATCH_TEXT = "BATCH_APPROVAL_REQUEST_TEXT.md"
COPIED = ("COEXISTENCE_", )


def batch_spec(state_path, w_hours, auth_expires, batch_dir, with_upload=False, until=None):
    require(c.SSH_ENDPOINT in c.BATCH_SITES, "batch approvals exist only in the 241 site profile")  # [R2-scope]
    batch_dir = Path(batch_dir)
    state = json.loads(Path(state_path).read_bytes())
    require(state.get("outcome") == "NEXT_ATTEMPT", "amended_state does not say NEXT_ATTEMPT")
    window = batch_dir / "WINDOW_CONFIRMATION.json"
    require(window.is_file(), "the batch folder holds no window confirmation")
    w_seconds = int(round(float(w_hours) * 3600))
    import execute_delegated_action_v14 as ex  # its own record loader (the same files the executor will read)
    records = ex.coexistence_records(json.loads(window.read_bytes()), batch_dir)
    items, excluded = c.batch_roster(state)
    spec = {"schema": c.BATCH_SPEC_SCHEMA, "contract": c.CONTRACT, "amended_state": save(batch_dir / "AMENDED_STATE.json", state),
            "items": items, "excluded": excluded, "W_seconds": w_seconds, "auth_expires_at": auth_expires,
            "limits": c.batch_limits(w_seconds), "bundle_files": c.expected_bundle_shas(),
            "with_upload_first": bool(with_upload), "code": c.code_closure(), "chain_sha256": c.chain_pins(),
            "window": pin(window),
            "records": {job: {k: v["sha256"] for k, v in item.items()} for job, item in records.items()},
            "validity": {"reply_days": c.BATCH_REPLY_DAYS, "until_utc": until}}  # [R2-1] the rule, not a deadline
    spec_pin = save(batch_dir / BATCH_SPEC, spec)
    c.check_batch_spec(spec_pin)
    print(json.dumps({"spec": spec_pin, "items": spec["items"]}, indent=1))
    return 0


def batch_item(spec_path, state_path, out_arg=None):
    spec_pin = pin(spec_path)
    spec = c.check_batch_spec(spec_pin)
    state = json.loads(Path(state_path).read_bytes())
    item = [state.get("run_id"), state.get("k")]
    pairs = [[r, k] for r, k, _ in spec["items"]]
    require(state.get("outcome") == "NEXT_ATTEMPT" and item in pairs,
            "amended_state does not name an item of the batch spec")
    first = pairs.index(item) == 0
    argv = [str(state_path), repr(spec["W_seconds"] / 3600), spec["auth_expires_at"]]
    argv += ["--with-upload"] if first and spec["with_upload_first"] else []
    argv += ["--out=" + out_arg] if out_arg else []
    identity = c.rerun_identity(item[0], item[1], c.WORK)
    out = Path(out_arg) if out_arg else c.HERE / ("BINDINGS_%s" % identity["entry"])
    main(argv)
    batch_dir = Path(spec_path).resolve().parent
    for path in sorted(batch_dir.iterdir()):
        if path.name == "WINDOW_CONFIRMATION.json" or path.name.startswith(COPIED):
            new_file(out / path.name, path.read_bytes())
    save(out / "BATCH_SPEC_REF.json", spec_pin)
    return 0


def batch_body(spec_pin, spec, first, storage):
    items = "\n".join("- %d. %s k=%d%s" % (i, r, k, (" [%s]" % cond) if cond else "")
                      for i, (r, k, cond) in enumerate(spec["items"], 1))
    excluded = "\n".join("- %s: %s" % (r, why) for r, why in sorted(spec["excluded"].items()))
    plans = "\n".join("- %s: `%s`" % (k, v) for k, v in sorted(first.items()))
    return ("# 重跑批量批准请求（修订 v5.2：一次批准覆盖按顺序排列的首次额外尝试）\n\n"
            "批次规格 SHA：`%s`。\n\n按顺序的各项（[条件] 表示只在该条件成立后才可能轮到；每项只在 amended_state "
            "于实时账本上恰好给出该项时启动；规格外的任何动作仍须单独批准）：\n%s\n\n不在批次内的 run 及原因：\n%s\n\n"
            "第 1 项的计划：\n%s\n\n"
            "W_seconds：%d（GPU 等待余量）；每项 16 h 上限；运行授权到期（服务器时间）：%s；窗口确认：`%s`；"
            "%s；有效期在每次校验时由窗口和实际回复时间算出；有效期之外的任何动作、探针、时钟测量和监控都须重新批准。\n\n"
            "已钉住的代码清单（生成、决策、校验，含站点配置）SHA：`%s`；后续各项的计划在批准时尚不存在，届时由这些代码"
            "按规格生成，各边界独立重建核对。\n\n"
            "每次调用前各做一次只读探针、一次 VPN 检查和一次时钟测量；每次远程调用（探针、时钟、动作、监控）之前都核对批次授权。\n\n范围（逐字）：\n- %s\n- %s\n- %s\n- %s\n- %s\n- %s" % (
                spec_pin["sha256"], items, excluded, plans, spec["W_seconds"], spec["auth_expires_at"],
                spec["window"]["sha256"], c.validity_text(spec), digest(canonical(spec["code"])),
                c.SIGNAL_SCOPE, c.UNKNOWN_SCOPE, c.PROC_SCOPE, c.RERUN_EVIDENCE_SCOPE, c.MONITOR_SCOPE, storage))


def first_plans(bindings):
    names = {"launch": "LAUNCH_FINAL.json", "readback1": "READBACK_R1_FINAL.json",
             "readback2": "READBACK_R2_FINAL.json", "readback3": "READBACK_R3_FINAL.json",
             "upload": "UPLOAD_FINAL.json"}
    return {k: pin(Path(bindings) / f)["sha256"] for k, f in names.items() if (Path(bindings) / f).is_file()}


def batch_draft(spec_path, bindings):
    spec_pin = pin(spec_path)
    spec = c.check_batch_spec(spec_pin)
    require(pin(Path(bindings) / "BATCH_SPEC_REF.json") and json.loads((Path(bindings) / "BATCH_SPEC_REF.json")
                                                                      .read_bytes()) == spec_pin,
            "the item 1 bindings belong to another spec")
    first = first_plans(bindings)
    body = batch_body(spec_pin, spec, first, c.rerun_storage_scope(c.batch_output_bytes()))
    save(Path(spec_path).resolve().parent / BATCH_DRAFT, body.encode("utf-8"))
    print(json.dumps({"draft": str(Path(spec_path).resolve().parent / BATCH_DRAFT), "first_plans": first}, indent=1))
    return 0


def batch_finalize(batch_dir, review_dir):
    batch_dir, review_dir = Path(batch_dir), Path(review_dir)
    draft = (batch_dir / BATCH_DRAFT).read_text(encoding="utf-8")
    request, response = pin(review_dir / "REQUEST_RECORD.json"), pin(review_dir / "RESPONSE_TEXT.md")
    raw = (review_dir / "RESPONSE_TEXT.md").read_bytes()
    require(c.review_passes(raw) and c.reviewed_request(raw) == request["sha256"],
            "the batch review is not a strict PASS of this request record")
    body = draft + "\n\n审查：请求记录 `%s`；审查回复 `%s`（VERDICT: PASS）。" % (request["sha256"], response["sha256"])
    text = (body + c.APPROVAL_MARKER + "仅当同意以上全部动作时，请只回复这一行（不加其他文字）：`%s`。"
            "任何其他回复都视为不批准。\n" % c.approval_token(body))
    c.approval_body(text)
    save(batch_dir / BATCH_TEXT, text.encode("utf-8"))
    print(json.dumps({"request_text": str(batch_dir / BATCH_TEXT), "token": c.approval_token(body)},
                     ensure_ascii=False, indent=1))
    return 0


def member(bindings, batch_approval_path):
    bindings = Path(bindings)
    batch_pin = pin(batch_approval_path)
    batch, spec = c.check_batch_approval(c.json_pin(batch_pin))
    manifest = c.json_pin(pin(bindings / "MANIFEST.json"))
    shas = first_plans(bindings)
    record = {"schema": c.BATCH_MEMBER_SCHEMA, "run_id": manifest["run_id"], "k": manifest["k"],
              "manifest_sha256": pin(bindings / "MANIFEST.json")["sha256"], "plan_sha256": shas,
              "batch_approval": batch_pin, "spec": batch["spec"]}
    launch = c.load_plan(pin(bindings / "LAUNCH_FINAL.json"))
    c.check_batch_member(record, launch, shas["launch"])  # the same validator the chain uses
    save(bindings / "RERUN_APPROVAL.json", record)
    print(json.dumps({"member": str(bindings / "RERUN_APPROVAL.json"), "item": [record["run_id"], record["k"]]}))
    return 0


BATCH_COMMANDS = {"batch-spec": lambda a: batch_spec(a[0], a[1], a[2], a[3], "--with-upload" in a[4:],
                                                     next((x.split("=", 1)[1] for x in a[4:]
                                                           if x.startswith("--until=")), None)),
                  "batch-item": lambda a: batch_item(a[0], a[1], next((x.split("=", 1)[1] for x in a[2:]
                                                                       if x.startswith("--out=")), None)),
                  "batch-draft": lambda a: batch_draft(a[0], a[1]),
                  "batch-finalize": lambda a: batch_finalize(a[0], a[1]),
                  "member": lambda a: member(a[0], a[1])}


if __name__ == "__main__":
    if sys.argv[1:2] == ["finalize"]:
        raise SystemExit(finalize(*sys.argv[2:4]))
    if sys.argv[1:2] and sys.argv[1] in BATCH_COMMANDS:
        raise SystemExit(BATCH_COMMANDS[sys.argv[1]](sys.argv[2:]))
    raise SystemExit(main(sys.argv[1:]))
