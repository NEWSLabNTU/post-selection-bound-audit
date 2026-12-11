"""Check the selected 241 receipt bytes and scan the bound cleanup requests."""

import argparse
import ast
import csv
import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parent
RAW = T5 / 'cl250_womd_eval_ledger_forward/phase_b/ssh_log'
OUT = HERE / 'records/supp05_20261129'
BASE = {169: 'home test creation', 172: 'Toshiba test creation', 179: 'previous GPU occupancy and elapsed time',
        180: 'prior test artifact sizes and modification times', 181: 'GPU 1 live account query',
        182: 'prior PID absence', 183: 'exact cleanup preflight', 184: 'scoped historical journal query'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def audit(n, role, status):
    folder = RAW / f'{n:04d}_10.4.42.241'
    facts = json.loads((folder / 'meta.json').read_bytes())
    if (facts['host'], facts['n'], facts['rc']) != ('10.4.42.241', n, status):
        raise ValueError(f'Unexpected host, receipt number, or status for {n}')
    for side in ('request', 'stdout', 'stderr'):
        raw = (folder / f'{side}.txt').read_bytes()
        observed = {sha(raw), sha(raw.replace(b'\r\n', b'\n'))} if side == 'request' else {sha(raw)}
        if facts[side + '_sha256'] not in observed:
            raise ValueError(f'{side} digest differs for {n}')
    return (n, role, facts['start'], facts['end'], facts['rc'], facts['request_sha256'], facts['stdout_sha256'],
            facts['stderr_sha256'], folder.relative_to(T5).as_posix())


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--apply-receipt', type=int)
    args = p.parse_args()
    values = [audit(n, role, 0) for n, role in BASE.items()]
    label = 'readback'
    if args.apply_receipt:
        label = 'applied'
        values.append(audit(args.apply_receipt, 'exact cleanup and two postchecks', 0))
        if values[-1][5] != sha((OUT / 'cleanup_apply_241.sh').read_bytes()):
            raise ValueError('The apply receipt does not bind the prepared executable')
    body = (HERE / 'supp05_cleanup_241.py').read_bytes()
    source_calls = sorted((node.lineno, node.func.attr) for node in ast.walk(ast.parse(body))
                          if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                          and node.func.attr in ('unlink', 'rmdir', 'remove', 'rmtree', 'rename', 'replace'))
    path_ops = [(line, name) for line, name in source_calls if name in ('unlink', 'rmdir', 'remove', 'rmtree', 'rename')]
    if [op for _, op in path_ops] != ['unlink', 'rmdir']:
        raise ValueError(f'Unexpected path mutation calls: {path_ops}')
    print('SUPP05_PATH_MUTATION_SCAN', json.dumps({'source': 'supp05_cleanup_241.py', 'call_sites': path_ops,
          'source_sha256': sha(body), 'actual_apply_receipt': args.apply_receipt}))
    # Search the readback inputs and the two candidate shell requests for administrative shell operators.
    scan = re.compile(rb'(?m)^\s*(?:sudo|rm|rmdir|kill|pkill|mv|systemctl)\s')
    requests = sorted(OUT.glob('cleanup_*_241.sh')) + sorted(HERE.glob('supp05_*_241.sh'))
    suspicious = [request.name for request in requests if scan.search(request.read_bytes())]
    if suspicious:
        raise ValueError(f'Unexpected shell command: {suspicious}')
    print('SUPP05_SHELL_SCAN', json.dumps({'scope': [path.name for path in requests], 'matches': suspicious}))
    with (OUT / f'{label}_receipts.tsv').open('x', newline='', encoding='utf-8') as stream:
        w = csv.writer(stream, delimiter='\t')
        w.writerow(('receipt', 'role', 'start', 'end', 'rc', 'request_sha256', 'stdout_sha256', 'stderr_sha256', 'directory'))
        w.writerows(values)
    print('SUPP05_RECEIPTS_VERIFIED', len(values))


if __name__ == '__main__':
    main()
