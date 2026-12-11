#!/usr/bin/env python3
"""CL v0.69.1 r2 serial dispatcher. Frozen inputs are never modified."""
from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import shlex
import shutil
import socket
import subprocess
import sys

INPUT_SHA = {
    "synthetic_validation.py": "e4ff41a781f9d3ad0e2ba77015efad08e593f8c965fabfddb2ef39e63332ac6a",
    "stat_inference.py": "f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df",
    "SYNTHETIC_DGP_SPEC.md": "2d0a99ecd7aec1cd5872207d773f6dc5c0e6ba14282fa7164f2d45763d98f0ed",
    "synthetic_iid_null_formal.json": "f42b3d99aa1ee9d457c2bacb925e844ec28d4b7ffe89fa34a87bdbbd298757ea",
    "confirmation_recordings.csv": "e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494",
}
COUNTS = {"boston": 21, "las_vegas": 141, "pittsburgh": 19, "singapore": 40, "未认证": 22}
INDEX_SHA = "9161af3c87954a6b477de3df54f853ae1a08bcf4f027dae50210f45657074e70"
SCENARIOS = ("iid_normal", "iid_heavy_tail", "skew_shared_j0", "sparse_swap", "vehicle_date_dependence")
EFFECTS = ("0.0", "0.005", "0.01", "0.02")
JOBS = [(s, e) for s in SCENARIOS for e in EFFECTS]
THRESHOLD = 0.0646201915
PROOF = "在此次绑定输入、代码和运行条件下，基线的登记统计输出得到复现。"
PROMPT_SHA = "e8b4f511023fc2263b11c928e6d1acfcc0d745d259f410938a01e95b929120aa"


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def read_json(path):
    def bad_constant(value):
        raise ValueError("non-finite JSON constant: " + value)
    return json.loads(Path(path).read_text(encoding="utf-8"), parse_constant=bad_constant)


def job_id(scenario, effect):
    return f"{scenario}__effect_{effect}"


class Dispatcher:
    def __init__(self, work):
        self.work = Path(work).resolve()
        self.inputs = self.work / "inputs"
        self.out = self.work / "out"
        self.script = Path(__file__).resolve()
        self.state = None

    def log(self, event, **details):
        with (self.out / "DISPATCH_LOG.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps({"time": now(), "event": event, **details}, ensure_ascii=False, allow_nan=False) + "\n")
            f.flush()
            os.fsync(f.fileno())

    def save_state(self):
        write_json(self.out / "RUN_STATE.json", self.state)

    def check_inputs(self, stage):
        records = []
        for name, expected in INPUT_SHA.items():
            path = self.inputs / name
            actual = sha(path) if path.is_file() else None
            records.append({"name": name, "path": str(path), "size_bytes": path.stat().st_size if path.is_file() else None,
                            "expected_sha256": expected, "sha256": actual, "match": actual == expected})
        self.log("input_sha_check", stage=stage, files=records)
        if not all(r["match"] for r in records):
            raise ValueError("input SHA mismatch or missing input: " + json.dumps(records, ensure_ascii=False))
        return records

    def check_csv(self):
        with (self.inputs / "confirmation_recordings.csv").open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            columns = reader.fieldnames or []
            rows = list(reader)
        days = [r.get("vehicle_day", "") for r in rows]
        parsed = [v.split("_veh-", 1) for v in days if "_veh-" in v]
        city_counts = dict(collections.Counter(r.get("city") for r in rows))
        checks = {
            "required_columns": {"city", "vehicle_day", "split"}.issubset(columns),
            "row_count_243": len(rows) == 243,
            "unique_vehicle_days_243": len(set(days)) == 243,
            "exact_city_counts_no_extras": city_counts == COUNTS,
            "all_vehicle_days_parse": len(parsed) == 243,
            "dates_86": len({p[0] for p in parsed}) == 86,
            "vehicles_27": len({p[1] for p in parsed}) == 27,
            "split_confirmation": all(r.get("split") == "confirmation" for r in rows),
        }
        result = {"checks": checks, "passed": all(checks.values()), "row_count": len(rows), "columns": columns,
                  "city_counts": city_counts, "unique_vehicle_days": len(set(days)),
                  "dates": len({p[0] for p in parsed}), "vehicles": len({p[1] for p in parsed})}
        self.log("csv_check", **result)
        if not result["passed"]:
            raise ValueError("CSV preflight failed: " + json.dumps(result, ensure_ascii=False))
        return result

    def initialize(self):
        self.out.mkdir(exist_ok=False)
        self.state = {"schema_version": "cl69-1-dispatch-r2", "status": "INITIALIZING", "started_at": now(),
                      "prompt_sha256": PROMPT_SHA, "script_sha256": sha(self.script), "max_parallel": 1,
                      "jobs": {job_id(s, e): {"scenario": s, "effect": e, "status": "NOT_RUN"} for s, e in JOBS},
                      "errors": []}
        self.save_state()
        shutil.copyfile(self.script, self.out / self.script.name)
        files = self.check_inputs("before_baseline")
        csv_check = self.check_csv()
        import numpy
        environment = {"python_version": sys.version, "python_executable": sys.executable, "numpy_version": numpy.__version__,
                       "platform": platform.platform(), "cpu_count": os.cpu_count(), "hostname": socket.gethostname(),
                       "work": str(self.work), "input_files": files, "dispatcher_sha256": sha(self.script),
                       "prompt_sha256": PROMPT_SHA, "started_at": self.state["started_at"], "csv_check": csv_check,
                       "max_parallel": 1, "child_environment_overrides": {"PYTHONDONTWRITEBYTECODE": "1"}}
        write_json(self.out / "RUN_ENVIRONMENT.json", environment)

    def load_state(self):
        self.state = read_json(self.out / "RUN_STATE.json")
        if self.state["script_sha256"] != sha(self.script) or sha(self.out / self.script.name) != sha(self.script):
            raise ValueError("dispatcher SHA differs from the initialized version")

    def validate_output(self, path, scenario, effect):
        payload = read_json(path)
        if not isinstance(payload, dict):
            raise ValueError("output JSON must be an object")
        checks = {
            "schema_version": payload.get("schema_version") == "synthetic-validation-v1",
            "outer_seed": payload.get("outer_seed") == 20261022,
            "city_counts": payload.get("frozen_city_counts") == COUNTS,
            "formal_scale_completed": payload.get("formal_scale_completed") is True,
            "one_result": isinstance(payload.get("results"), list) and len(payload["results"]) == 1,
        }
        if not all(checks.values()):
            raise ValueError("output top-level validation failed: " + json.dumps(checks))
        r = payload["results"][0]
        if not isinstance(r, dict):
            raise ValueError("results[0] must be an object")
        checks.update({"scenario": r.get("scenario") == scenario, "effect": r.get("effect") == float(effect),
                       "outer": r.get("outer") == 2000, "bootstrap_replicates": r.get("bootstrap_replicates") == 10000,
                       "index_sha256": r.get("bootstrap_index_sha256") == INDEX_SHA,
                       "required_fields": all(k in r for k in ("all_four_usable", "family_noncoverage_rate", "family_noncoverage_mcse",
                                                                "family_false_positive_rate", "mean_marginal_interval_width", "elapsed_seconds"))})
        if not all(checks.values()):
            raise ValueError("output identity/scale validation failed: " + json.dumps(checks))
        return payload, checks

    def run_job(self, scenario, effect):
        key = job_id(scenario, effect)
        item = self.state["jobs"][key]
        path = self.out / (key + ".json")
        if item["status"] != "NOT_RUN" or path.exists():
            raise ValueError("refusing an existing or already attempted output: " + str(path))
        self.check_inputs("before_" + key)
        cmd = [sys.executable, str(self.inputs / "synthetic_validation.py"), "--output", str(path),
               "--confirmation-manifest", str(self.inputs / "confirmation_recordings.csv"), "--outer", "2000",
               "--replicates", "10000", "--scenarios", scenario, "--effects", effect]
        item.update(status="RUNNING", command=cmd, command_line=shlex.join(cmd), started_at=now())
        self.save_state()
        self.log("job_start", job=key, command=cmd, command_line=shlex.join(cmd), started_at=item["started_at"])
        env = os.environ.copy()
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        try:
            result = subprocess.run(cmd, cwd=self.inputs, env=env, capture_output=True, text=True)
            item.update(ended_at=now(), exit_code=result.returncode, output_sha256=sha(path) if path.is_file() else None)
            self.log("job_process_end", job=key, **{k: item[k] for k in ("started_at", "ended_at", "exit_code", "output_sha256")},
                     command=cmd, command_line=shlex.join(cmd), stdout=result.stdout, stderr=result.stderr)
            if result.returncode != 0:
                raise ValueError(f"job {key} exited with {result.returncode}")
            payload, checks = self.validate_output(path, scenario, effect)
            self.check_inputs("after_" + key)
            item.update(status="VALIDATED", validation_checks=checks)
            self.log("job_validated", job=key, checks=checks, output_sha256=item["output_sha256"])
            if scenario in SCENARIOS[1:4] and effect == "0.0":
                veto = payload["results"][0]["family_noncoverage_rate"] > THRESHOLD
                item["statistical_veto"] = veto
                self.log("v1_result", job=key, statistical_veto=veto,
                         family_noncoverage_rate=payload["results"][0]["family_noncoverage_rate"], threshold=THRESHOLD)
            self.save_state()
            print(json.dumps({"job": key, "status": "VALIDATED", "result": payload["results"][0]}, ensure_ascii=False), flush=True)
            return payload
        except Exception as exc:
            item.update(status="FAILED", ended_at=now(), error=str(exc))
            self.save_state()
            raise

    def compare_baseline(self, current):
        old = read_json(self.inputs / "synthetic_iid_null_formal.json")
        top = ("schema_version", "outer_seed", "frozen_city_counts", "formal_scale_completed",
               "independent_finite_variance_release_gate_passed", "release_threshold")
        result_fields = ("scenario", "effect", "outer", "bootstrap_replicates", "all_four_usable",
                         "family_noncoverage_rate", "family_false_positive_rate", "bootstrap_index_sha256",
                         "family_noncoverage_mcse", "mean_marginal_interval_width")
        comparisons = []
        for field in top:
            comparisons.append({"field": field, "old": old[field], "new": current[field], "equal": old[field] == current[field]})
        for field in result_fields:
            a, b = old["results"][0][field], current["results"][0][field]
            comparisons.append({"field": "results[0]." + field, "old": a, "new": b, "equal": a == b})
        status = "REPRODUCED" if all(row["equal"] for row in comparisons) else "DIFFERENT"
        return {"status": status, "compared_at": now(), "comparisons": comparisons,
                "old_file_sha256": sha(self.inputs / "synthetic_iid_null_formal.json"),
                "new_file_sha256": sha(self.out / (job_id(*JOBS[0]) + ".json")),
                "excluded_from_equality": {"elapsed_seconds": {"old": old["results"][0]["elapsed_seconds"],
                                                               "new": current["results"][0]["elapsed_seconds"]},
                                           "note": {"old": old.get("note"), "new": current.get("note")},
                                           "other": ["paths", "environment", "JSON formatting", "JSON key order", "whole-file SHA equality"]},
                "proof_scope": PROOF if status == "REPRODUCED" else "存在差异，停止待查因；不认定方法失效。"}

    def record_failure(self, exc):
        if self.state is not None and self.out.is_dir():
            self.state["status"] = "EXECUTION_ERROR_STOPPED"
            self.state["errors"].append({"time": now(), "message": str(exc)})
            self.save_state()
            self.log("execution_error", message=str(exc))
            self.finalize()

    def finalize(self):
        if self.state is None:
            self.load_state()
        entries = {}
        for s, e in JOBS:
            key = job_id(s, e)
            item = self.state["jobs"][key]
            if item["status"] == "VALIDATED":
                path = self.out / (key + ".json")
                if sha(path) != item["output_sha256"]:
                    raise ValueError("validated output SHA changed: " + key)
                entries[key] = read_json(path)
        lines = ["# CL v0.69.1 r2 合成验证汇总", "", f"调度状态：{self.state['status']}。",
                 f"已验证完成 {len(entries)} / 20 格。", "", "20 格共享随机数结构，不是独立实验重复。",
                 "", "| 情景 | 0.0 | 0.005 | 0.01 | 0.02 |", "|---|---|---|---|---|"]
        for s in SCENARIOS:
            cells = []
            for e in EFFECTS:
                key = job_id(s, e)
                if key in entries:
                    r = entries[key]["results"][0]
                    cell = f"{r['family_noncoverage_rate']} ± {r['family_noncoverage_mcse']}; usable={r['all_four_usable']}/2000"
                    if e == "0.0":
                        cell += f"; FPR={r['family_false_positive_rate']}"
                    cells.append(cell)
                else:
                    status = self.state["jobs"][key]["status"]
                    cells.append("未运行" if status == "NOT_RUN" else "失败／未验证完成")
            lines.append("| " + s + " | " + " | ".join(cells) + " |")
        lines += ["", "## G1 / V1", ""]
        baseline = entries.get(job_id(*JOBS[0]))
        if baseline:
            r = baseline["results"][0]
            good = r["family_false_positive_rate"] <= THRESHOLD and r["all_four_usable"] == 2000
            lines.append(f"G1：{'满足' if good else '不满足'}；FPR={r['family_false_positive_rate']}，all_four_usable={r['all_four_usable']}，界限={THRESHOLD}。")
        else:
            lines.append("G1：未取得有效结果。")
        for s in SCENARIOS[1:4]:
            payload = entries.get(job_id(s, "0.0"))
            if payload:
                rate = payload["results"][0]["family_noncoverage_rate"]
                lines.append(f"V1 {s} × 0.0：{'满足' if rate <= THRESHOLD else '不满足；统计否决'}；非覆盖率={rate}，界限={THRESHOLD}。")
            else:
                lines.append(f"V1 {s} × 0.0：未取得有效结果。")
        lines += ["", "vehicle_date_dependence 及非零效应只报告数字，不设新增阈值。", "",
                  "## 原 JSON 顶层 release 字段（仅抄录）", ""]
        for key, payload in entries.items():
            lines.append(f"- {key}: {json.dumps(payload.get('independent_finite_variance_release_gate_passed'))}")
        comparison_path = self.out / "BASELINE_REPRODUCTION.json"
        comparison = read_json(comparison_path) if comparison_path.is_file() else None
        lines += ["", "## 基线复现", "", comparison["status"] if comparison else "未完成。"]
        if comparison:
            lines.append(comparison["proof_scope"])
        lines.append("历史基线保留，不与新基线合并为 4,000 次重复。")
        (self.out / "SUMMARY.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        env_path = self.out / "RUN_ENVIRONMENT.json"
        environment = read_json(env_path) if env_path.is_file() else {}
        report = ["# CL69_1_REPORT", "", f"状态：{self.state['status']}", f"提示 SHA256：{PROMPT_SHA}",
                  f"调度脚本 SHA256：{sha(self.script)}", "", "## 输入与环境", "",
                  "五份输入的核验明细及每格运行前后 SHA 见 DISPATCH_LOG.jsonl。",
                  "源端传输前核验由父任务的传输记录提供；本报告不把云端到达核验冒称源端核验。",
                  f"主机：{environment.get('hostname', '未完成环境记录')}；WORK：{self.work}。",
                  f"Python：{environment.get('python_version', '未记录')}；NumPy：{environment.get('numpy_version', '未记录')}。",
                  "最大同时运行组合数：1。", "", "## 结果与未决项", "",
                  f"已验证完成 {len(entries)} / 20 格。逐格状态、G1/V1 数字见 SUMMARY.md。",
                  f"基线复现：{comparison['status'] if comparison else '未完成'}。",
                  "本报告不批准统计方法或训练，不从复现结果反推历史环境。",
                  "本地回传是否完成由父任务另行核验；本脚本不访问用户电脑。"]
        if self.state["errors"]:
            report += ["", "执行错误：", json.dumps(self.state["errors"], ensure_ascii=False, indent=2)]
        if self.state["status"] == "BASELINE_REPRODUCED_AWAITING_REPORT":
            report.append("待父任务发送基线中间回报后，才启动 remaining 阶段。")
        if self.state["status"] == "BASELINE_DIFFERENT_STOPPED":
            report.append("基线 DIFFERENT；其余 19 格未运行，停止待查因。")
        (self.out / "CL69_1_REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")
        manifests = [f"{sha(p)}  {p.name}" for p in sorted(self.out.iterdir()) if p.is_file() and p.name != "SHA256SUMS.txt"]
        (self.out / "SHA256SUMS.txt").write_text("\n".join(manifests) + "\n", encoding="utf-8")


SOURCE = Path('/workspace/scratch/111dd933a388/cl69_1_r2_retry1')
PROMPT = Path('/workspace/scratch/111dd933a388/csv_review/PROMPT_CL_v0_69_1_stat_synthetic_cloud(1).md')
SOURCE_BINDINGS = {
    'RETRY_LINEAGE.json': 'ed132b0174d64cb3b56cac8b76f46d21e56361fac368001dd9e2ea8059011de2',
    'RUN_STATE.json': 'fb771dcf0661c7d86efd2ff6e2a3aab5df84ba44cd535a8755052d099303faff',
    'BASELINE_REPRODUCTION.json': '691d759ffa7f100afff71b76a9b6de43fc29fb921d24cb64fba6c3e64b44f15b',
    'CL69_1_REPORT.md': '1800130c2d52e85bd63d155a54627df56d5e0f141cd4d0269abb75f2ba4bd8f0',
    'RUN_ENVIRONMENT.json': '35785516f2d849abfa453fccdc7b4c0c77f2f57ce02b5b66336523e8b118d101',
}
RECOVERY_DECISION = {
    'source_execution_session': 19773,
    'observed_at_utc': '2026-10-28T17:44:21Z',
    'observed_tool_error': 'Unified exec process failed: exec-server transport disconnected; failed to resume exec-server session: exec-server protocol error: executor key changed during session recovery',
    'lock_observed_unheld_at_utc': '2026-10-28T17:44:51Z',
    'source_inflight_job': 'skew_shared_j0__effect_0.02',
    'source_inflight_output_observed_absent': True,
    'monitoring_plan': 'Root will poll supported exec session every 120 seconds; this is not a proven fix or cause inference.',
    'authorization': '用户授权自主处理执行层决策并尽量完成20格；不改变统计规则或冻结输入。',
    'original_interruption_cause': 'UNKNOWN',
    'original_worker_exit_code': None,
    'original_worker_liveness': 'UNKNOWN: prior execution session inaccessible; per-call PID namespace prevents independent enumeration',
    'risk_decision': 'Accept unresolved old-worker liveness as operational risk; isolate retry paths; preserve original attempt untouched.',
    'managed_retry_max_parallel': 1,
    'cross_attempt_max_parallel_proven': False,
    'strategy': 'Reuse exactly eleven validated outputs (original eight plus retry1 three); one next invocation runs one of the remaining nine jobs; no automatic retry.',
}


class RetryDispatcher(Dispatcher):
    def initialize_retry(self):
        # All source checks precede copies. No source file is written.
        if sha(PROMPT) != PROMPT_SHA:
            raise ValueError('original prompt SHA mismatch')
        if self.out.exists() or self.inputs.exists():
            raise ValueError('retry inputs/out must both be new; refusing reuse')
        for name, expected in SOURCE_BINDINGS.items():
            if sha(SOURCE / 'out' / name) != expected:
                raise ValueError('source attempt binding changed: ' + name)
        for name, expected in INPUT_SHA.items():
            if sha(SOURCE / 'inputs' / name) != expected:
                raise ValueError('source input SHA mismatch: ' + name)
        old = read_json(SOURCE / 'out' / 'RUN_STATE.json')
        valid = [job_id(s, e) for s, e in JOBS if old['jobs'][job_id(s, e)]['status'] == 'VALIDATED']
        if valid != [job_id(s, e) for s, e in JOBS[:11]]:
            raise ValueError('source must contain exactly the expected first eleven validated outputs')
        for s, e in JOBS[:11]:
            key = job_id(s, e)
            path = SOURCE / 'out' / (key + '.json')
            if sha(path) != old['jobs'][key]['output_sha256']:
                raise ValueError('source result SHA mismatch: ' + key)
            self.validate_output(path, s, e)
        old_cmp = read_json(SOURCE / 'out' / 'BASELINE_REPRODUCTION.json')
        if (old_cmp['status'] != 'REPRODUCED'
                or old_cmp['old_file_sha256'] != INPUT_SHA['synthetic_iid_null_formal.json']
                or old_cmp['new_file_sha256'] != old['jobs'][job_id(*JOBS[0])]['output_sha256']
                or not all(row['equal'] is True for row in old_cmp['comparisons'])):
            raise ValueError('source baseline comparison binding invalid')
        self.inputs.mkdir()
        for name, expected in INPUT_SHA.items():
            shutil.copyfile(SOURCE / 'inputs' / name, self.inputs / name)
            if sha(self.inputs / name) != expected:
                raise ValueError('copied input SHA mismatch: ' + name)
        super().initialize()
        lineage = {'source_work': str(SOURCE), 'source_artifacts_sha256': SOURCE_BINDINGS,
                   'source_state_at_interruption_sha256': sha(SOURCE / 'out' / 'RUN_STATE.json'),
                   'parent_lineage': read_json(SOURCE / 'out' / 'RETRY_LINEAGE.json'),
                   'recovery_decision': RECOVERY_DECISION, 'recorded_at': now(), 'reused_results': []}
        for s, e in JOBS[:11]:
            key = job_id(s, e)
            src = SOURCE / 'out' / (key + '.json')
            dst = self.out / src.name
            shutil.copyfile(src, dst)
            expected = old['jobs'][key]['output_sha256']
            if sha(dst) != expected:
                raise ValueError('copied result SHA mismatch: ' + key)
            item = dict(old['jobs'][key])
            item['prior_attempt_record'] = dict(old['jobs'][key])
            item['origin'] = 'REUSED_VALIDATED_PREVIOUS_ATTEMPT'
            item['source_path'] = str(src)
            self.state['jobs'][key] = item
            lineage['reused_results'].append({'job': key, 'source_path': str(src), 'sha256': expected, 'prior_attempt_record': old['jobs'][key]})
        shutil.copyfile(SOURCE / 'out' / 'BASELINE_REPRODUCTION.json', self.out / 'BASELINE_REPRODUCTION.json')
        payload, _ = self.validate_output(self.out / (job_id(*JOBS[0]) + '.json'), *JOBS[0])
        current_cmp = self.compare_baseline(payload)
        if current_cmp['status'] != 'REPRODUCED' or current_cmp['comparisons'] != old_cmp['comparisons']:
            raise ValueError('baseline exact recheck differs; no new simulation run')
        write_json(self.out / 'RETRY_LINEAGE.json', lineage)
        self.state.update(status='RETRY_READY', baseline_reproduction='REPRODUCED',
                          reused_count=11, retry_lineage_sha256=sha(self.out / 'RETRY_LINEAGE.json'),
                          baseline_comparison_sha256=sha(self.out / 'BASELINE_REPRODUCTION.json'))
        environment = read_json(self.out / 'RUN_ENVIRONMENT.json')
        environment.update(recovery_decision=RECOVERY_DECISION, source_environment_sha256=SOURCE_BINDINGS['RUN_ENVIRONMENT.json'])
        write_json(self.out / 'RUN_ENVIRONMENT.json', environment)
        self.save_state()
        self.log('retry_initialized', lineage=lineage, baseline_recheck=current_cmp['status'])
        self.finalize()
        print(json.dumps({'status': 'RETRY_READY', 'reused': 11, 'remaining': 9}, ensure_ascii=False), flush=True)
        return 0

    def verify_prior(self):
        self.check_inputs('before_next')
        if sha(self.out / 'RETRY_LINEAGE.json') != self.state['retry_lineage_sha256']:
            raise ValueError('retry lineage SHA changed')
        if sha(self.out / 'BASELINE_REPRODUCTION.json') != self.state['baseline_comparison_sha256']:
            raise ValueError('baseline comparison SHA changed')
        for s, e in JOBS:
            key = job_id(s, e)
            item = self.state['jobs'][key]
            if item['status'] == 'VALIDATED':
                path = self.out / (key + '.json')
                if sha(path) != item['output_sha256']:
                    raise ValueError('prior validated output SHA changed: ' + key)
                self.validate_output(path, s, e)
        baseline, _ = self.validate_output(self.out / (job_id(*JOBS[0]) + '.json'), *JOBS[0])
        if self.compare_baseline(baseline)['status'] != 'REPRODUCED':
            raise ValueError('baseline no longer matches historical comparison')

    def next_job(self):
        self.load_state()
        if self.state['status'] not in ('RETRY_READY', 'RETRY_BETWEEN_JOBS'):
            raise ValueError('next requires a clean between-job state; no automatic retry')
        self.verify_prior()
        pending = [(s, e) for s, e in JOBS if self.state['jobs'][job_id(s, e)]['status'] != 'VALIDATED']
        if not pending or any(self.state['jobs'][job_id(s, e)]['status'] != 'NOT_RUN' for s, e in pending):
            raise ValueError('unexpected pending state; refusing repeat or overlap')
        s, e = pending[0]
        self.state['status'] = 'RETRY_JOB_RUNNING'
        self.save_state()
        self.run_job(s, e)
        completed = sum(v['status'] == 'VALIDATED' for v in self.state['jobs'].values())
        self.state['status'] = 'COMPLETED' if completed == 20 else 'RETRY_BETWEEN_JOBS'
        if completed == 20:
            self.state['ended_at'] = now()
        self.save_state()
        self.finalize()
        print(json.dumps({'status': self.state['status'], 'validated': completed, 'remaining': 20-completed}), flush=True)
        return 0

    def finalize(self):
        super().finalize()
        report = self.out / 'CL69_1_REPORT.md'
        text = report.read_text(encoding='utf-8').replace('最大同时运行组合数：1。', '本次恢复调度最大同时运行组合数：1；旧 worker 存活未知，不宣称跨尝试总并发为1。')
        text += '\n## 恢复运行与证据继承\n\n原尝试中断原因、worker退出码未知；原目录及报告不改。用户随后授权自主恢复。\n前11格复用已核验字节（原尝试8格 + retry1的skew前三格），不重跑；基线比较原件逐字保留并重新核验比较字段。其余9格仅在retry2新目录运行，每次 next 调用仅启动1格，执行错误停，统计否决只登记。\n原8格 + retry1的3格 + retry2的9格不是20格全新重跑。原环境与来源绑定见 RETRY_LINEAGE.json；旧worker是否尚存未知，隔离路径不能证明其退出。\n'
        report.write_text(text, encoding='utf-8')
        manifests = [f'{sha(p)}  {p.name}' for p in sorted(self.out.iterdir()) if p.is_file() and p.name != 'SHA256SUMS.txt']
        (self.out / 'SHA256SUMS.txt').write_text('\n'.join(manifests) + '\n', encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description='Authorized execution recovery; one synthetic job per invocation.')
    parser.add_argument('phase', choices=('init', 'next', 'finalize'))
    parser.add_argument('--work', type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    dispatcher = RetryDispatcher(args.work)
    with (dispatcher.work / '.dispatch.lock').open('a') as lock:
        try:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print('Retry dispatcher lock held; no job launched.', file=sys.stderr)
            return 3
        try:
            if args.phase == 'init':
                return dispatcher.initialize_retry()
            if args.phase == 'next':
                return dispatcher.next_job()
            dispatcher.finalize()
            return 0
        except Exception as exc:
            try:
                dispatcher.record_failure(exc)
            except Exception as report_exc:
                print('Failure-report error: ' + str(report_exc), file=sys.stderr)
            print(json.dumps({'status': 'EXECUTION_ERROR_STOPPED', 'error': str(exc)}, ensure_ascii=False), flush=True)
            return 1


if __name__ == '__main__':
    raise SystemExit(main())
