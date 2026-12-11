# -*- coding: utf-8 -*-
"""Derive chain s2ei (the watchdog receipt budget; package 2i = 2h Part B) from the frozen chain s2ef
(P2F_FROZEN_SHAS_20261116.txt), the frozen executor v16g (P2G_FROZEN_SHAS_20261117.txt) and the frozen finisher
P2F/finish_proven_withdraw_v1.py, by asserted replacements. PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 2 (design
PASS CODEX_REVIEW_ATTEMPT57).
- supervisor v17i: RECEIPT_SECONDS = 120; write_watchdog's receipt deadline min(now + RECEIPT_SECONDS, hard - 0.5)
  (was now + 1); nothing else;
- common v26i: P2I on the path; CHAIN_FILES names the i files and P2I/finish_proven_withdraw_v1i.py; bundle files and
  process-line patterns name supervisor v17i; name swaps otherwise;
- gate v26i, runner v26i, accept v17i, accept_evidence v2i, bindings v2i, remote v18i: name swaps only;
- executor v16i (from v16g, keeps the sshd fix): name swaps, records under EXECUTION_V16I;
- P2I/finish_proven_withdraw_v1i.py (design V2 B1): CHAIN_S2EF -> CHAIN_S2EI, common/runner v26f -> v26i.
Provenance comments (# v26f, # v18f, # v16g ...) stay as they are. Chain s2ef, executor v16g and the P2F finisher
stay frozen. After writing, the dependency sweep of design 2.3 is re-run on the derived chain: no CHAIN_FILES member
outside CHAIN_S2EI may name an s2ef module in code.
usage: python -I -B derive_chain_s2ei.py <STEP2 folder> (writes STEP2/CHAIN_S2EI and STEP2/P2I/finish_proven_withdraw_v1i.py;
       both must not exist)
"""
import hashlib
import re
import sys
from pathlib import Path

SRC = {  # (source path relative to STEP2, frozen SHA-256, output path relative to STEP2)
    "common": ("CHAIN_S2EF/a4_action_common_v26f.py", "2d1d7651758f18fbd5cd9fa044a4086268299bd7ebd087a1f0c28e582b2bb741",
               "CHAIN_S2EI/a4_action_common_v26i.py"),
    "gate": ("CHAIN_S2EF/a4_action_gate_v26f.py", "2fa9aa4704860867a6c0e81079285755e0955d5f5f34ca2d4e98a1e9bb9a2871",
             "CHAIN_S2EI/a4_action_gate_v26i.py"),
    "runner": ("CHAIN_S2EF/a4_action_runner_v26f.py", "3a9731a17cd70650df632ce59cdee5157f41cefce647053c4f650a7b360a2106",
               "CHAIN_S2EI/a4_action_runner_v26i.py"),
    "accept": ("CHAIN_S2EF/a4_detached_accept_v17f.py", "78c881f7997d0755a652a2a4c06ad8b766989fb308defd7e6f25bcd915b9e5d0",
               "CHAIN_S2EI/a4_detached_accept_v17i.py"),
    "evidence": ("CHAIN_S2EF/accept_evidence_v2f.py", "e9abe2daf4271d26b0f1c0e1eef2715b4d631881f2e178db5476b48aa188f3e2",
                 "CHAIN_S2EI/accept_evidence_v2i.py"),
    "executor": ("CHAIN_S2EF/execute_delegated_action_v16g.py",
                 "66384170bf854d8d96b659237e5bc68b9f23d56ccbbb0a28409d03b972672370",
                 "CHAIN_S2EI/execute_delegated_action_v16i.py"),
    "bindings": ("CHAIN_S2EF/bindings_s2_v2f.py", "56200d4bff3a9a1105a7de2b6e19b99f046add409ccbd7590618d9942260b763",
                 "CHAIN_S2EI/bindings_s2_v2i.py"),
    "remote": ("CHAIN_S2EF/a4_detached_remote_v18f.py", "85089acc10d96521b9b33a812602ab101f72893d737b84ea405f145d6e42ed38",
               "CHAIN_S2EI/a4_detached_remote_v18i.py"),
    "supervisor": ("CHAIN_S2EF/a4_detached_supervisor_v17.py",
                   "9246cd36ef08db501fa67869c94882bc5f9ec11d32d2a7d4b77d163af4cc3b9c",
                   "CHAIN_S2EI/a4_detached_supervisor_v17i.py"),
    "finisher": ("P2F/finish_proven_withdraw_v1.py", "4d0f2f5148a8d8a05f569dfb8c0f7c997c929f61d0b731677a216b64b3102288",
                 "P2I/finish_proven_withdraw_v1i.py"),
}
RENAME = {"a4_action_common_v26f": "a4_action_common_v26i", "a4_action_gate_v26f": "a4_action_gate_v26i",
          "a4_action_runner_v26f": "a4_action_runner_v26i", "a4_detached_accept_v17f": "a4_detached_accept_v17i",
          "accept_evidence_v2f": "accept_evidence_v2i", "execute_delegated_action_v16f": "execute_delegated_action_v16i",
          "bindings_s2_v2f": "bindings_s2_v2i", "a4_detached_remote_v18f": "a4_detached_remote_v18i",
          "a4_detached_supervisor_v17": "a4_detached_supervisor_v17i", "EXECUTION_V16F": "EXECUTION_V16I",
          "finish_proven_withdraw_v1": "finish_proven_withdraw_v1i", "CHAIN_S2EF": "CHAIN_S2EI"}
# expected token counts in each file's code body (after its module docstring), from the frozen bytes
COUNTS = {
    "common": {"a4_action_common_v26f": 1, "a4_action_gate_v26f": 1, "a4_action_runner_v26f": 1,
               "a4_detached_accept_v17f": 1, "accept_evidence_v2f": 1, "execute_delegated_action_v16f": 1,
               "a4_detached_remote_v18f": 1, "a4_detached_supervisor_v17": 6, "finish_proven_withdraw_v1": 2},
    "gate": {"a4_action_common_v26f": 1, "a4_action_runner_v26f": 2, "a4_detached_accept_v17f": 1,
             "accept_evidence_v2f": 1, "finish_proven_withdraw_v1": 1},
    "runner": {"a4_action_common_v26f": 1, "a4_detached_accept_v17f": 1, "accept_evidence_v2f": 1,
               "a4_detached_remote_v18f": 2, "a4_detached_supervisor_v17": 2},
    "accept": {"a4_action_common_v26f": 1, "a4_detached_remote_v18f": 1, "a4_detached_supervisor_v17": 1},
    "evidence": {"a4_action_common_v26f": 1, "a4_detached_remote_v18f": 1},
    "executor": {"a4_action_common_v26f": 1, "a4_action_gate_v26f": 1, "a4_action_runner_v26f": 1, "EXECUTION_V16F": 1},
    "bindings": {"a4_action_common_v26f": 1},
    "remote": {"a4_detached_supervisor_v17": 2},
    "supervisor": {},
    "finisher": {"a4_action_common_v26f": 1, "a4_action_runner_v26f": 1, "CHAIN_S2EF": 1},
}
WHAT_SWAP = ("chain s2ei names in the code body (common/gate/runner v26i, accept v17i, accept_evidence v2i, bindings v2i, "
             "remote v18i, supervisor v17i, executor v16i, finisher v1i); provenance comments unchanged; nothing else.")
WHAT = {
    "supervisor": ("RECEIPT_SECONDS = 120; write_watchdog's receipt deadline is min(now + RECEIPT_SECONDS, hard - 0.5) "
                   "instead of min(now + 1, hard - 0.5) (design V2 2.1); nothing else."),
    "common": ("P2I on the path; CHAIN_FILES names the i files and P2I/finish_proven_withdraw_v1i.py (design V2 B1); "
               + WHAT_SWAP),
    "finisher": ("the chain path CHAIN_S2EF -> CHAIN_S2EI and the common/runner v26f -> v26i imports (design V2 B1, 2.2); "
                 "the docstring below still names the s2ef modules it was written for; nothing else."),
    "executor": ("derived from the frozen v16g (package 2g sshd fix kept); " + WHAT_SWAP),
}
HEADER = ('{new} (chain s2ei: watchdog receipt budget; package 2i, 2026-11-17; PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md '
          'section 2, design PASS CODEX_REVIEW_ATTEMPT57).\nDerived from the frozen {old} ({sha8}...) by '
          'P2I_BUILD_PARTS/derive_chain_s2ei.py.\nChanges: {what}\nPredecessor text follows.\n\n')
SUPERVISOR_EDITS = [
    ('CANCEL_KEEP = 4  # round 3:', 'RECEIPT_SECONDS = 120  # v17i (package 2i): the watchdog proof receipt budget\n'
                                   'CANCEL_KEEP = 4  # round 3:'),
    ('min(time.monotonic() + 1, hard - 0.5)', 'min(time.monotonic() + RECEIPT_SECONDS, hard - 0.5)'),
]
COMMON_EDITS = [
    ('P2F = STEP2 / "P2F"  # v26f\n', 'P2F = STEP2 / "P2F"  # v26f\nP2I = STEP2 / "P2I"  # v26i\n'),
    ('sys.path[:0] = [str(HERE), str(P2F), ', 'sys.path[:0] = [str(HERE), str(P2I), str(P2F), '),
    ('"finish_proven_withdraw_v1i.py": P2F, ', '"finish_proven_withdraw_v1i.py": P2I, '),
]
TOKEN = r"\b{}(?![0-9A-Za-z])"
S2EF_MODULES = [k for k in RENAME if k not in ("CHAIN_S2EF", "EXECUTION_V16F")] + ["CHAIN_S2EF"]


def split_doc(text):
    start = text.index('"""')
    end = text.index('"""', start + 3) + 3
    return text[:start], text[start:end], text[end:]


def token_swap(body, key):
    for old, n in COUNTS[key].items():
        pattern = re.compile(TOKEN.format(re.escape(old)))
        found = len(pattern.findall(body))
        assert found == n, (key, old, found, n)
        body = pattern.sub(RENAME[old], body)
    for old in RENAME:
        if old not in COUNTS[key]:
            assert not re.search(TOKEN.format(re.escape(old)), body), (key, old)
    return body


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:90])
    return text.replace(old, new)


def code_names(body):
    """s2ef module names that remain in code (comments stripped)."""
    code = "\n".join(line.split("#", 1)[0] for line in body.splitlines())
    return sorted(m for m in S2EF_MODULES if re.search(TOKEN.format(re.escape(m)), code))


def main(step2):
    step2 = Path(step2).resolve()
    out = {key: step2 / dst for key, (_, _, dst) in SRC.items()}
    assert not (step2 / "CHAIN_S2EI").exists() and not out["finisher"].exists(), "an output exists already"
    files = {}
    for key, (src, expected, dst) in SRC.items():
        raw = (step2 / src).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == expected and b"\r" not in raw, "not the frozen " + src
        pre, doc, body = split_doc(raw.decode("utf-8"))
        body = token_swap(body, key)
        for old, new in {"supervisor": SUPERVISOR_EDITS, "common": COMMON_EDITS}.get(key, []):
            body = swap(body, old, new)
        assert not code_names(body), (key, code_names(body))
        header = HEADER.format(new=Path(dst).stem, old=Path(src).stem, sha8=expected[:8], what=WHAT.get(key, WHAT_SWAP))
        files[key] = (pre + '"""' + header + doc[3:] + body).encode("utf-8")
    (step2 / "CHAIN_S2EI").mkdir()
    out["finisher"].parent.mkdir(exist_ok=True)
    for key, raw in files.items():
        with open(out[key], "xb") as handle:
            handle.write(raw)
    # design 2.3 sweep on the derived chain: CHAIN_FILES members outside CHAIN_S2EI name no s2ef module in code
    sys.path.insert(0, str(step2 / "CHAIN_S2EI"))
    import a4_action_common_v26i as c
    for name, folder in c.CHAIN_FILES.items():
        path = Path(folder) / name
        assert path.is_file(), path
        if Path(folder).resolve() != (step2 / "CHAIN_S2EI").resolve():
            _, _, body = split_doc(path.read_text(encoding="utf-8")) if '"""' in path.read_text(encoding="utf-8") else ("", "", path.read_text(encoding="utf-8"))
            assert not code_names(body), ("outside member names s2ef in code", name, code_names(body))
    for key in SRC:
        print(out[key].relative_to(step2), hashlib.sha256(out[key].read_bytes()).hexdigest())
    print("CHAIN_FILES", sorted(c.CHAIN_FILES))


if __name__ == "__main__":
    main(sys.argv[1])
