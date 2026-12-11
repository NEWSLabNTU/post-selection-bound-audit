# -*- coding: utf-8 -*-
"""Derive CHAIN_S2EF/execute_delegated_action_v16g.py from the frozen execute_delegated_action_v16f (f2c4677a...) by
asserted replacements. PACKAGE2G_PROBE_SSHD_DESIGN_V1.md section 2 (design PASS CODEX_REVIEW_ATTEMPT46).
Changes: parse_probe identifies the probe's own sshd as the parent of the exact probe chain head instead of assuming a
single same-account sshd; the summary adds recorded_other_sessions; the code-body self-name v16f -> v16g. Nothing else.
v16g sits beside v16f in CHAIN_S2EF (its HERE-relative gate v26f / runner v26f and common v26f are unchanged).
usage: python -I -B derive_executor_v16g.py <CHAIN_S2EF/execute_delegated_action_v16f.py> <out .../execute_delegated_action_v16g.py>
"""
import hashlib
import sys
from pathlib import Path

SRC_SHA = "f2c4677a32e5aad5ba723decbd78f2914539cea39d8f07b8b1157ed00201b9ea"
HEADER = ('execute_delegated_action_v16g (chain s2ef executor fix; package 2g, 2026-11-17; '
          'PACKAGE2G_PROBE_SSHD_DESIGN_V1.md section 2, design PASS CODEX_REVIEW_ATTEMPT46).\n'
          'Derived from the frozen execute_delegated_action_v16f (f2c4677a..., chain s2ef, frozen) by '
          'P2G_BUILD_PARTS/derive_executor_v16g.py.\n'
          'Changes: parse_probe takes the probe\'s own sshd as the parent of the exact probe chain head (sh -c <REMOTE>, '
          'exactly one) instead of requiring exactly one same-account sshd; other same-account sessions are recorded '
          '(recorded_other_sessions), never blocking (user decision 2026-11-13; 2g decision 2026-11-17); every other '
          'check unchanged. Plans of chain s2ef keep pinning v16f; the method record and the review binding pin this '
          'file. Nothing else.\nPredecessor text follows.\n\n')
EDITS = [
    ('''    sshd = [r for r in rows if r["args"].startswith("sshd:")]
    if len(sshd) != 1 or sshd[0]["args"] != "sshd: thsxw@notty":
        raise ValueError("expected exactly one same-account sshd (this probe's own); found %d" % len(sshd))
    parent = sshd[0]["pid"]
''', '''    # v16g (package 2g): the probe's own sshd is the parent of the exact probe chain head, not "the only sshd"
    head = [r for r in rows if r["args"] == PROBE_CHAIN[0]]
    if len(head) != 1:
        raise ValueError("expected exactly one probe chain head (sh -c <REMOTE>); found %d" % len(head))
    sshd = [r for r in rows if r["pid"] == head[0]["ppid"]]
    if len(sshd) != 1 or sshd[0]["args"] != "sshd: thsxw@notty":
        raise ValueError("the probe chain's parent is not one same-account sshd")
    other_sessions = [r for r in rows if r["args"].startswith("sshd:") and r["pid"] != sshd[0]["pid"]]
    parent = sshd[0]["pid"]
'''),
    ('''    return {"rows": rows, "same_account_processes": len(rows), "recorded_others": [r["args"][:80] for r in others],
''', '''    return {"rows": rows, "same_account_processes": len(rows), "recorded_others": [r["args"][:80] for r in others],
            "recorded_other_sessions": len(other_sessions),  # v16g: disclosure only
'''),
]


def main():
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    assert not out.exists(), "output exists"
    raw = src.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SRC_SHA, "not the frozen executor v16f"
    assert b"\r" not in raw
    text = raw.decode("utf-8")
    start = text.index('"""')
    end = text.index('"""', start + 3) + 3
    doc, body = text[start:end], text[end:]
    for old, new in EDITS:
        assert body.count(old) == 1, old[:80]
        body = body.replace(old, new)
    assert body.count("execute_delegated_action_v16f") == 0, "unexpected self-name in the code body"
    text = text[:start] + '"""' + HEADER + doc[3:] + body
    out.write_bytes(text.encode("utf-8"))
    print(out.name, hashlib.sha256(out.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
