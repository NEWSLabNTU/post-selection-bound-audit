# -*- coding: utf-8 -*-
"""Derive the 241 site profile of the rerun chain: POST_20261110_FORMAL_CHAIN_V1/RERUN_V1_241/ (SITE241_PROFILE_PLAN_V1).

Every file is either a byte copy of RERUN_V1/ or a copy with exact, asserted replacements of site constants; the
only logic added is `site_rebase` (original WORK -> this site's WORK, applied to the original batch's plans and the
policy's role-store and codec-1 records before the existing exact comparisons) and the 241 clock check. Site files:
a4_action_wire_v3.py (WORK), first_d0_server_request_runner_v3.py (HOST), readonly_server_probe_v2.py (GPU0 by UUID,
shim check), clock241_v1.py (new). Prints the SHA-256 of every output.

v2 (2026-11-12, user: "改" = read the role stores from evo): qraw1002 on 241 is disk-bound (HDD, D state, GPU0 idle,
~810-900 updates/h); a page-cache warmer did not hold D0 in cache. The two role stores have byte-identical copies on
the NVMe /mnt/evo/thsxw/skillformer_obs_boundary_v1_data (made 2026-11-10 with the user's consent, re-verified
2026-11-12: 4 manifests, 5219 files, 23.8 GB, no mismatch, no missing file). Added logic, all in the 241 profile:
- common: `evo_roles` maps paths inside the two role stores under WORK to the same relative path under EVO_DATA;
  a launch plan's role stores may be the original (WORK) ones or their evo images; with the evo images the
  request's role-manifest paths must be the evo images too (orig_req mapped the same way); the policy's role-store
  record is accepted in either form; a batch member's launch plan is rebuilt with the evo images;
- prepare: new controls and launch plans use the evo images;
- remote v16: a role root whose grandparent is EVO_DATA must be exactly one of the two real (store, role) pairs and
  free of symlinks (resolve() == path); every other role root keeps the unchanged own_root check.
Amendment v5.5 (2026-11-12, user: "同意，提前停掉"): the attempt a4_dr_qraw1002 (k = 1) is voided for an
infrastructure failure (HDD I/O contention) once it is terminal by its readback; common `voided` and its two uses in
check_reservation, and amended_state's contact accounting, which still re-verifies the voided readback in full.
Amendment v5.6 (2026-11-13, USER_DELEGATION_20261113_V1.md): a batch approval of schema
skillformer_rerun_batch_delegation_v1 rests on the user's pinned delegation ("然后你自己帮我批准"): Claude approves
on the user's behalf, the request is labelled 用户委托代理批准, and it is made after the delegation and before its
32 h window ends; every other check of check_batch_approval is unchanged.
Nothing else changes. Plans pin the chain SHA, so plans made under v1 (qraw1002's LIVE3 plans) are refused by the v2
code: run this into RERUN_V1_241 only after amended_state shows qraw1002 terminal, and keep a copy of the v1 folder.
Review: API_REVIEW_ATTEMPT9 (BLOCK on launch evidence; the real loader was then run on the evo copies, see
POST_20261112_EVO241_V1/evo_load_check_20261112.log) and the round after it.
usage: python -I derive_site241_v2.py [--dst <folder>]   (default: RERUN_V1_241; a staging folder for review)
"""
import hashlib
import shutil
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent
B3 = SITE.parent
SRC = B3 / "POST_20261110_FORMAL_CHAIN_V1" / "RERUN_V1"
DST = B3 / "POST_20261110_FORMAL_CHAIN_V1" / "RERUN_V1_241"
if len(sys.argv) == 3 and sys.argv[1] == "--dst":  # v2: staging output for review before replacing the live profile
    DST = Path(sys.argv[2]).resolve()
elif len(sys.argv) != 1:
    raise SystemExit("usage: python -I derive_site241_v2.py [--dst <folder>]")
TOOLS = B3.parents[2] / "tools"
OLD_WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
NEW_WORK = "/home/thsxw/skillformer_obs_boundary_v1"
GPU0 = "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f"
SHIM = ('#!/bin/sh\nexec /usr/bin/nvidia-smi -i %s "$@"\n' % GPU0).encode("ascii")
SHIM_SHA = hashlib.sha256(SHIM).hexdigest()
COPIES = ("a4_action_gate_v24.py", "a4_detached_accept_v15.py",
          "a4_detached_supervisor_v15.py", "a4_remote_stage_v17r.py", "classify_attempt_v1.py",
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
    # v2 (2026-11-12): the role stores' verified evo copies
    common.swap('''    if isinstance(value, str) and value.startswith(ORIGINAL_WORK + "/"):
        return WORK + value[len(ORIGINAL_WORK):]
    return value
''', '''    if isinstance(value, str) and value.startswith(ORIGINAL_WORK + "/"):
        return WORK + value[len(ORIGINAL_WORK):]
    return value


EVO_DATA = "/mnt/evo/thsxw/skillformer_obs_boundary_v1_data"  # 241 (2026-11-12): verified copies of the role stores
EVO_ROLE_DIRS = ("a4_roles_d0_20261106_v1", "a4_roles_v0_20261106_v1")


def evo_roles(value):
    """241 (2026-11-12, user: read the role stores from evo): every path inside one of the two role stores under
    this WORK -> the same relative path under EVO_DATA (byte-identical, manifest-verified copies); nothing else."""
    if isinstance(value, dict):
        return {k: evo_roles(v) for k, v in value.items()}
    if isinstance(value, list):
        return [evo_roles(v) for v in value]
    if isinstance(value, str):
        for name in EVO_ROLE_DIRS:
            if value.startswith(WORK + "/" + name + "/"):
                return EVO_DATA + value[len(WORK):]
    return value


# amendment v5.5 (2026-11-12): the one voided attempt (infrastructure failure), pinned to the amendment text
VOID_AMENDMENT = B3 / "POST_20261110_FORMAL_CHAIN_V1" / "AMENDMENT_V55_VOID_QRAW1002_K1_V1.md"
VOID_AMENDMENT_SHA = "2f28cafdd48a269a860c904fe09a90010257e1bfd045d4f2e5856894d682c79d"
VOIDED_ENTRIES = frozenset({"a4_dr_qraw1002"})


def voided(entry, state):
    """Amendment v5.5: only a4_dr_qraw1002, and only once terminal (released by a readback). The amendment text is
    checked against its pin each time a void applies (not at import: server test trees hold no project documents)."""
    if entry in VOIDED_ENTRIES and state in {"TERMINAL_BATCH", "TERMINAL_CERTIFIED_NO_RUN_EVIDENCE"}:
        require(sha(VOID_AMENDMENT) == VOID_AMENDMENT_SHA, "amendment v5.5 text differs from its pin")
        return True
    return False
''')
    common.swap('''    others = {k: v for k, v in found.items() if k != identity["k"]}
''', '''    others = {k: v for k, v in found.items() if k != identity["k"] and not voided(*v)}  # amendment v5.5
''')
    common.swap('''                and all(state in NO_CONTACT for _, state in found.values()),''',
                '''                and all(state in NO_CONTACT or voided(e, state) for e, state in found.values()),  # v5.5''')
    # amendment v5.6 (2026-11-13): the user's delegated approval of batches
    common.swap('''PREAPPROVAL_MAX_HOURS = 24
''', '''PREAPPROVAL_MAX_HOURS = 24
# amendment v5.6 (2026-11-13, USER_DELEGATION_20261113_V1.md): the user's delegation; Claude approves a batch on the
# user's behalf, labelled 用户委托代理批准, for requests made after the delegation and before its 32 h window ends
BATCH_DELEGATION_SCHEMA = "skillformer_rerun_batch_delegation_v1"
DELEGATION_FILE = "POST_20261110_SITE241_V1/USER_DELEGATION_20261113_V1.md"
DELEGATION_SHA = "4a734441a926250a41bb2d74e8d5a807093413298f769efb09620b03f09b5c1f"
DELEGATION_VERBATIM = ("你一直按你原来的计划一直推进下去，不用等我，复审直接调用API发给fable-5.2复审，然后你自己帮我批准，"
                       "反正就是一直不要停止地推进下去，一直推进到不能推进为止")
DELEGATION_AT = "2026-11-12T20:00:00+00:00"  # arrived before 20:02:09Z by the local clock; the earlier bound is kept
DELEGATION_UNTIL = "2026-11-14T04:00:00+00:00"  # the user's 32 h window from the delegation
DELEGATION_LABEL = "用户委托代理批准"
''')
    common.swap('''    pre = isinstance(record, dict) and record.get("schema") == BATCH_PREAPPROVAL_SCHEMA''',
                '''    pre = isinstance(record, dict) and record.get("schema") in (BATCH_PREAPPROVAL_SCHEMA, BATCH_DELEGATION_SCHEMA)''')
    common.swap('''    require(record["schema"] in (BATCH_APPROVAL_SCHEMA, BATCH_PREAPPROVAL_SCHEMA), "batch approval schema differs")''',
                '''    require(record["schema"] in (BATCH_APPROVAL_SCHEMA, BATCH_PREAPPROVAL_SCHEMA, BATCH_DELEGATION_SCHEMA),
            "batch approval schema differs")''')
    common.swap('''    if pre:  # v5.3: the pinned standing pre-approval, given before the request, within PREAPPROVAL_MAX_HOURS
''', '''    if pre and record["schema"] == BATCH_DELEGATION_SCHEMA:  # v5.6: Claude approves on the user's behalf
        pin_ = record["preapproval"]
        require(isinstance(pin_, dict) and str(pin_.get("path", "")).replace(chr(92), "/").endswith(DELEGATION_FILE)
                and pin_.get("sha256") == DELEGATION_SHA, "the batch delegation is not the user's pinned message")
        raw = read_pin(pin_).decode("utf-8")
        require(record["user_reply_verbatim"] == DELEGATION_VERBATIM and DELEGATION_VERBATIM in raw
                and record["replied_at_utc"] == DELEGATION_AT, "the delegation text or time differs")
        require(DELEGATION_LABEL in text.split(APPROVAL_MARKER)[1],
                "the approval is not labelled as the user's delegated approval")
        require(replied < asked <= (at or now()) and asked <= instant(DELEGATION_UNTIL),
                "the request is not within the delegation's period")
    elif pre:  # v5.3: the pinned standing pre-approval, given before the request, within PREAPPROVAL_MAX_HOURS
''')
    common.swap('''    require(payload["role_stores"] == op["role_stores"] and payload["codec_task"] == op["codec_task"],
            "role stores and codec-1 producer must be the original batch's")''',
                '''    evo = payload["role_stores"] == evo_roles(op["role_stores"])  # 241 (2026-11-12): the evo role copies
    require((evo or payload["role_stores"] == op["role_stores"]) and payload["codec_task"] == op["codec_task"],
            "role stores and codec-1 producer must be the original batch's")''')
    common.swap('''    orig_req = site_rebase(json_pin(op["files"]["request_%s.json" % run_id]))
''', '''    orig_req = site_rebase(json_pin(op["files"]["request_%s.json" % run_id]))
    if evo:  # 241 (2026-11-12): the request's role-manifest paths follow the plan's role stores
        orig_req = evo_roles(orig_req)
''')
    common.swap('''                and site_rebase(role.get("role_store")) == {"root": item["root"], "manifests": item["manifests"]},''',
                '''                and {"root": item["root"], "manifests": item["manifests"]} in (
                    site_rebase(role.get("role_store")), evo_roles(site_rebase(role.get("role_store")))),  # 241 evo''')
    common.swap('''                          "role_stores": launch["payload"]["role_stores"], "codec_task": launch["payload"]["codec_task"],
                          "files": plan["payload"]["files"], "manifest": plan["payload"]["manifest"]})''',
                '''                          "role_stores": evo_roles(launch["payload"]["role_stores"]),  # 241 evo (2026-11-12)
                          "codec_task": launch["payload"]["codec_task"],
                          "files": plan["payload"]["files"], "manifest": plan["payload"]["manifest"]})''')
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
    prep.swap('''    req = copy.deepcopy(c.site_rebase(c.json_pin(op["files"]["request_%s.json" % run])))''',
              '''    req = copy.deepcopy(c.evo_roles(c.site_rebase(c.json_pin(op["files"]["request_%s.json" % run]))))  # 241 evo''')
    prep.swap('''                        "role_stores": launch["payload"]["role_stores"], "codec_task": launch["payload"]["codec_task"],
                        "files": files, "manifest": manifest_pin})''',
              '''                        "role_stores": c.evo_roles(launch["payload"]["role_stores"]),  # 241 evo (2026-11-12)
                        "codec_task": launch["payload"]["codec_task"], "files": files, "manifest": manifest_pin})''')
    out["prepare_rerun_v1.py"] = prep.write("prepare_rerun_v1.py")
    # ---- amended_state (amendment v5.5): a voided attempt leaves the contact set after a full re-verification
    am = Text(SRC / "amended_state_v1.py")
    am.swap('''            contact = {k: v for k, v in found.items() if v[1] in c.CONTACT}
            if len(contact) > 1:''', '''            contact = {k: v for k, v in found.items() if v[1] in c.CONTACT}
            for k_void, (v_entry, v_state) in sorted(contact.items()):  # amendment v5.5: the voided attempt
                if not c.voided(v_entry, v_state):
                    continue
                v_names = tasks[v_entry]
                v_terminal = policy[v_entry].get("terminal_by_readback") or {}
                if not v_names or v_terminal.get("readback_entry") != v_names[-1]:
                    return finish("REPORT_USER", reason="voided %s was released by %s, not by its last readback"
                                  % (v_entry, v_terminal.get("readback_entry")))
                v_broken = readback_chain_ok(policy, v_entry, v_names, record_root)
                if v_broken:
                    return finish("REPORT_USER", reason="voided readback sequence not admissible: " + v_broken)
                try:
                    v_report = classify_attempt(policy_path, v_names[-1])
                    v_class = v_report["runs"][run]["class"]
                    v_flags = v_report["runs"][run].get("report_user", [])
                except (ValueError, KeyError, TypeError, OSError) as exc:
                    return finish("REPORT_USER", reason="voided readback %s does not re-verify: %s"
                                  % (v_names[-1], str(exc)[:200]))
                if v_terminal.get("outcome") is None or v_report.get("outcome") != v_terminal.get("outcome"):
                    return finish("REPORT_USER", reason="terminal registration of voided %s differs" % v_entry)
                v_nc = v_report["runs"][run].get("N_c")
                v_bound = (v_report["runs"][run].get("tail") or {}).get("bound_updates")
                if v_class in {"PASS", "DEFINITE_FAIL"} or not (  # v5.5 premise: provably short of H, by the
                        type(v_nc) is int and type(v_bound) is int and v_nc >= 0 and v_bound >= 0  # classifier's own
                        and v_nc + v_bound < c.UPDATES):                                         # N_c and tail bound
                    return finish("REPORT_USER", reason="voided %s is not provably short of H or is decided (class %s, "
                                  "N_c %s, bound %s); amendment v5.5 premise fails" % (v_entry, v_class, v_nc, v_bound))
                row.setdefault("voided", []).append({
                    "entry": v_entry, "readback": v_names[-1], "class": v_class, "report_user": v_flags,
                    "amendment_sha256": c.VOID_AMENDMENT_SHA})
                del contact[k_void]
            if len(contact) > 1:''')
    am.swap('''                        report = classify.classify(policy_path, released)''',
            '''                        report = classify_attempt(policy_path, released)  # v2: frozen v1 route''')
    am.swap('''import classify_attempt_v1 as classify  # noqa: E402
''', '''import classify_attempt_v1 as classify  # noqa: E402

# v2 (2026-11-13): plans pin the chain SHA, so a readback made under the v1 chain (qraw1002 k = 1) cannot be
# re-verified by v2 code; it is classified by the frozen, byte-identical v1 classifier in the frozen v1 profile
# RERUN_V1_241F, in its own process (as the original readback is in RERUN_V1). Everything else uses this chain.
FROZEN_V1 = c.HERE.parent / "RERUN_V1_241F"
FROZEN_V1_CHAIN_DIGEST = "3e21fef307099d9cc0ed3feec65e2e61963f1f4aa9f02f72550e5a05dee50c46"
FROZEN_V1_CLASSIFIER_SHA = "d7f2b56ff161f9a597d906833df889bcec5d8c2a46e356a970832eca1947129d"


def classify_attempt(policy_path, readback):
    import hashlib
    import subprocess
    import tempfile
    chain = (json.loads(Path(policy_path).read_bytes()).get(readback) or {}).get("chain_sha256")
    if not (isinstance(chain, dict) and hashlib.sha256(c.canonical(chain)).hexdigest() == FROZEN_V1_CHAIN_DIGEST):
        return classify.classify(policy_path, readback)
    verifier = FROZEN_V1 / "classify_attempt_v1.py"
    c.require(hashlib.sha256(verifier.read_bytes()).hexdigest() == FROZEN_V1_CLASSIFIER_SHA,
              "the frozen v1 classifier differs from its pin")
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "v1_report.json"
        try:
            done = subprocess.run([sys.executable, "-I", "-B", str(verifier), str(Path(policy_path).resolve()), readback,
                                   str(out)], capture_output=True, timeout=900, cwd=str(FROZEN_V1))
        except subprocess.TimeoutExpired:
            raise ValueError("frozen v1 re-verification timed out")
        c.require(done.returncode == 0, "frozen v1 re-verification failed: "
                  + done.stderr.decode("utf-8", "replace")[-1500:])
        return json.loads(out.read_bytes())
''')
    out["amended_state_v1.py"] = am.write("amended_state_v1.py")
    # ---- remote v16 (v2, 2026-11-12): the evo role copies
    rem = Text(SRC / "a4_detached_remote_v16.py")
    rem.swap('''    for path in map(Path, config["role_roots"]):
        base.own_root(str(path.parent))''',
             '''    for path in map(Path, config["role_roots"]):
        if str(path.parent.parent) == "/mnt/evo/thsxw/skillformer_obs_boundary_v1_data":  # 241 evo copies (2026-11-12)
            proc.require((path.parent.name, path.name) in (("a4_roles_d0_20261106_v1", "D0"),
                                                           ("a4_roles_v0_20261106_v1", "V0"))
                         and path.resolve() == path, "evo role root or symlink differs")
        else:
            base.own_root(str(path.parent))''')
    out["a4_detached_remote_v16.py"] = rem.write("a4_detached_remote_v16.py")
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
