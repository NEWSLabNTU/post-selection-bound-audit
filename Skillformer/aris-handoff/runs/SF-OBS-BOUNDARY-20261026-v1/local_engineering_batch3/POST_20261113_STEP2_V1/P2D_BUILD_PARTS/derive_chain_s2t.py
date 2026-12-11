"""Derive chain s2t (the amendment v6.2 calibration continuation; package 2d) from the frozen chain s2 files by asserted
replacements: common v25t (the v6.2 cap rule, ledger v1t, prepare v1t, stage v19t), supervisor v16t, remote v17t,
accept v16t, accept_evidence_v1t, gate v25t, runner v25t, executor v15t, bindings_s2_v1t (import and pin cascade).
PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 3.5 (design PASS CODEX_REVIEW_ATTEMPT32). Chain s2 stays frozen.
usage: python -I -B derive_chain_s2t.py <CHAIN_S2 folder> <CHAIN_S2T folder>
"""
import hashlib
import sys
from pathlib import Path

SRC = {
    "a4_action_common_v25.py": "472bf150550a788fbf6f6cd73a308a08e36933dfb8dc530b8c50ae68f75b0014",
    "a4_detached_supervisor_v16.py": "d67a8ccf14f5a07452e447e247c65bf18d41b862ae26e8fcfd2cea62a98ecba1",
    "a4_detached_remote_v17.py": "c7718e9897a6a094622c2577ab56219cab74379fd6ff83992085e2c0fbd5364c",
    "a4_detached_accept_v16.py": "d0d6afa8974284c4317aba75bb857fc82e49a8f187f49e1cfe8c86da6a9e5983",
    "accept_evidence_v1.py": "53cdf02fbc4a7e750974a4d2b505c7d8820a2ce382120c2f7ed79f2eeace8ca2",
    "a4_action_gate_v25.py": "1a872973cd5051d648504d552cf9ed7a247f8a0d2dac80c996b6f82d2f93f006",
    "a4_action_runner_v25.py": "4f8db69cec824ebbc2b7c0f2fa42b2a9bc1a1f645d4414487b26b9c812ea76f0",
    "execute_delegated_action_v15.py": "0abcc9f51fb9fffd1a3ebfd4d8defe837e932e4973fe491d5a0a2b94380181fe",
    "bindings_s2_v1.py": "2240fc66381ec74ae4e5683ef7a2d561a73d33110810b119f09774aadd975637",
}
OUT = {"a4_action_common_v25.py": "a4_action_common_v25t.py",
       "a4_detached_supervisor_v16.py": "a4_detached_supervisor_v16t.py",
       "a4_detached_remote_v17.py": "a4_detached_remote_v17t.py",
       "a4_detached_accept_v16.py": "a4_detached_accept_v16t.py",
       "accept_evidence_v1.py": "accept_evidence_v1t.py",
       "a4_action_gate_v25.py": "a4_action_gate_v25t.py",
       "a4_action_runner_v25.py": "a4_action_runner_v25t.py",
       "execute_delegated_action_v15.py": "execute_delegated_action_v15t.py",
       "bindings_s2_v1.py": "bindings_s2_v1t.py"}
src_dir, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
HEADER = ('{name} (chain s2t: the amendment v6.2 calibration continuation; package 2d, 2026-11-15; '
          'PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 3.5, design PASS CODEX_REVIEW_ATTEMPT32).\nDerived from the frozen '
          '{old} ({sha8}..., chain s2, frozen) by P2D_BUILD_PARTS/derive_chain_s2t.py.\nChanges: {what}\n'
          'Predecessor text follows.\n\n')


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
    header = HEADER.format(name=OUT[name][:-3], old=name[:-3], sha8=SRC[name][:8], what=what)
    if text.startswith('# -*- coding: utf-8 -*-\n"""'):
        return swap(text, '# -*- coding: utf-8 -*-\n"""', '# -*- coding: utf-8 -*-\n"""' + header)
    assert text.startswith('"""')
    return '"""' + header + text[3:]


files = {}
# ---------------------------------------------------------------------------------------------------- common v25t
name = "a4_action_common_v25.py"
t = head(load(name), name, """the calibration continuation of amendment v6.2:
- the cap rule (design V2 section 3.4, both directions) replaces the single 6 h check: a batch with any row in V62_ROWS
  (ucal_out_1001/1002/1003) consists only of those rows, every run has limits.seconds exactly 36,000, and the pinned
  prepare config pins the confirmed amendment v6.2 V2 text (SHA 1a44d42b...); any other batch keeps at most 6 h;
- chain files: common/gate/runner v25t, supervisor v16t, remote v17t, accept v16t, accept_evidence_v1t, executor v15t,
  attempt_ledger_v1t, prepare_step2_v1t, stage v19t and the schema/gates t modules (the P2D folder first on the path);
  the bundle replaces stage v19 / supervisor v16 by stage v19t / supervisor v16t and carries stage v19t's closure;
  the server command forms name them;
- the ledger is attempt_ledger_v1t (the extension record travels in the frozen snapshot's rulings).
Everything else is v25's.""")
t = swap(t, 'P1 = B3 / "POST_20261110_FORMAL_CHAIN_V1"\n', 'P1 = B3 / "POST_20261110_FORMAL_CHAIN_V1"\nP2D = STEP2 / "P2D"\n')
t = swap(t, 'sys.path[:0] = [str(HERE), str(STEP2), str(SITE241), str(P1), str(DIAG)]',
         'sys.path[:0] = [str(HERE), str(P2D), str(STEP2), str(SITE241), str(P1), str(DIAG)]')
t = swap(t, 'RUN_SECONDS_MAX = 6 * 3600  # user, 2026-11-09: a run\'s hard cap at most 6 h\n',
         '''RUN_SECONDS_MAX = 6 * 3600  # user, 2026-11-09: a run's hard cap at most 6 h
V62_ROWS = frozenset({"ucal_out_1001", "ucal_out_1002", "ucal_out_1003"})  # v25t: amendment v6.2 section 2 item 1
V62_SECONDS = 36000  # v25t: T_out (amendment v6.2 section 2 item 2)
V62_EXCERPT_SHA256 = "1a44d42beb3de0dd05ef0f408085d9b1f5eb77f99f782bad6002fd3d79c8a4e4"  # v25t: the confirmed V2 text
''')
t = swap(t, '''CHAIN_FILES = {"a4_detached_supervisor_v16.py": HERE, "a4_detached_remote_v17.py": HERE,
               "a4_detached_accept_v16.py": HERE, "accept_evidence_v1.py": HERE, "a4_action_common_v25.py": HERE,
               "a4_action_gate_v25.py": HERE, "a4_action_runner_v25.py": HERE, "execute_delegated_action_v15.py": HERE,
               "attempt_ledger_v1.py": STEP2, "step2_entries_v1.py": STEP2, "prepare_step2_v1.py": STEP2,
               "a4_remote_stage_v19.py": P1}
CLOSURE_FOLDERS = (P1,''', '''CHAIN_FILES = {"a4_detached_supervisor_v16t.py": HERE, "a4_detached_remote_v17t.py": HERE,
               "a4_detached_accept_v16t.py": HERE, "accept_evidence_v1t.py": HERE, "a4_action_common_v25t.py": HERE,
               "a4_action_gate_v25t.py": HERE, "a4_action_runner_v25t.py": HERE, "execute_delegated_action_v15t.py": HERE,
               "attempt_ledger_v1t.py": P2D, "e_attempt_schema_v1t.py": P2D, "eng_gates_v2t.py": P2D,
               "step2_entries_v1.py": STEP2, "prepare_step2_v1t.py": P2D, "a4_remote_stage_v19t.py": P2D}
CLOSURE_FOLDERS = (P2D, P1,''')
t = swap(t, '''    import a4_remote_stage_v19 as stage  # P1 is on the path through STEP2 tools; the reviewed stage v19''',
         '''    import a4_remote_stage_v19t as stage  # v25t: P2D is first on the path; the stage of chain s2t''')
t = swap(t, "stage v19 REVIEWED closure file", "stage v19t REVIEWED closure file")
t = swap(t, "no local source with stage v19's reviewed bytes", "no local source with stage v19t's reviewed bytes")
t = swap(t, "template bundle and stage v19 closure differ on", "template bundle and stage v19t closure differ on")
t = swap(t, '''    files["a4_remote_stage_v19.py"] = {"path": str(P1 / "a4_remote_stage_v19.py"),
                                       "sha256": sha(P1 / "a4_remote_stage_v19.py")}
    files["a4_detached_supervisor_v16.py"] = {"path": str(HERE / "a4_detached_supervisor_v16.py"),
                                              "sha256": sha(HERE / "a4_detached_supervisor_v16.py")}''',
         '''    files["a4_remote_stage_v19t.py"] = {"path": str(P2D / "a4_remote_stage_v19t.py"),
                                        "sha256": sha(P2D / "a4_remote_stage_v19t.py")}
    files["a4_detached_supervisor_v16t.py"] = {"path": str(HERE / "a4_detached_supervisor_v16t.py"),
                                               "sha256": sha(HERE / "a4_detached_supervisor_v16t.py")}''')
t = swap(t, "    import prepare_step2_v1 as prep\n", "    import prepare_step2_v1t as prep  # v25t\n")
t = swap(t, '''        require(requests[rid]["limits"]["seconds"] <= RUN_SECONDS_MAX
                and requests[rid]["limits"]["output_bytes"] == RUN_OUTPUT_BYTES''',
         '''        require(requests[rid]["limits"]["output_bytes"] == RUN_OUTPUT_BYTES''')
t = swap(t, '''        instant(auths[rid]["expires_at"])
    return spec, requests, auths''', '''        instant(auths[rid]["expires_at"])
    v62_cap_rule(prep["config"], spec, requests)  # v25t
    return spec, requests, auths


def v62_cap_rule(config_pin, spec, requests):
    """v25t (design V2 section 3.4): the v6.2 output rows run alone at exactly 36,000 s with the confirmed v6.2 text
    pinned in the prepare config; every other batch keeps the 6 h cap and no v62 pin."""
    config = json_pin(config_pin, canonical_required=False)
    rids = {run["run_id"] for run in spec["runs"]}
    seconds = {requests[rid]["limits"]["seconds"] for rid in rids}
    v62 = config.get("v62")
    if rids & V62_ROWS:
        require(rids <= V62_ROWS and seconds == {V62_SECONDS} and isinstance(v62, dict)
                and v62.get("sha256") == V62_EXCERPT_SHA256 and digest(read_pin(v62)) == V62_EXCERPT_SHA256,
                "the amendment v6.2 rows run alone at exactly 36,000 s with the confirmed v6.2 text pinned")
    else:
        require(v62 is None and max(seconds) <= RUN_SECONDS_MAX,
                "a batch without the amendment v6.2 rows keeps the 6 h cap and no v62 pin")''')
t = swap(t, "    import attempt_ledger_v1 as L\n", "    import attempt_ledger_v1t as L  # v25t\n")
t = swap(t, r'''a4_detached_supervisor_v16\.py watchdog''', r'''a4_detached_supervisor_v16t\.py watchdog''')
t = swap(t, r'''a4_detached_supervisor_v16\.py supervise''', r'''a4_detached_supervisor_v16t\.py supervise''')
t = swap(t, r'''a4_remote_stage_v19\.py batch''', r'''a4_remote_stage_v19t\.py batch''')
t = swap(t, r'''a4_remote_stage_v19\.py run-one''', r'''a4_remote_stage_v19t\.py run-one''')
files[name] = t

name = "a4_detached_supervisor_v16.py"
t = head(load(name), name, "the stage file is a4_remote_stage_v19t.py; nothing else.")
t = swap(t, 'STAGE_FILE = "a4_remote_stage_v19.py"', 'STAGE_FILE = "a4_remote_stage_v19t.py"')
files[name] = t

name = "a4_detached_remote_v17.py"
t = head(load(name), name, "supervisor v16t (import and the watchdog's bundle file); nothing else.")
t = swap(t, "import a4_detached_supervisor_v16 as sup\n", "import a4_detached_supervisor_v16t as sup\n")
t = swap(t, 'str(bundle / "a4_detached_supervisor_v16.py")', 'str(bundle / "a4_detached_supervisor_v16t.py")')
files[name] = t

name = "a4_detached_accept_v16.py"
t = head(load(name), name, "imports common v25t, remote v17t and supervisor v16t; nothing else.")
t = swap(t, "import a4_action_common_v25 as c\n", "import a4_action_common_v25t as c\n")
t = swap(t, "import a4_detached_remote_v17 as remote\nimport a4_detached_supervisor_v16 as sup\n",
         "import a4_detached_remote_v17t as remote\nimport a4_detached_supervisor_v16t as sup\n")
files[name] = t

name = "accept_evidence_v1.py"
t = head(load(name), name, "imports common v25t and remote v17t; nothing else.")
t = swap(t, "import a4_action_common_v25 as c\nimport a4_detached_remote_v17 as remote\n",
         "import a4_action_common_v25t as c\nimport a4_detached_remote_v17t as remote\n")
files[name] = t

name = "a4_action_gate_v25.py"
t = head(load(name), name, "common v25t, runner v25t, accept v16t and accept_evidence_v1t; nothing else.")
t = swap(t, "import a4_action_common_v25 as c  # noqa: E402\n", "import a4_action_common_v25t as c  # noqa: E402\n")
t = swap(t, "import a4_action_runner_v25 as runner", "import a4_action_runner_v25t as runner", count=2)
t = swap(t, "        import a4_detached_accept_v16 as accept\n", "        import a4_detached_accept_v16t as accept\n")
t = swap(t, "    import accept_evidence_v1 as acceptor\n", "    import accept_evidence_v1t as acceptor\n")
files[name] = t

name = "a4_action_runner_v25.py"
t = head(load(name), name, "common v25t, accept v16t, accept_evidence_v1t, the payload sources supervisor v16t and "
                           "remote v17t; nothing else.")
t = swap(t, "import a4_action_common_v25 as c  # noqa: E402\n", "import a4_action_common_v25t as c  # noqa: E402\n")
t = swap(t, "import a4_detached_accept_v16 as accept  # noqa: E402\nimport accept_evidence_v1 as evidence_accept  # noqa: E402\n",
         "import a4_detached_accept_v16t as accept  # noqa: E402\nimport accept_evidence_v1t as evidence_accept  # noqa: E402\n")
t = swap(t, '''    "a4_detached_supervisor_v16": HERE / "a4_detached_supervisor_v16.py",
    "a4_detached_remote_v17": HERE / "a4_detached_remote_v17.py",''',
         '''    "a4_detached_supervisor_v16t": HERE / "a4_detached_supervisor_v16t.py",
    "a4_detached_remote_v17t": HERE / "a4_detached_remote_v17t.py",''')
files[name] = t

name = "execute_delegated_action_v15.py"
t = head(load(name), name, "chain s2t: common v25t, gate v25t and runner v25t beside this file; method records under "
                           "EXECUTION_V15T; nothing else.")
t = swap(t, "import a4_action_common_v25 as c  # noqa: E402", "import a4_action_common_v25t as c  # noqa: E402")
t = swap(t, 'GATE = HERE / "a4_action_gate_v25.py"\nRUNNER = HERE / "a4_action_runner_v25.py"',
         'GATE = HERE / "a4_action_gate_v25t.py"\nRUNNER = HERE / "a4_action_runner_v25t.py"')
t = swap(t, 'HERE / "EXECUTION_V15"', 'HERE / "EXECUTION_V15T"')
files[name] = t

name = "bindings_s2_v1.py"
t = head(load(name), name, "common v25t and prepare_step2_v1t (the amendment v6.2 calibration continuation); nothing "
                           "else.")
t = swap(t, "import a4_action_common_v25 as c  # noqa: E402", "import a4_action_common_v25t as c  # noqa: E402")
t = swap(t, "    import prepare_step2_v1 as prep\n", "    import prepare_step2_v1t as prep\n")
files[name] = t

out_dir.mkdir(exist_ok=True)
for name, text in files.items():
    (out_dir / OUT[name]).write_bytes(text.encode("utf-8"))
    print(OUT[name], hashlib.sha256(text.encode("utf-8")).hexdigest())
