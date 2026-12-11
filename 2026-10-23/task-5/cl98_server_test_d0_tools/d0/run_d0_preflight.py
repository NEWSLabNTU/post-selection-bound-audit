"""CL v0.98 D0 step 1 runner: one read-only SSH, then stop (prompt e08c56ba... B1).  Not to be called with --confirmed before this step has its own approval.
argv: run_d0_preflight.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 every criterion holds, or stays unknown only under the structural own-session rule, and D0_EXECUTE_BINDING.json is written (the binding is a candidate for a separate approval, not an approval); 6 a criterion is False or an uncovered unknown, no binding; 1 the SSH result is not clear;
2 argv; 3 local check; 4 attempt exists; 5 stopped at the local listing."""
import json
import sys

import d0_common as D

C = D.C
APPROVAL_LINE = '批准 CL v0.98：D0 只读预检'
EXPECTED_STDIN_SHA = 'e6bcd4f1388d04632548e8aa4e9c8f372c52d96157e2f2d1354a23b5afa7bfcf'


def build_payload(root, script_sha):
    payload = D.base_payload(root, script_sha)
    payload['new_paths'] = dict(D.NEW_PATHS)
    return payload, [], {'daemon_argv': payload['daemon_argv']}


def bindings():
    out = []
    for rel, want in D.BINDINGS:
        if want is None and rel.endswith('ledger_migration_l2.py'):
            out.append((rel, C.sha((C.T5 / D.L2_REL).read_bytes())))
        elif want is None:
            out.append((rel, C.sha((C.T5 / rel).read_bytes())))
        else:
            out.append((rel, want))
    return tuple(out)


GATE = C.Gate('d0_preflight', APPROVAL_LINE, D.Joined('remote_d0_preflight.py'), D.PREFLIGHT_SSH_S, EXPECTED_STDIN_SHA, D.PREFLIGHT_ALLOWED, D.PREFLIGHT_COUNTS, build_payload, D.judge_preflight, bindings(), socket_send=True)

if __name__ == '__main__':
    raise SystemExit(C.run_gate(GATE, sys.argv, ev_root=str(D.D0 / 'evidence')))
