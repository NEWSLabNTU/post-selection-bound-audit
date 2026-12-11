"""Derive the chain-s2e files (batch E) from the frozen chain-s2 files by asserted replacements: supervisor v17, remote
v18, accept v17, accept_evidence_v2, gate v26, runner v26, executor v16, bindings_s2_v2.
PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7 (design PASS CODEX_REVIEW_ATTEMPT20): only the pin cascade (stage v20, common
v26 and the new chain names), the batch-E row helper (common v26 batch_row) and the bindings' prepare v2 change.
usage: python -I -B derive_chain_s2e.py <CHAIN_S2 folder> <CHAIN_S2E folder>
"""
import hashlib
import sys
from pathlib import Path

SRC = {
    "a4_detached_supervisor_v16.py": "d67a8ccf14f5a07452e447e247c65bf18d41b862ae26e8fcfd2cea62a98ecba1",
    "a4_detached_remote_v17.py": "c7718e9897a6a094622c2577ab56219cab74379fd6ff83992085e2c0fbd5364c",
    "a4_detached_accept_v16.py": "d0d6afa8974284c4317aba75bb857fc82e49a8f187f49e1cfe8c86da6a9e5983",
    "accept_evidence_v1.py": "53cdf02fbc4a7e750974a4d2b505c7d8820a2ce382120c2f7ed79f2eeace8ca2",
    "a4_action_gate_v25.py": "1a872973cd5051d648504d552cf9ed7a247f8a0d2dac80c996b6f82d2f93f006",
    "a4_action_runner_v25.py": "4f8db69cec824ebbc2b7c0f2fa42b2a9bc1a1f645d4414487b26b9c812ea76f0",
    "execute_delegated_action_v15.py": "0abcc9f51fb9fffd1a3ebfd4d8defe837e932e4973fe491d5a0a2b94380181fe",
    "bindings_s2_v1.py": "2240fc66381ec74ae4e5683ef7a2d561a73d33110810b119f09774aadd975637",
}
OUT = {"a4_detached_supervisor_v16.py": "a4_detached_supervisor_v17.py",
       "a4_detached_remote_v17.py": "a4_detached_remote_v18.py",
       "a4_detached_accept_v16.py": "a4_detached_accept_v17.py",
       "accept_evidence_v1.py": "accept_evidence_v2.py",
       "a4_action_gate_v25.py": "a4_action_gate_v26.py",
       "a4_action_runner_v25.py": "a4_action_runner_v26.py",
       "execute_delegated_action_v15.py": "execute_delegated_action_v16.py",
       "bindings_s2_v1.py": "bindings_s2_v2.py"}
src_dir, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
HEADER = ('{name} (chain s2e, batch E; package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7, design PASS '
          'CODEX_REVIEW_ATTEMPT20).\nDerived from the frozen {old} ({sha8}..., chain s2, still serving the pre-U '
          'calibration batch) by\nP2B_BUILD_PARTS/derive_chain_s2e.py. Changes: {what}\nPredecessor text follows.\n\n')


def load(name):
    raw = (src_dir / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SRC[name], "not the frozen " + name
    text = raw.decode("utf-8")
    assert "\r\n" not in text
    return text


def swap(text, old, new, count=1):
    assert text.count(old) == count, (text.count(old), old[:100])
    return text.replace(old, new)


def head(text, name, what):
    new = OUT[name]
    header = HEADER.format(name=new[:-3], old=name[:-3], sha8=SRC[name][:8], what=what)
    if text.startswith('# -*- coding: utf-8 -*-\n"""'):
        return swap(text, '# -*- coding: utf-8 -*-\n"""', '# -*- coding: utf-8 -*-\n"""' + header)
    assert text.startswith('"""')
    return '"""' + header + text[3:]


files = {}
name = "a4_detached_supervisor_v16.py"
t = head(load(name), name, "the stage file is a4_remote_stage_v20.py and its batch result schema is "
                           "skillformer_stage2_batch_result_v3; nothing else.")
t = swap(t, 'STAGE_FILE = "a4_remote_stage_v19.py"', 'STAGE_FILE = "a4_remote_stage_v20.py"')
t = swap(t, 'summary.get("schema") == "skillformer_stage2_batch_result_v2"',
         'summary.get("schema") == "skillformer_stage2_batch_result_v3"')
files[name] = t

name = "a4_detached_remote_v17.py"
t = head(load(name), name, "supervisor v17 (import and the watchdog's bundle file); nothing else.")
t = swap(t, "import a4_detached_supervisor_v16 as sup\n", "import a4_detached_supervisor_v17 as sup\n")
t = swap(t, 'str(bundle / "a4_detached_supervisor_v16.py")', 'str(bundle / "a4_detached_supervisor_v17.py")')
files[name] = t

name = "a4_detached_accept_v16.py"
t = head(load(name), name, "imports common v26, remote v18 and supervisor v17; nothing else.")
t = swap(t, "import a4_action_common_v25 as c\n", "import a4_action_common_v26 as c\n")
t = swap(t, "import a4_detached_remote_v17 as remote\nimport a4_detached_supervisor_v16 as sup\n",
         "import a4_detached_remote_v18 as remote\nimport a4_detached_supervisor_v17 as sup\n")
files[name] = t

name = "accept_evidence_v1.py"
t = head(load(name), name, "imports common v26 and remote v18; nothing else.")
t = swap(t, "import a4_action_common_v25 as c\nimport a4_detached_remote_v17 as remote\n",
         "import a4_action_common_v26 as c\nimport a4_detached_remote_v18 as remote\n")
files[name] = t

name = "a4_action_gate_v25.py"
t = head(load(name), name, "common v26, runner v26, accept v17 and accept_evidence_v2; launch rows from common v26 "
                           "batch_row (the batch-E row of a run id) instead of calibration_row; nothing else.")
t = swap(t, "import a4_action_common_v25 as c  # noqa: E402\n", "import a4_action_common_v26 as c  # noqa: E402\n")
t = swap(t, '    return led, [(run["run_id"], c.calibration_row(run["run_id"]), requests[run["run_id"]], '
            'rulings.get(run["run_id"]))',
         '    return led, [(run["run_id"], c.batch_row(run["run_id"], requests), requests[run["run_id"]], '
         'rulings.get(run["run_id"]))')
t = swap(t, "import a4_action_runner_v25 as runner", "import a4_action_runner_v26 as runner", count=2)
t = swap(t, "        import a4_detached_accept_v16 as accept\n", "        import a4_detached_accept_v17 as accept\n")
t = swap(t, "    import accept_evidence_v1 as acceptor\n", "    import accept_evidence_v2 as acceptor\n")
files[name] = t

name = "a4_action_runner_v25.py"
t = head(load(name), name, "common v26, accept v17, accept_evidence_v2, the payload sources supervisor v17 and remote "
                           "v18; launch registration uses common v26 batch_row; nothing else.")
t = swap(t, "import a4_action_common_v25 as c  # noqa: E402\n", "import a4_action_common_v26 as c  # noqa: E402\n")
t = swap(t, "import a4_detached_accept_v16 as accept  # noqa: E402\nimport accept_evidence_v1 as evidence_accept  # noqa: E402\n",
         "import a4_detached_accept_v17 as accept  # noqa: E402\nimport accept_evidence_v2 as evidence_accept  # noqa: E402\n")
t = swap(t, '''    "a4_detached_supervisor_v16": HERE / "a4_detached_supervisor_v16.py",
    "a4_detached_remote_v17": HERE / "a4_detached_remote_v17.py",''',
         '''    "a4_detached_supervisor_v17": HERE / "a4_detached_supervisor_v17.py",
    "a4_detached_remote_v18": HERE / "a4_detached_remote_v18.py",''')
t = swap(t, 'led.register_launch(c.calibration_row(rid), requests[rid]["attempt_id"]',
         'led.register_launch(c.batch_row(rid, requests), requests[rid]["attempt_id"]')
files[name] = t

name = "execute_delegated_action_v15.py"
t = head(load(name), name, "chain s2e: common v26, gate v26 and runner v26 beside this file; method records under "
                           "EXECUTION_V16; nothing else.")
t = swap(t, "import a4_action_common_v25 as c  # noqa: E402", "import a4_action_common_v26 as c  # noqa: E402")
t = swap(t, 'GATE = HERE / "a4_action_gate_v25.py"\nRUNNER = HERE / "a4_action_runner_v25.py"',
         'GATE = HERE / "a4_action_gate_v26.py"\nRUNNER = HERE / "a4_action_runner_v26.py"')
t = swap(t, 'HERE / "EXECUTION_V15"', 'HERE / "EXECUTION_V16"')
files[name] = t

name = "bindings_s2_v1.py"
t = head(load(name), name, "common v26 and prepare_step2_v2 (a batch-E batch of one segment); the plan folder kind "
                           "a4_s2e_plan; the launch request names the segment and max_parallel; nothing else.")
t = swap(t, "import a4_action_common_v25 as c  # noqa: E402", "import a4_action_common_v26 as c  # noqa: E402")
t = swap(t, "    import prepare_step2_v1 as prep\n", "    import prepare_step2_v2 as prep\n")
t = swap(t, '{"kind": "a4_s2u_plan", "files": plan_files}', '{"kind": "a4_s2e_plan", "files": plan_files}')
t = swap(t, '''                     "calibration is serial (max_parallel 1); prepare manifest %s" % digest(files["PREPARE_MANIFEST.json"])]''',
         '''                     "segment %s; max_parallel %d; prepare manifest %s" % (manifest["segment"], spec["max_parallel"],
                                                                            digest(files["PREPARE_MANIFEST.json"]))]''')
files[name] = t

for name, text in files.items():
    path = out_dir / OUT[name]
    path.write_bytes(text.encode("utf-8"))
    print(OUT[name], hashlib.sha256(text.encode("utf-8")).hexdigest())
