"""CL v0.98 D0 revision, step 2 runner: one SSH that stops the bound daemon, migrates and restarts.  Not approved: not to be called with --confirmed before this step has its own approval.
argv: run_d0r2_execute.py "<approval line>" --binding-sha <64 hex> [--confirmed "<the words of the approval>"]
The stdin is generated from D0_EXECUTE_BINDING_v2.json: the approval binds that file's SHA and this file's EXPECTED_SCRIPT_SHA, and the stdin SHA is printed.  A v1 binding is refused.
Exit: 0 done and read back; 6 stopped before the interrupt, the service untouched; 7 stopped after the interrupt, the service may be down, nothing restarts it; 1 the SSH result is not clear: the state of the service is unknown, no reconnect, no retry; 2 argv; 3 local check, including no binding
or another binding SHA; 4 attempt exists; 5 stopped at the local listing."""
import json
import sys

import d0r2_common as D

C = D.C
APPROVAL_LINE = '批准 CL v0.98：D0 修订版停服迁移重启'
EXPECTED_SCRIPT_SHA = 'e1665256265f6859c6e2b7ef1c4f16b0073b583bc874973b19cff64a3d4751e1'
BINDING_NAME = 'D0_EXECUTE_BINDING_v2.json'


def make_gate(path, binding_sha):
    def build_payload(root, script_sha):
        problems = []
        raw = path.read_bytes()
        if C.sha(raw) != binding_sha:
            problems.append('binding file SHA %s differs from the approved %s' % (C.sha(raw), binding_sha))
        if script_sha != EXPECTED_SCRIPT_SHA:
            problems.append('remote file SHA %s differs from the reviewed %s' % (script_sha, EXPECTED_SCRIPT_SHA))
        return D.execute_payload(root, json.loads(raw.decode('utf-8')), script_sha), problems, {'binding_sha256': C.sha(raw)}

    return C.Gate('d0r2_execute', APPROVAL_LINE, D.Joined('remote_d0r2_execute.py'), D.EXECUTE_SSH_S, None, D.EXECUTE_ALLOWED, D.EXECUTE_COUNTS, build_payload, D.judge_execute, D.BINDINGS, None, socket_send=True)


def main(argv, ev_root=None, binding_file=None, **kw):
    if '--binding-sha' not in argv or argv.index('--binding-sha') + 1 >= len(argv):
        print('usage: run_d0r2_execute.py "%s" --binding-sha <sha> [--confirmed "<the words of the approval>"]' % APPROVAL_LINE)
        return 2
    at = argv.index('--binding-sha')
    binding_sha = argv[at + 1]
    rest = argv[:at] + argv[at + 2:]
    ev = C.Path(ev_root) if ev_root else D.HERE / 'evidence'
    path = C.Path(binding_file) if binding_file else D.HERE / BINDING_NAME
    if not path.is_file():
        print('refused: no %s' % path.name)
        return 3
    gate = make_gate(path, binding_sha)
    root = kw.get('root', C.T5)
    problems, _step2, _data, stdin_sha, _payload = C.prepare(gate, root)
    if problems:
        print('refused: %s' % json.dumps(problems, ensure_ascii=False))
        return 3
    gate.expected_stdin_sha = stdin_sha  # derived from the two approved SHAs, checked just above
    return C.run_gate(gate, rest, ev_root=str(ev), **kw)


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
