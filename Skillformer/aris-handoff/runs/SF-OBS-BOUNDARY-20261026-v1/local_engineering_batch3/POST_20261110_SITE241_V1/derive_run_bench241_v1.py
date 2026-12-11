"""Derive run_bench241_v1.py from POST_20261108_DIAG_BATCH_V1/run_diag_sanity_v2.py by exact, asserted replacements
(test only). usage: python -I derive_run_bench241_v1.py"""
from pathlib import Path

SITE = Path(__file__).resolve().parent
src = SITE.parent / "POST_20261108_DIAG_BATCH_V1" / "run_diag_sanity_v2.py"
t = src.read_text(encoding="utf-8")


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:80])
    t = t.replace(old, new)


swap('''"""Build and start the server sanity mini-batch once, detached; read its report later (v2). Test only.''',
     '''"""Engineering benchmark on server 241 (test only; never a registered run): run_diag_sanity_v2 with 241 paths.

Derived from POST_20261108_DIAG_BATCH_V1/run_diag_sanity_v2.py by derive_run_bench241_v1.py. Differences:
- host 10.4.42.241 (site241_v1: the reviewed transport's options); root /home/thsxw/skillformer_obs_boundary_v1
  (HDD); env, D0/V0 role stores and codec-1 artifacts copied there from 243 by copy241_v1.sh (same relative layout);
- every 243 path in the raw request, policy and spec (prefix /mnt/disk1/thsxw/skillformer_obs_boundary_v1) is
  rewritten to the 241 root; contents and SHAs are unchanged;
- GPU0 only: CUDA_VISIBLE_DEVICES=<GPU0 UUID>, and a PATH shim `nvidia-smi -i <GPU0 UUID>` so the unchanged
  single-GPU checks see GPU0 only;
- mode `single` (lraw1001 alone) or `pair` (lraw1001 and qout1001); harness server_bench241_v1.py (sampler);
- the pre-check is a 241 read-only probe (site241_v1 probe) with Claude's CLEAR inspection.
---- original v2 notes follow ----
Build and start the server sanity mini-batch once, detached; read its report later (v2). Test only.''')
swap('''HERE = Path(__file__).resolve().parent
''', '''HERE = Path(__file__).resolve().parents[1] / "POST_20261108_DIAG_BATCH_V1"  # the sanity files' folder
''')
swap('''import first_d0_server_request_runner_v3 as transport  # noqa: E402''',
     '''import first_d0_server_request_runner_v3 as transport  # noqa: E402,F401
SITE = BATCH3 / "POST_20261110_SITE241_V1"
sys.path.insert(0, str(SITE))
import site241_v1 as site  # noqa: E402''')
swap('''BASE = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/selftests"
REMOTE_PY = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python"''',
     '''OLD_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
BASE = site.ROOT + "/selftests"
REMOTE_PY = site.ROOT + "/env/sf_server_cu128/bin/python"
SHIM = ("#!/bin/sh\\nexec /usr/bin/nvidia-smi -i %s \\"$@\\"\\n" % site.GPU0_UUID).encode("ascii")


def rebase(value):
    """Every 243 root path -> the same relative path under the 241 root; nothing else changes."""
    if isinstance(value, dict):
        return {k: rebase(v) for k, v in value.items()}
    if isinstance(value, list):
        return [rebase(v) for v in value]
    if isinstance(value, str) and value.startswith(OLD_ROOT + "/"):
        return site.ROOT + value[len(OLD_ROOT):]
    return value''')
swap('''       "stabilization_artifacts_v6.py": HERE, "server_diag_sanity_v2.py": HERE,''',
     '''       "stabilization_artifacts_v6.py": HERE, "server_bench241_v1.py": SITE,''')
swap('''RUNS = (("lraw1001", "L", "raw_waypoint"), ("qout1001", "Q", "output_only_frozen_D"))''',
     '''ALL_RUNS = (("lraw1001", "L", "raw_waypoint"), ("qout1001", "Q", "output_only_frozen_D"))
MODES = {"single": ALL_RUNS[:1], "pair": ALL_RUNS, "steps": ALL_RUNS[:1], "pair_steps": ALL_RUNS}
MODE_UPDATES = {"single": 200, "pair": 200, "steps": 1920, "pair_steps": 1920}  # steps: a validation every 96 updates, for the step rate
RUNS = ALL_RUNS''')
swap('''                      "updates": 200, "device": "cuda:0", "shared_resource_timing": True, "resume": False,''',
     '''                      "updates": MODE_UPDATES[runs_mode], "device": "cuda:0", "shared_resource_timing": True,
                      "resume": False,''')
swap('''def build(label):
    root = BASE + "/diagb_sanity_" + label''', '''def build(label, runs_mode):
    root = BASE + "/bench241_" + label''')
swap('''    raw_request = json.loads((DEPLOY / "DEPLOY_DRAFTS_V5/raw/training_request.json").read_bytes())
    raw_policy = json.loads((DEPLOY / "BINDINGS_V3/raw_task_policy.json").read_bytes())
    raw_spec = json.loads((DEPLOY / "BINDINGS_V3/raw_task_spec.json").read_bytes())''',
     '''    raw_request = rebase(json.loads((DEPLOY / "DEPLOY_DRAFTS_V5/raw/training_request.json").read_bytes()))
    raw_policy = rebase(json.loads((DEPLOY / "BINDINGS_V3/raw_task_policy.json").read_bytes()))
    raw_spec = rebase(json.loads((DEPLOY / "BINDINGS_V3/raw_task_spec.json").read_bytes()))
    files["shim/nvidia-smi"] = SHIM''')
swap('''    for run_id, variant, head in RUNS:''', '''    for run_id, variant, head in MODES[runs_mode]:''')
swap('''            attempt_id="diagb_sanity_%s_%s" % (label, run_id), calibration_stage="diagnostic",''',
     '''            attempt_id="bench241_%s_%s" % (label, run_id), calibration_stage="diagnostic",''')
swap('''def start(label, probe_label):''', '''def start(label, probe_label, runs_mode):''')
swap('''    probe = DEPLOY / "SERVER_PROBES" / probe_label''', '''    probe = SITE / "SITE241_CALLS" / probe_label''')
swap('''    folder = HERE / "SERVER_SANITY" / label''', '''    folder = SITE / "BENCH" / label''', count=2)
swap('''    root, tar, spec_sha, file_shas = build(label)''', '''    root, tar, spec_sha, file_shas = build(label, runs_mode)''')
swap('''              "user_approval_verbatim": ["VPN保持连接，你可以到服务器上测试，这样更有效。",
                                         "以后的测试如果是在服务器上面更管用更有效的话，你尽管跟我说，我都会保持VPN开启。我现在给你开绿灯"],''',
     '''              "user_approval_verbatim": ["可以，现在241上面跑一个短基准，看看瓶颈在哪里，然后再敲定数据分别放在哪个盘。",
                                         "数据采用服务器之间直传（另一主线也是这样子的）。"],
              "host": site.HOST, "gpu": site.GPU0_UUID, "runs_mode": runs_mode,''')
swap('''    code, _ = step(folder, record, "1_upload", transport.ssh_argv(upload), tar, 300)''',
     '''    code, _ = step(folder, record, "1_upload", site.argv(upload), tar, 300)''')
swap('''           "TMPDIR=%(r)s/tmp HOME=%(r)s/tmp OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 setsid nohup timeout -k 10 %(t)d "
           "%(py)s -I -B %(r)s/bundle/server_diag_sanity_v2.py main %(r)s/task/task_spec.json %(s)s %(d)d "''',
     '''           "chmod 755 shim/nvidia-smi; PATH=%(r)s/shim:/usr/bin:/bin CUDA_VISIBLE_DEVICES=%(g)s "
           "TMPDIR=%(r)s/tmp HOME=%(r)s/tmp OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 setsid nohup timeout -k 10 %(t)d "
           "%(py)s -I -B %(r)s/bundle/server_bench241_v1.py main %(r)s/task/task_spec.json %(s)s %(d)d "''')
swap('''           % {"r": root, "py": REMOTE_PY, "s": spec_sha, "t": BATCH_SECONDS + 600, "d": BATCH_SECONDS})
    code, out = step(folder, record, "2_start", transport.ssh_argv(run), None, 120)''',
     '''           % {"r": root, "py": REMOTE_PY, "s": spec_sha, "t": BATCH_SECONDS + 600, "d": BATCH_SECONDS,
              "g": site.GPU0_UUID})
    code, out = step(folder, record, "2_start", site.argv(run), None, 120)''')
swap('''    cmd = ("/bin/sh -c 'cd %(r)s || exit 97; echo ===REPORT; cat task/SANITY_REPORT.json 2>/dev/null; "''',
     '''    cmd = ("/bin/sh -c 'cd %(r)s || exit 97; echo ===REPORT; cat task/BENCH_REPORT.json 2>/dev/null; "
           "echo ===SAMPLES; tail -n 400 task/BENCH_SAMPLES.jsonl 2>/dev/null; "''')
swap('''    code, out = step(folder, record, "3_read%d" % n, transport.ssh_argv(cmd), None, 120)''',
     '''    code, out = step(folder, record, "3_read%d" % n, site.argv(cmd), None, 120)''')
swap('''    if mode == "start" and len(sys.argv) == 4:
        sys.exit(start(sys.argv[2], sys.argv[3]))''',
     '''    if mode == "start" and len(sys.argv) == 5 and sys.argv[4] in MODES:
        sys.exit(start(sys.argv[2], sys.argv[3], sys.argv[4]))''')
swap('''    raise SystemExit("usage: run_diag_sanity_v2.py start <label> <probe_label> | read <label>")''',
     '''    raise SystemExit("usage: run_bench241_v1.py start <label> <probe_label> {single|pair} | read <label>")''')
swap('''           "chmod 755 shim/nvidia-smi; PATH=%(r)s/shim:/usr/bin:/bin CUDA_VISIBLE_DEVICES=%(g)s "''',
     '''           "chmod 755 shim/nvidia-smi; PATH=%(r)s/shim:/usr/bin:/bin CUDA_VISIBLE_DEVICES=%(g)s BENCH_UPDATES=%(u)d "''')
swap('''              "g": site.GPU0_UUID})''', '''              "g": site.GPU0_UUID, "u": MODE_UPDATES[runs_mode]})''')
# evo trial (user 2026-11-10: "这23GB可以放evo里面，不过我们跑完之后要把他删掉。"): with BENCH_ROLES=evo, the two role
# stores are read from our copy on /mnt/evo (verified against the same manifests); everything else stays on /home
swap('''    if isinstance(value, str) and value.startswith(OLD_ROOT + "/"):
        return site.ROOT + value[len(OLD_ROOT):]
    return value''',
     '''    if isinstance(value, str) and value.startswith(OLD_ROOT + "/"):
        rel = value[len(OLD_ROOT):]
        if ROLE_ROOT != site.ROOT and rel.startswith(ROLE_DIRS):
            return ROLE_ROOT + rel
        return site.ROOT + rel
    return value''')
swap('''OLD_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"''',
     '''OLD_ROOT = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
EVO_ROLES = "/mnt/evo/thsxw/skillformer_obs_boundary_v1_data"
ROLE_DIRS = ("/a4_roles_d0_20261106_v1/", "/a4_roles_v0_20261106_v1/")
ROLE_ROOT = {"": site.ROOT, "evo": EVO_ROLES}[os.environ.get("BENCH_ROLES", "")]''')
swap('''    record = {"label": label, "probe": probe_label, "remote_root": root,''',
     '''    record = {"label": label, "probe": probe_label, "remote_root": root, "role_root": ROLE_ROOT,''')
swap('''import hashlib
import io''', '''import hashlib
import io
import os''')
(SITE / "run_bench241_v1.py").write_bytes(t.encode("utf-8"))
print("ok", len(t))
