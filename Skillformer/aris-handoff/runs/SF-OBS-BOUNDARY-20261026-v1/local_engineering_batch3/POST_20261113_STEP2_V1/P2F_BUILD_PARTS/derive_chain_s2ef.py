# -*- coding: utf-8 -*-
"""Derive chain s2ef (batch-E launch fix; package 2f) from the frozen chain s2ec (P2E_FROZEN_SHAS_20261116.txt) by
asserted replacements. PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 2 (design PASS CODEX_REVIEW_ATTEMPT42).
- remote v18f (from remote v18): batch_controls exempts task_spec.json plus EXTRA_CONTROLS; launch() raises
  PreWriteRefusal for any failure before base.write_files is entered (flag entered_write); run() maps a
  PreWriteRefusal, and the transport-window check of a launch, to LAUNCH_REFUSED (exit 2) with the preflight
  never-started proof when preflight_nonstart gives one;
- common v26f: P2F on the path; CHAIN_FILES names the f files plus P2F/attempt_ledger_v2f.py and
  P2F/finish_proven_withdraw_v1.py; new ledger_v2f_for and proven_withdraw (shared by gate v26f and the finisher);
- gate v26f: record-result of a LAUNCH_REFUSED launch with a validated proof, ledger_launch_registered true and
  transport_started true queues ("proven_withdraw", ...); ledger_step hands it to common.proven_withdraw;
- runner v26f, accept v17f, accept_evidence v2f, executor v16f (EXECUTION_V16F), bindings v2f: name swaps only;
- supervisor v17: byte-identical copy (it imports a4_action_remote_v7 from the bundle, never remote v18).
Chain s2ec stays frozen.
usage: python -I -B derive_chain_s2ef.py <CHAIN_S2EC folder> <CHAIN_S2EF folder (new)>
"""
import hashlib
import re
import sys
from pathlib import Path

SRC = {
    "a4_action_common_v26c.py": "392c36903738c2749248aad89cdbfe2975da5056d5a8f4ea230fd5a7fc9100b1",
    "a4_action_gate_v26c.py": "a2f63768cfd22490ec49284b433e8f47a75a35c53dd9316df35ca60d8b9a3a74",
    "a4_action_runner_v26c.py": "616a709e4699237981e72eb4ba1bfdbbf34e4668b89ad6d1e2cb5ec975ead712",
    "a4_detached_accept_v17c.py": "a6eeefca8bf14233eb3d41433acbaf1581f3cba79db4ea1a32d07c50cc9d16ed",
    "accept_evidence_v2c.py": "104fd385688d74faf9c17f9518e4c7cbf56b17e3798e0dc9c4620568eea06c7c",
    "execute_delegated_action_v16c.py": "b39aeaaef349b9afafc4bcad4cd279abd8bf2fd45d2ef8398842b001856c0c9e",
    "bindings_s2_v2c.py": "46f6ea8c5675b12aded869871924c02db7d26d8f9138110b694c3fe213bd89bb",
    "a4_detached_remote_v18.py": "a0f8f2344a75301a25886250714a39c22bda8e9ae0bd05a7e7c696ff6df96c71",
}
COPIES = {"a4_detached_supervisor_v17.py": "9246cd36ef08db501fa67869c94882bc5f9ec11d32d2a7d4b77d163af4cc3b9c"}
RENAME = {"a4_action_common_v26c": "a4_action_common_v26f", "a4_action_gate_v26c": "a4_action_gate_v26f",
          "a4_action_runner_v26c": "a4_action_runner_v26f", "a4_detached_accept_v17c": "a4_detached_accept_v17f",
          "accept_evidence_v2c": "accept_evidence_v2f", "execute_delegated_action_v16c": "execute_delegated_action_v16f",
          "bindings_s2_v2c": "bindings_s2_v2f", "EXECUTION_V16C": "EXECUTION_V16F",
          "a4_detached_remote_v18": "a4_detached_remote_v18f"}
# expected token counts in each file's code body (after its module docstring), from the frozen bytes
COUNTS = {
    "a4_action_common_v26c.py": {"a4_action_common_v26c": 1, "a4_action_gate_v26c": 1, "a4_action_runner_v26c": 1,
                                 "a4_detached_accept_v17c": 1, "accept_evidence_v2c": 1,
                                 "execute_delegated_action_v16c": 1, "a4_detached_remote_v18": 1},
    "a4_action_gate_v26c.py": {"a4_action_common_v26c": 1, "a4_action_runner_v26c": 2, "a4_detached_accept_v17c": 1,
                               "accept_evidence_v2c": 1},
    "a4_action_runner_v26c.py": {"a4_action_common_v26c": 1, "a4_detached_accept_v17c": 1, "accept_evidence_v2c": 1,
                                 "a4_detached_remote_v18": 2},
    "a4_detached_accept_v17c.py": {"a4_action_common_v26c": 1, "a4_detached_remote_v18": 1},
    "accept_evidence_v2c.py": {"a4_action_common_v26c": 1, "a4_detached_remote_v18": 1},
    "execute_delegated_action_v16c.py": {"a4_action_common_v26c": 1, "a4_action_gate_v26c": 1,
                                         "a4_action_runner_v26c": 1, "EXECUTION_V16C": 1},
    "bindings_s2_v2c.py": {"a4_action_common_v26c": 1},
    "a4_detached_remote_v18.py": {},
}
OUTNAME = {name: RENAME[name[:-3]] + ".py" for name in SRC}
HEADER = ('{new} (chain s2ef: batch-E launch fix; package 2f, 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 2, '
          'design PASS CODEX_REVIEW_ATTEMPT42).\nDerived from the frozen {old} ({sha8}..., chain s2ec, frozen) by '
          'P2F_BUILD_PARTS/derive_chain_s2ef.py.\nChanges: {what}\nPredecessor text follows.\n\n')
WHAT_SWAP = ("chain s2ef names in the code body (common/gate/runner v26f, accept v17f, accept_evidence_v2f, executor "
             "v16f, bindings_s2_v2f, remote v18f); supervisor v17 unchanged (byte-identical copy beside this file); "
             "nothing else.")

WHAT = {
    "a4_detached_remote_v18.py": (
        "batch_controls exempts task_spec.json plus a new EXTRA_CONTROLS constant (gates.json, q_lock.json, "
        "joint_identity_decision.json, continuation.json; equal to common's; design V3 2.1); launch() raises PreWriteRefusal for any "
        "failure before base.write_files is entered (flag entered_write set immediately before the call; a failure "
        "after it keeps LAUNCH_UNKNOWN); run() maps a PreWriteRefusal and, for a launch, the transport-window check to "
        "LAUNCH_REFUSED (exit 2) with the existing preflight never-started proof (phase PIDFD_PREFLIGHT) when "
        "preflight_nonstart gives one (none when it fails or the root exists); readbacks unchanged; nothing else."),
    "a4_action_common_v26c.py": (
        "P2F on the path; CHAIN_FILES names the f files plus P2F/attempt_ledger_v2f.py and "
        "P2F/finish_proven_withdraw_v1.py; new ledger_v2f_for and proven_withdraw (design V3 2.2 / 3A.3, shared by "
        "gate v26f record-result and finish_proven_withdraw_v1); " + WHAT_SWAP),
    "a4_action_gate_v26c.py": (
        "record-result of a task-launch with status LAUNCH_REFUSED, a validated never_started proof, "
        "ledger_launch_registered true and transport_started true also queues (\"proven_withdraw\", plan, summary_pin, "
        "proof); ledger_step hands it to common.proven_withdraw (occupancy release unchanged: the proof alone; design "
        "V3 2.2); " + WHAT_SWAP),
}

COMMON_FUNCS = '''

def ledger_v2f_for(spec, requests, ledger_root=None):
    """v26f: the ledger_for ledger through attempt_ledger_v2f (the same on-disk format; adds the proof writer)."""
    import attempt_ledger_v2f as LF
    led = ledger_for(spec, requests, ledger_root)
    return LF.Ledger(led.root, led.plan_schema, led.plan_sha256, led.segment, led.attention, led.q_lock_sha256)


def proven_withdraw(launch_plan, name, action_record_sha256, proof, ledger_root=None):
    """v26f (design V3 2.2 / 3A.3): withdraw this launch's still-pending ledger launches on proof of non-start.
    Shared by gate v26f record-result (action record = the launch SUMMARY SHA, proof = the accepted remote proof),
    finish_proven_withdraw_v1 (the same, after a reported gate stop) and recover_nonstart_v1 (action record = the
    recovery record SHA, proof = its pin). Every row is classified before anything is written:
    - pending with this launch's attempt id and launch entry -> withdrawn now;
    - no pending launch, last transition launch_withdrawn with this attempt id, this entry and this action record
      SHA -> already done (only for this same recorded result);
    - anything else refuses (another attempt or entry pending, a withdrawal pinning another record, the attempt id
      already in the history)."""
    require(valid_sha(action_record_sha256), "action record SHA malformed")
    spec, requests, _ = task_config(launch_plan)
    led = ledger_v2f_for(spec, requests, ledger_root)
    rulings = plan_rulings(launch_plan)
    todo, done = [], []
    for run in spec["runs"]:
        rid = run["run_id"]
        row, row_rulings, attempt = batch_row(rid, requests), rulings.get(rid), requests[rid]["attempt_id"]
        history, pending, _ = led.state(row, row_rulings)
        require(all(a["attempt_id"] != attempt for a in history["attempts"]),
                "run %s: the attempt id is already in the history" % rid)
        if pending is not None:
            require(pending["attempt_id"] == attempt and pending["launch_entry"] == name,
                    "run %s: a launch of another attempt or entry is pending" % rid)
            todo.append((rid, row, attempt, row_rulings))
        else:
            last = led.last_transition(row, row_rulings)
            require(last["event"] == "launch_withdrawn" and last["attempt_id"] == attempt
                    and last["action_entry"] == name and last["action_record_sha256"] == action_record_sha256,
                    "run %s: neither pending for this launch nor withdrawn by this recorded result" % rid)
            done.append(rid)
    withdrawn = []
    for rid, row, attempt, row_rulings in todo:
        led.launch_withdrawn_on_proof(row, attempt, name, action_record_sha256, proof, row_rulings)
        withdrawn.append(rid)
    return {"withdrawn": withdrawn, "already_done": done}
'''

REMOTE_EDITS = [
    ('MAX_RUNS = 23\n',
     'MAX_RUNS = 23\n'
     'EXTRA_CONTROLS = frozenset({"gates.json", "q_lock.json", "joint_identity_decision.json", "continuation.json"})'
     '  # v18f: equal to common v26f EXTRA_CONTROLS (asserted by p2frem T1)\n'),
    ('def batch_controls(files):\n    names = set(files) - {"task_spec.json", "continuation.json"}\n',
     'class PreWriteRefusal(ValueError):\n'
     '    """v18f: a launch check failed before base.write_files was entered (nothing written, no process started)."""\n'
     '\n\n'
     'def batch_controls(files):\n'
     '    names = set(files) - ({"task_spec.json"} | EXTRA_CONTROLS)  # v18f: every batch-E extra control\n'),
    ('def launch(config, origin, deadline):\n    proc.require(config["stage"] == BATCH,\n',
     'def launch(config, origin, deadline):\n'
     '    """v18f: any failure before base.write_files is entered becomes a PreWriteRefusal; later failures propagate."""\n'
     '    progress = {"entered_write": False}\n'
     '    try:\n'
     '        return _launch(config, origin, deadline, progress)\n'
     '    except PreWriteRefusal:\n'
     '        raise\n'
     '    except (OSError, ValueError, KeyError, TypeError) as exc:\n'
     '        if progress["entered_write"]:\n'
     '            raise\n'
     '        raise PreWriteRefusal(str(exc) or type(exc).__name__) from exc\n'
     '\n\n'
     'def _launch(config, origin, deadline, progress):\n    proc.require(config["stage"] == BATCH,\n'),
    ('    proc.before(deadline)\n    base.write_files(root, files, config["files"])\n',
     '    proc.before(deadline)\n    progress["entered_write"] = True  # v18f: from here on a failure is LAUNCH_UNKNOWN\n'
     '    base.write_files(root, files, config["files"])\n'),
    ('    remaining = (instant(config["cutoff"]) - now()).total_seconds()\n'
     '    proc.require(remaining > config["transport_seconds"], "transport authorization window insufficient")\n',
     '    remaining = (instant(config["cutoff"]) - now()).total_seconds()\n'
     '    window_ok = remaining > config["transport_seconds"]\n'
     '    if config["action"] != "task-launch":  # v18f: a launch refuses this inside the proven refusal path\n'
     '        proc.require(window_ok, "transport authorization window insufficient")\n'),
    ('        try:\n            proc.supported()\n        except (OSError, ValueError) as exc:\n',
     '        try:\n            proc.supported()\n'
     '            proc.require(window_ok, "transport authorization window insufficient")  # v18f\n'
     '        except (OSError, ValueError) as exc:\n'),
    ('            response.update(launch(config, origin, deadline))\n',
     '            try:\n'
     '                response.update(launch(config, origin, deadline))\n'
     '            except PreWriteRefusal as exc:  # v18f: refused before any write; the proof as in the preflight branch\n'
     '                response.update(outcome="LAUNCH_REFUSED", error=(str(exc) or type(exc).__name__)[:4096])\n'
     '                exit_code = 2\n'
     '                try:\n'
     '                    proof = preflight_nonstart(config["target"], deadline)\n'
     '                except (OSError, ValueError, KeyError, TypeError):\n'
     '                    proof = None\n'
     '                if proof is not None:\n'
     '                    response["never_started"] = proof\n'),
]

GATE_EDITS = [
    ('                entry["result_summary_sha256"] = summary_pin["sha256"]\n',
     '                entry["result_summary_sha256"] = summary_pin["sha256"]\n'
     '                if (plan["action"] == "task-launch" and status == "LAUNCH_REFUSED"\n'
     '                        and evidence.get("launch_result", {}).get("never_started") is not None\n'
     '                        and summary.get("ledger_launch_registered") is True\n'
     '                        and summary.get("transport_started") is True):  # v26f: ledger withdrawal on the proof\n'
     '                    after.append(("proven_withdraw", plan, summary_pin, evidence["launch_result"]["never_started"]))\n'),
    ('    if kind == "stage1":\n',
     '    if kind == "proven_withdraw":  # v26f (design V3 2.2): a stop here is finished by finish_proven_withdraw_v1\n'
     '        _, launch_plan, summary_pin, proof = step\n'
     '        c.proven_withdraw(launch_plan, name, summary_pin["sha256"], proof, ledger_root)\n'
     '        return\n'
     '    if kind == "stage1":\n'),
]

COMMON_EDITS = [
    ('P2E = STEP2 / "P2E"  # v26c\n', 'P2E = STEP2 / "P2E"  # v26c\nP2F = STEP2 / "P2F"  # v26f\n'),
    ('sys.path[:0] = [str(HERE), str(P2E), str(P2B), str(STEP2), str(SITE241), str(P1), str(DIAG)]',
     'sys.path[:0] = [str(HERE), str(P2F), str(P2E), str(P2B), str(STEP2), str(SITE241), str(P1), str(DIAG)]'),
    ('"attempt_ledger_v2.py": P2B, ',
     '"attempt_ledger_v2.py": P2B, "attempt_ledger_v2f.py": P2F, "finish_proven_withdraw_v1.py": P2F, '),
]


def main():
    src_dir, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
    assert not out_dir.exists(), "the output folder exists already"

    def load(name, expected):
        raw = (src_dir / name).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == expected, "not the frozen " + name
        assert b"\r" not in raw
        return raw

    def split_doc(text):
        start = text.index('"""')
        end = text.index('"""', start + 3) + 3
        return text[:start], text[start:end], text[end:]

    def token_swap(body, name):
        for old, n in COUNTS[name].items():
            pattern = re.compile(r"\b" + re.escape(old) + r"(?![0-9A-Za-z])")
            found = len(pattern.findall(body))
            assert found == n, (name, old, found, n)
            body = pattern.sub(RENAME[old], body)
        for old in RENAME:
            if old not in COUNTS[name]:
                assert not re.search(r"\b" + re.escape(old) + r"(?![0-9A-Za-z])", body), (name, old)
        return body

    def swap(text, old, new):
        assert text.count(old) == 1, (text.count(old), old[:90])
        return text.replace(old, new)

    files = {}
    for name, expected in SRC.items():
        text = load(name, expected).decode("utf-8")
        pre, doc, body = split_doc(text)
        body = token_swap(body, name)
        if name == "a4_detached_remote_v18.py":
            for old, new in REMOTE_EDITS:
                body = swap(body, old, new)
        elif name == "a4_action_gate_v26c.py":
            for old, new in GATE_EDITS:
                body = swap(body, old, new)
        elif name == "a4_action_common_v26c.py":
            for old, new in COMMON_EDITS:
                body = swap(body, old, new)
            body = swap(body, "    return led\n\n\n# ---", "    return led\n" + COMMON_FUNCS + "\n\n# ---")
        header = HEADER.format(new=OUTNAME[name][:-3], old=name[:-3], sha8=expected[:8], what=WHAT.get(name, WHAT_SWAP))
        assert doc.startswith('"""')
        files[OUTNAME[name]] = (pre + '"""' + header + doc[3:] + body).encode("utf-8")

    out_dir.mkdir()
    for name, raw in files.items():
        (out_dir / name).write_bytes(raw)
    for name, expected in COPIES.items():
        raw = load(name, expected)
        (out_dir / name).write_bytes(raw)
        assert hashlib.sha256((out_dir / name).read_bytes()).hexdigest() == expected, "copy differs: " + name
    for name in sorted(list(files) + list(COPIES)):
        print(name, hashlib.sha256((out_dir / name).read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
