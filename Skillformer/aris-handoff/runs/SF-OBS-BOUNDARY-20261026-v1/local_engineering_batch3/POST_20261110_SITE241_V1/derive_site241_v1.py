# -*- coding: utf-8 -*-
"""Derive the 241 site profile of the rerun chain: POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/ (SITE241_PROFILE_PLAN_V1).

Every file is either a byte copy of RERUN_V1/ or a copy with exact, asserted replacements of site constants; the
only logic added is `site_rebase` (original WORK -> this site's WORK, applied to the original batch's plans and the
policy's role-store and codec-1 records before the existing exact comparisons) and the 241 clock check. Site files:
a4_action_wire_v3.py (WORK), first_d0_server_request_runner_v3.py (HOST), readonly_server_probe_v2.py (GPU0 by UUID,
shim check), clock241_v1.py (new). Prints the SHA-256 of every output.
usage: python -I derive_site241_v1.py
"""
import hashlib
import shutil
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent
B3 = SITE.parent
SRC = B3 / "POST_20261110_FORMAL_CHAIN_V1" / "RERUN_V1"
DST = B3 / "POST_20261110_FORMAL_CHAIN_V1" / "RERUN_V1_241"
TOOLS = B3.parents[2] / "tools"
OLD_WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
NEW_WORK = "/home/thsxw/skillformer_obs_boundary_v1"
GPU0 = "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f"
SHIM = ('#!/bin/sh\nexec /usr/bin/nvidia-smi -i %s "$@"\n' % GPU0).encode("ascii")
SHIM_SHA = hashlib.sha256(SHIM).hexdigest()
COPIES = ("a4_action_gate_v24.py", "a4_detached_accept_v15.py", "a4_detached_remote_v16.py",
          "a4_detached_supervisor_v15.py", "a4_remote_stage_v17r.py", "amended_state_v1.py", "classify_attempt_v1.py",
          "monitor_rerun_v1.py", "original_certification_v1.py")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


class Text:
    def __init__(self, path):
        self.t = Path(path).read_text(encoding="utf-8")

    def swap(self, old, new, count=1):
        assert self.t.count(old) == count, (self.t.count(old), old[:90])
        self.t = self.t.replace(old, new)
        return self

    def write(self, name):
        raw = self.t.encode("utf-8")
        (DST / name).write_bytes(raw)
        return sha(raw)


def main():
    DST.mkdir(exist_ok=True)
    out = {}
    for name in COPIES:
        shutil.copyfile(SRC / name, DST / name)
        out[name] = sha((DST / name).read_bytes())
    # ---- site files
    wire = Text(B3 / "POST_20261106_SHARED_GPU_V1" / "a4_action_wire_v3.py")
    wire.swap('WORK = "%s"' % OLD_WORK, 'WORK = "%s"  # 241 site profile' % NEW_WORK)
    out["a4_action_wire_v3.py"] = wire.write("a4_action_wire_v3.py")
    transport = Text(TOOLS / "first_d0_server_request_runner_v3.py")
    transport.swap('HOST = "thsxw@10.4.42.243"', 'HOST = "thsxw@10.4.42.241"  # 241 site profile')
    transport.swap('WORK = "%s"' % OLD_WORK, 'WORK = "%s"  # 241 site profile' % NEW_WORK)
    out["first_d0_server_request_runner_v3.py"] = transport.write("first_d0_server_request_runner_v3.py")
    probe = Text(B3 / "POST_20261108_STABILIZED_DEPLOY_V1" / "readonly_server_probe_v2.py")
    probe.swap('''TOOLS = HERE.parents[3] / "tools"
sys.path.insert(0, str(TOOLS))''', '''sys.path.insert(0, str(HERE))  # 241 site profile: this folder's transport (host 241)''')
    probe.swap('''COMMANDS = ("ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args; "
            "echo ===GPU; nvidia-smi --query-gpu=memory.used,memory.total,utilization.gpu --format=csv,noheader,nounits; "
            "echo ===APPS; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader,nounits")''',
               '''# 241 site profile: the GPU0 shim must hold its reviewed bytes (else the probe fails), and both GPU queries
# name GPU0 by UUID (GPU1 belongs to the other mainline).
GPU0 = "%s"
SHIM_SHA = "%s"
COMMANDS = ('test "$(sha256sum < %s/site_bin/nvidia-smi)" = "%%s  -"; ' %% SHIM_SHA +
            "ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args; "
            "echo ===GPU; nvidia-smi -i " + GPU0 + " --query-gpu=memory.used,memory.total,utilization.gpu "
            "--format=csv,noheader,nounits; "
            "echo ===APPS; nvidia-smi -i " + GPU0 + " --query-compute-apps=pid,used_memory --format=csv,noheader,nounits")'''
               % (GPU0, SHIM_SHA, NEW_WORK))
    probe.swap('''    out = HERE / "SERVER_PROBES" / label''',
               '''    out = HERE.parents[1] / "POST_20261108_STABILIZED_DEPLOY_V1" / "SERVER_PROBES" / label  # one probe folder''')
    out["readonly_server_probe_v2.py"] = probe.write("readonly_server_probe_v2.py")
    (DST / "site_bin_nvidia-smi.txt").write_bytes(SHIM)
    out["site_bin_nvidia-smi.txt"] = SHIM_SHA
    # ---- common v24
    common = Text(SRC / "a4_action_common_v24.py")
    common.swap('''"""Local plan, approval, ledger and sequence validation for the diagnostic reruns (common v24, chain v24).''',
                '''"""Local plan, approval, ledger and sequence validation for the diagnostic reruns (common v24, chain v24).

241 SITE PROFILE (derived by POST_20261110_SITE241_V1/derive_site241_v1.py from RERUN_V1/; SITE241_PROFILE_PLAN_V1):
WORK /home/thsxw/skillformer_obs_boundary_v1 (this folder's a4_action_wire_v3), host 10.4.42.241 (this folder's
transport), GPU0 by UUID, the 241 probe; `site_rebase` maps the original WORK to this WORK in the original batch's
plans and in the policy's role-store and codec-1 records before the unchanged exact comparisons.''')
    common.swap('''sys.path[:0] = [str(HERE), str(DIAG)]
import a4_action_common_v23 as v23  # noqa: E402  (puts its own folders on the path)''',
                '''sys.path[:0] = [str(HERE), str(DIAG)]
# 241 site: this folder's site modules are imported first, so every later import of these names (v23 included)
# resolves to them
import a4_action_wire_v3 as _site_wire  # noqa: E402
import first_d0_server_request_runner_v3 as _site_transport  # noqa: E402
import readonly_server_probe_v2 as _site_probe  # noqa: E402
import a4_action_common_v23 as v23  # noqa: E402  (puts its own folders on the path)''')
    common.swap('''previous = v23.previous
''', '''previous = v23.previous
SITE = "10.4.42.241"
ORIGINAL_WORK = "%s"
GPU0_UUID = "%s"
TRANSPORT_DIR = HERE  # the runner loads this folder's transport by path and SHA; TOOLS (policy writer) is unchanged
TRANSPORT_SHA = "%s"
require(WORK == _site_wire.WORK == "%s" and _site_transport.HOST == "thsxw@" + SITE
        and sha(HERE / "first_d0_server_request_runner_v3.py") == TRANSPORT_SHA, "241 site modules differ")


def site_rebase(value):
    """Every path under the original WORK -> the same relative path under this site's WORK; nothing else changes."""
    if isinstance(value, dict):
        return {k: site_rebase(v) for k, v in value.items()}
    if isinstance(value, list):
        return [site_rebase(v) for v in value]
    if isinstance(value, str) and value.startswith(ORIGINAL_WORK + "/"):
        return WORK + value[len(ORIGINAL_WORK):]
    return value
''' % (OLD_WORK, GPU0, out["first_d0_server_request_runner_v3.py"], NEW_WORK))
    common.swap('''REPLACED = {"a4_detached_supervisor_v14.py": "a4_detached_supervisor_v15.py",
            "a4_remote_stage_v17.py": "a4_remote_stage_v17r.py"}''',
                '''REPLACED = {"a4_detached_supervisor_v14.py": "a4_detached_supervisor_v15.py",
            "a4_remote_stage_v17.py": "a4_remote_stage_v17r.py", "a4_action_wire_v3.py": "a4_action_wire_v3.py"}''')
    common.swap('''    "a4_remote_stage_v17r.py": "76e6f38722dbe61171bc179ad6d317813d4b08bee92eeeae140ad7cacbab2dae"}''',
                '''    "a4_remote_stage_v17r.py": "76e6f38722dbe61171bc179ad6d317813d4b08bee92eeeae140ad7cacbab2dae",
    "a4_action_wire_v3.py": "%s"}  # 241 site WORK''' % out["a4_action_wire_v3.py"])
    common.swap('''                "a4_action_common_v6.py", "a4_action_runner_v6.py", "a4_action_remote_v6.py",
                "a4_action_wire_v3.py")}}''', '''                "a4_action_common_v6.py", "a4_action_runner_v6.py", "a4_action_remote_v6.py")},
            "a4_action_wire_v3.py": sha(HERE / "a4_action_wire_v3.py")}  # 241 site wire''')
    common.swap('''    return json_pin(ORIGINAL_LAUNCH_PLAN), json_pin(ORIGINAL_UPLOAD_PLAN)''',
                '''    return site_rebase(json_pin(ORIGINAL_LAUNCH_PLAN)), site_rebase(json_pin(ORIGINAL_UPLOAD_PLAN))''')
    for name in ("request_%s.json", "policy_%s.json"):
        common.swap('''json_pin(op["files"]["%s" %% run_id])''' % name, '''site_rebase(json_pin(op["files"]["%s" %% run_id]))''' % name)
    common.swap('''    orig_spec = json_pin(op["files"]["task_spec.json"])''',
                '''    orig_spec = site_rebase(json_pin(op["files"]["task_spec.json"]))''')
    common.swap('''            and producer.get("stage") == "codec-1" and producer.get("remote_root") == link["root"]
            and producer.get("bundle_root") == link["bundle_root"]''',
                '''            and producer.get("stage") == "codec-1" and site_rebase(producer.get("remote_root")) == link["root"]
            and site_rebase(producer.get("bundle_root")) == link["bundle_root"]''')
    common.swap('''                and role.get("role_store") == {"root": item["root"], "manifests": item["manifests"]},''',
                '''                and site_rebase(role.get("role_store")) == {"root": item["root"], "manifests": item["manifests"]},''')
    # round 3 review item 5: the failure classifier's diagnostic host is this site's SSH endpoint, checked against the
    # site transport at import
    common.swap('''SSH_ENDPOINT = "10.4.42.243"''',
                '''SSH_ENDPOINT = SITE  # 241 site: the transport's host (checked below)
require(_site_transport.HOST == "thsxw@" + SSH_ENDPOINT, "241 site SSH endpoint differs from its transport")''')
    # 2026-11-12: a4_dr_bundle is FAILED_NO_RETRY in the live ledger (the upload payload carried the 243 wire, see the
    # runner swap below; nothing was written on 241); the 241 profile uploads and links the bundle as a4_dr_bundle2
    common.swap('''BUNDLE = "a4_dr_bundle"''', '''BUNDLE = "a4_dr_bundle2"  # 241 site (2026-11-12): a4_dr_bundle is FAILED_NO_RETRY''')
    out["a4_action_common_v24.py"] = common.write("a4_action_common_v24.py")
    # ---- runner v24
    runner = Text(SRC / "a4_action_runner_v24.py")
    runner.swap('''    "a4_action_wire_v3": c.SHARED / "a4_action_wire_v3.py",''',
                '''    "a4_action_wire_v3": HERE / "a4_action_wire_v3.py",  # 241 site WORK''')
    runner.swap('''    cuda = "0" if plan["action"] == "task-launch" else ""''',
                '''    cuda = c.GPU0_UUID if plan["action"] == "task-launch" else ""  # 241 site: GPU0 by UUID''')
    runner.swap('''"PATH=/usr/bin:/bin", "LANG=C.UTF-8"''', '''"PATH=" + WORK + "/site_bin:/usr/bin:/bin", "LANG=C.UTF-8"''')
    runner.swap('''    transport = c.load_exact(c.TOOLS / "first_d0_server_request_runner_v3.py", c.TRANSPORT_SHA, "_a4_ssh_transport")''',
                '''    transport = c.load_exact(c.TRANSPORT_DIR / "first_d0_server_request_runner_v3.py", c.TRANSPORT_SHA,
                             "_a4_ssh_transport")  # 241 site transport''')
    # 2026-11-12: runner v7's make_payload reads the wire FILE from its own (243) folder, so a 241 upload carried
    # the 243 WORK and was refused remotely ("remote work root or symlink differs"); the 241 upload payload is the
    # same text built from this profile's 241 wire (the remote module is runner v7's own a4_action_remote_v7.py)
    runner.swap('''        return sync.make_payload(config)''', '''        return upload_payload(config)''')
    runner.swap('''def payload_for(plan, config):''', r'''def upload_payload(config):
    """runner v7's make_payload with this profile's 241 wire (2026-11-12 fix; v7 reads its own 243 wire file)."""
    wire = (HERE / "a4_action_wire_v3.py").read_bytes()
    remote = (Path(sync.__file__).resolve().parent / "a4_action_remote_v7.py").read_bytes()
    payload = (
        "import json,sys,types\n"
        "wire=types.ModuleType('a4_action_wire_v3')\n"
        "sys.modules[wire.__name__]=wire\n"
        f"exec(compile({wire!r}, 'a4_action_wire_v3.py', 'exec'), wire.__dict__)\n"
        "remote=types.ModuleType('_a4_action_remote')\n"
        f"exec(compile({remote!r}, 'a4_action_remote_v7.py', 'exec'), remote.__dict__)\n"
        f"raise SystemExit(remote.run(json.loads({canonical(config)!r})))\n"
    ).encode("ascii")
    require(len(payload) <= sync.SCRIPT_CAP, "SSH payload exceeds byte cap")
    return payload


def payload_for(plan, config):''')
    out["a4_action_runner_v24.py"] = runner.write("a4_action_runner_v24.py")
    # ---- coexistence
    co = Text(SRC / "coexistence_evidence_v2.py")
    co.swap('''OTHER_ROOT = "/mnt/disk1/thsxw/unitraj_av2_v1"
JOB_KEY = re.compile(r"/unitraj_av2_v1/(?:code|configs)/(task_[A-Za-z0-9_]+)/")''',
            '''OTHER_ROOT = "/mnt/evo/thsxw/unitraj_av2_v1"  # 241 site: the other mainline's environment root
JOB_KEY = re.compile(r"/unitraj_formal/(?:code|configs)/(task_[A-Za-z0-9_]+)/")  # 241 site: its code root''')
    out["coexistence_evidence_v2.py"] = co.write("coexistence_evidence_v2.py")
    # ---- executor
    ex = Text(SRC / "execute_delegated_action_v14.py")
    ex.swap('''OTHER_MAINLINE_ROOT = "/mnt/disk1/thsxw/unitraj_av2_v1"''',
            '''OTHER_MAINLINE_ROOT = "/mnt/evo/thsxw/unitraj_av2_v1"  # 241 site''')
    ex.swap('''CLOCKS = B3 / "CLOCK_GENERIC_V1"''', '''CLOCKS = HERE / "CLOCKS241"  # 241 site clock records''')
    a = ex.t.index("def check_clock(policy, root, label):")
    b = ex.t.index("\n\n\ndef ", a)
    ex.t = ex.t[:a] + '''def check_clock(policy, root, label):
    """241 site: one clock record of clock241_v1 (the byte-pinned measure() of server_clock_measure_v2 over this
    folder's 241 transport), verified by clock241_v1.verify; single use is claimed by the executor."""
    import clock241_v1 as clock_tool
    return clock_tool.verify(input_dir(root, label, "clock"), label)''' + ex.t[b:]
    out["execute_delegated_action_v14.py"] = ex.write("execute_delegated_action_v14.py")
    # ---- preparer
    prep = Text(SRC / "prepare_rerun_v1.py")
    prep.swap('''    req = copy.deepcopy(c.json_pin(op["files"]["request_%s.json" % run]))''',
              '''    req = copy.deepcopy(c.site_rebase(c.json_pin(op["files"]["request_%s.json" % run])))''')
    prep.swap('''    pol = copy.deepcopy(c.json_pin(op["files"]["policy_%s.json" % run]))''',
              '''    pol = copy.deepcopy(c.site_rebase(c.json_pin(op["files"]["policy_%s.json" % run])))''')
    prep.swap('''    spec = copy.deepcopy(c.json_pin(op["files"]["task_spec.json"]))''',
              '''    spec = copy.deepcopy(c.site_rebase(c.json_pin(op["files"]["task_spec.json"])))''')
    out["prepare_rerun_v1.py"] = prep.write("prepare_rerun_v1.py")
    # tests and test tools that run on 241 with this profile
    for name in ("test_stage17r_v1.py", "test_classify_state_v1.py", "server_replay_rerun_v1.py", "test_watchdog_retry_v1.py",
                 "test_probe_descendants_v1.py", "test_readback_census_v1.py", "test_site_isolation_v1.py",
                 "test_batch_approval_v1.py", "test_batch_calls_v1.py"):
        shutil.copyfile(SRC / name, DST / name)
        out[name] = sha((DST / name).read_bytes())
    shutil.copyfile(SITE / "test_site241_v1.py", DST / "test_site241_v1.py")
    out["test_site241_v1.py"] = sha((DST / "test_site241_v1.py").read_bytes())
    sup = Text(SRC / "test_supervisor15_remote16_v1.py")
    sup.swap('''ROLES = ["/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_roles_d0_20261106_v1/D0",
         "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_roles_v0_20261106_v1/V0"]''',
             '''ROLES = [WORK + "/a4_roles_d0_20261106_v1/D0", WORK + "/a4_roles_v0_20261106_v1/V0"]  # 241 site''')
    # 241: the test bundle takes the 241 wire like the expected bundle (REPLACED); the copied 243 wire pins 243's WORK
    sup.swap('''            if replace and path.name in {"a4_detached_supervisor_v14.py", "a4_remote_stage_v17.py"}:''',
             '''            if replace and path.name in {"a4_detached_supervisor_v14.py", "a4_remote_stage_v17.py",
                                         "a4_action_wire_v3.py"}:''')
    sup.swap('''            shutil.copyfile(HERE / "a4_detached_supervisor_v15.py", bundle / "a4_detached_supervisor_v15.py")''',
             '''            shutil.copyfile(HERE / "a4_detached_supervisor_v15.py", bundle / "a4_detached_supervisor_v15.py")
            shutil.copyfile(HERE / "a4_action_wire_v3.py", bundle / "a4_action_wire_v3.py")  # 241 site wire''')
    out["test_supervisor15_remote16_v1.py"] = sup.write("test_supervisor15_remote16_v1.py")
    # ---- the integrated walk on 241: real probe, clock, VPN and monitor; CL125 reply record; fixtures to 241
    walk = Text(SRC / "walk_rerun_v3.py")
    walk.swap('''"""Integrated walk of the rerun chain with real server outputs (test only; policy COPY; code review rounds 1-2).''',
              '''"""Integrated walk of the rerun chain on 241 (site profile RERUN_V1_241; derived from walk_rerun_v3 by
derive_site241_v1.py): the probe, the clock measurement (clock241_v1), the VPN check and the monitor calls are real,
taken on 241 right before each executor call; the window lists CL125 with the user's reply record.

v3 notes follow. Integrated walk of the rerun chain with real server outputs (test only; policy COPY; code review rounds 1-2).''')
    walk.swap('''    return HERE / "test-evidence" / ("walk3_" + label)''', '''    return HERE / "test-evidence" / ("w241_" + label)''')
    walk.swap('''    window = {"schema": coexist.WINDOW_SCHEMA, "question_verbatim": coexist.window_question([coexist.CL107_JOB]),''',
              '''    cl125 = "task_CL125_formal_s20261007"
    reply_raw = (c.B3 / "POST_20261110_SITE241_V1" / "CL125_COEXISTENCE_USER_REPLY_V1.md").read_bytes()
    write(b / ("COEXISTENCE_%s_REPLY.md" % cl125), reply_raw)
    write(b / ("COEXISTENCE_%s_DECISION.json" % cl125), {
        "schema": coexist.RECORD_SCHEMA, "job_key": cl125, "other_mainline_reply_sha256": coexist.sha(reply_raw),
        "decided_by": "the user, answering for the other mainline (verbatim in the reply record)",
        "authorizes": "processes of job task_CL125_formal_s20261007 running and holding GPU memory on 241 (GPU1)"})
    window = {"schema": coexist.WINDOW_SCHEMA, "question_verbatim": coexist.window_question([cl125]),''')
    walk.swap('''"listed_gpu_jobs": [coexist.CL107_JOB]}''', '''"listed_gpu_jobs": [cl125]}''')
    walk.swap('''def run(label, i, vpn_label):''', '''def run(label, i, vpn_label, probe_label, clock_label):''')
    walk.swap('''    probe_root = synthetic_probe(w, "TESTPRB_" + tag)
    clock_root = synthetic_clock(w, "TESTCLK_" + tag)''', '''    probe_root, clock_root = ex.PROBES, ex.CLOCKS  # real 241 probe and clock records''')
    walk.swap('''    code = ex.main("readback%d" % i, str(review), "TESTPRB_" + tag, vpn_label, "TESTCLK_" + tag,''',
              '''    code = ex.main("readback%d" % i, str(review), probe_label, vpn_label, clock_label,''')
    walk.swap('''"run": lambda: run(sys.argv[2], sys.argv[3], sys.argv[4]),''',
              '''"run": lambda: run(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6]),''')
    walk.swap('''        code = monitor.test_main(w / "bindings", monitor_label, policy_path=w / "policy.json", root=monitor_root,
                                 popen=walk_transport())
        c.require(code == 0, "monitor call did not complete")''',
              '''        if not (monitor_root / ENTRY / monitor_label).is_dir():  # 241 walk: an executor attempt refused before gate
            # init (for example by its probe check) is repeated with the same completed monitor call (30 min cadence)
            code = monitor.test_main(w / "bindings", monitor_label, policy_path=w / "policy.json", root=monitor_root,
                                     popen=walk_transport())
            c.require(code == 0, "monitor call did not complete")''')
    out["walk241_v1.py"] = walk.write("walk241_v1.py")
    shutil.copyfile(SITE / "batch_call_v1.py", DST / "batch_call_v1.py")  # amendment v5.2 [R2-2, R3-1]
    out["batch_call_v1.py"] = sha((DST / "batch_call_v1.py").read_bytes())
    shutil.copyfile(SITE / "walk_batch241_v1.py", DST / "walk_batch241_v1.py")  # test-only progression walk
    out["walk_batch241_v1.py"] = sha((DST / "walk_batch241_v1.py").read_bytes())
    shutil.copyfile(SITE / "clock241_v1.py", DST / "clock241_v1.py")
    shutil.copyfile(SITE / "sup15_diag241_v1.py", DST / "sup15_diag241_v1.py")  # test-only diagnostic
    out["clock241_v1.py"] = sha((DST / "clock241_v1.py").read_bytes())
    for name, value in sorted(out.items()):
        print(value, name)


if __name__ == "__main__":
    sys.exit(main())
