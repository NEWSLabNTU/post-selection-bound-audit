"""Build the 142 shell script for the CL788 seed 20261008 packing investigation (dispatch aa4a2da6, Part A row A1).

Takes every expected value from the 08 closeout JSON (#2180), after checking that JSON against the
digest the dispatch names (C02). Embeds s08_packing_reader_20261206_01.py unchanged in a single-quoted
bash variable and passes it to python with -c, so the run creates no file on 142 (no heredoc, no
redirection other than stdin from /dev/null). Refuses when:
  - the closeout JSON digest differs from C02;
  - the closeout fields disagree with each other or with the dispatch prefixes;
  - the PC copies of packing.py / packing_gate.py differ from C24 / C25;
  - the reader text is not ASCII, holds a single quote, or the script matches the ssh142 deny list.

usage: python -I -B build_s08_reader_script_20261206_01.py [--closeout PATH] [--out PATH] [--check-only]
Writes the output with mode "x" (never over an existing file).
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
CLOSEOUT = HERE / 'S08_CLOSEOUT_20261206_03_JSON.txt'
CLOSEOUT_SHA = '576728200d5b340b31fed620a25ae5c64de275302b54c9cc9ef004895a17eb48'  # dispatch C02
READER = HERE / 's08_packing_reader_20261206_01.py'
OUT = HERE / 'investigate_s08_packing_20261206_01_142.sh'
PC_COPIES = (
    (T5 / 'cl471_wayformer_training/cl787_stage_a/wfledger/packing.py',
     '6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457'),  # dispatch C24
    (T5 / 'cl788_wayformer_ledger_stage_b/code/packing_gate.py',
     '9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45'),  # dispatch C25
)
DISPATCH_PREFIXES = dict(receipt='000eee38', differences='9aba6833', formal='23f2999d', certificate='ebf1b7ef')
# Same pattern as ssh142.py line 10 (C01 03269fe1).
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps|docker|podman)\b")
PYTHON = '/home/thsxw/cl464/venv310/bin/python'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def refuse(message):
    print('BUILD_REFUSED', message, flush=True)
    sys.exit(1)


def values_from_closeout(data):
    if sha(data) != CLOSEOUT_SHA:
        refuse('closeout JSON digest differs from dispatch C02: ' + sha(data))
    c = json.loads(data)
    receipt = c['compare_receipt']
    content = receipt['content']
    receipt_path = PurePosixPath(receipt['path'])
    compare_dir = receipt_path.parent
    attempt = compare_dir.parent
    work = attempt.parent
    root = work.parent
    checks = {
        'receipt present': receipt['present'] is True,
        'receipt file name': receipt_path.name == 'RECEIPT.json' and compare_dir.name == 'compare',
        'differences path': c['differences']['path'] == str(compare_dir / 'DIFFERENCES.jsonl'),
        'certificate INDEX path': c['ledger_index']['path'] == str(attempt / 'ledger/INDEX.json'),
        'certificate HEADER path': c['ledger_header']['path'] == str(attempt / 'ledger/HEADER.json'),
        'certificate COMPLETE path': c['ledger_complete']['path'] == str(attempt / 'ledger/COMPLETE.json'),
        'receipt differences field = DIFFERENCES digest': content['differences_sha256'] == c['differences']['sha256'],
        'receipt certificate field = certificate INDEX digest': content['certificate_sha256'] == c['ledger_index']['sha256'],
        'COMPLETE ledger_sha256 = certificate INDEX digest': c['ledger_complete']['content']['ledger_sha256'] == c['ledger_index']['sha256'],
        'actions: receipt = COMPLETE = DIFFERENCES lines': content['actions'] == c['ledger_complete']['content']['actions'] == c['differences']['lines'],
        'windows: COMPLETE = INDEX windows': c['ledger_complete']['content']['windows'] == c['ledger_index']['windows'],
        'receipt status investigate': content['status'] == 'investigate',
        'seed folder': work.name == 'seed_20261008',
    }
    failed = [k for k, ok in checks.items() if not ok]
    if failed:
        refuse('closeout fields disagree: ' + '; '.join(failed))
    v = dict(root=str(root).replace('\\', '/'), seed_dir=work.name, attempt=attempt.name,
             receipt_sha256=receipt['sha256'], differences_sha256=c['differences']['sha256'],
             formal_index_sha256=content['formal_sha256'], certificate_index_sha256=c['ledger_index']['sha256'],
             certificate_header_sha256=c['ledger_header']['sha256'],
             certificate_complete_sha256=c['ledger_complete']['sha256'],
             windows=c['ledger_complete']['content']['windows'], actions=c['ledger_complete']['content']['actions'],
             differences_bytes=c['differences']['bytes'])
    for key, prefix in DISPATCH_PREFIXES.items():
        name = dict(receipt='receipt_sha256', differences='differences_sha256', formal='formal_index_sha256',
                    certificate='certificate_index_sha256')[key]
        if not v[name].startswith(prefix):
            refuse('closeout value ' + name + ' does not start with the dispatch prefix ' + prefix)
    for name in ('receipt_sha256', 'differences_sha256', 'formal_index_sha256', 'certificate_index_sha256',
                 'certificate_header_sha256', 'certificate_complete_sha256'):
        if not re.fullmatch(r'[0-9a-f]{64}', v[name]):
            refuse('not a full SHA-256: ' + name)
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--closeout', default=str(CLOSEOUT))
    ap.add_argument('--out', default=str(OUT))
    ap.add_argument('--check-only', action='store_true')
    a = ap.parse_args()
    v = values_from_closeout(Path(a.closeout).read_bytes())
    pc = []
    for path, expected in PC_COPIES:
        observed = sha(path.read_bytes())
        if observed != expected:
            refuse('PC copy differs from the dispatch: ' + str(path))
        pc.append(observed)
    reader = READER.read_bytes()
    text = reader.decode('ascii')
    if "'" in text:
        refuse('reader holds a single quote; it cannot sit in a single-quoted bash variable')
    args = [v['root'], v['seed_dir'], v['attempt'], v['receipt_sha256'], v['differences_sha256'],
            v['formal_index_sha256'], v['certificate_index_sha256'], v['certificate_header_sha256'],
            v['certificate_complete_sha256'], pc[0], pc[1], str(v['windows']), str(v['actions']),
            str(v['differences_bytes'])]
    for x in args:
        if not re.fullmatch(r'[A-Za-z0-9_./-]+', x):
            refuse('argument has characters outside the plain set: ' + x)
    lines = [
        '#!/usr/bin/env bash',
        '# CL788 seed 20261008 packing investigation, Part A (dispatch aa4a2da6). Generated by',
        '# build_s08_reader_script_20261206_01.py from S08_CLOSEOUT_20261206_03_JSON.txt (' + CLOSEOUT_SHA[:16] + '...).',
        '# Reads only. The reader program (s08_packing_reader_20261206_01.py, sha256 ' + sha(reader) + ')',
        '# is passed with -c; no heredoc and no output redirection, so the run creates no file on 142.',
        '# Run through ssh142.py with --timeout 900 (basis in ACCEPTANCE_PLAN_S08_PACKING_INVESTIGATION_PART_A_r1.md).',
        'set -u',
        'echo "=== date $(date -Iseconds) host $(hostname) bash ${BASH_VERSION}"',
        "PROG='" + text + "'",
        'rc=0',
        "CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 " + PYTHON + ' -I -B -c "$PROG" \\',
        '    ' + ' \\\n    '.join(args) + ' </dev/null || rc=$?',
        'echo "=== reader rc=${rc} at $(date -Iseconds)"',
        'exit "$rc"',
        '',
    ]
    script = '\n'.join(lines).encode('ascii')
    if DENY.search(script.decode('ascii')):
        refuse('script matches the ssh142 deny list: ' + DENY.search(script.decode('ascii')).group(0))
    embedded = script.decode('ascii').split("PROG='", 1)[1].split("'\nrc=0", 1)[0]
    if embedded != text:
        refuse('embedded program differs from the reader file')
    print('BUILD_VALUES', json.dumps(dict(values=v, packing_py_sha256=pc[0], packing_gate_sha256=pc[1],
                                          reader_sha256=sha(reader), closeout_sha256=CLOSEOUT_SHA),
                                     sort_keys=True), flush=True)
    print('BUILD_ARGS', json.dumps(args), flush=True)
    if a.check_only:
        print('BUILD_CHECK_ONLY script_sha256', sha(script), flush=True)
        return
    with Path(a.out).open('xb') as handle:
        handle.write(script)
    print('BUILD_WROTE', a.out, 'sha256', sha(script), 'bytes', len(script), flush=True)


if __name__ == '__main__':
    main()
