"""Release 769e84e7 / plan c16ef714 step 3: check the saved 142 read-back output and keep PC byte copies.

Reads (PC): the saved output of read_s08_disposition_after_20261206_02_142.sh (--readback) and the built records
folder records/s08_disposition_records_20261206_02 (--records).
Writes (PC, mode "x"): access_check.json, S08_ADJUDICATION.json and DELIVERY.json into a new folder --out, each only
if its bytes hash to the sha256 line 142 printed for it.
Checks (plan step 3): the six deployed files equal the PC-built digests; access_check is
{status settled, comparison include, decision_sha256 = built decision.json, packing_sha256 000eee38...};
DELIVERY seed 20261008, method r7_parallel; the three stop records and SERIAL_AUDIT keep their bound digests.
Prints CHECK lines and READBACK_RESULT PASS|FAIL; exit 0 only on PASS.
usage: python -I -B check_s08_disposition_readback_20261206_02.py --readback FILE --records DIR --out DIR
"""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re

R = '/tmp3/thsxw_wf/cl788/full02_20261130_r6'
C = R + '/continuation_20261206_02'
S = R + '/seed_20261008'
PACKING = '000eee38f3ac801ed740c7be57392086d0bb653a77da2dc4740c1a59a99b1e35'
STOPS = {S + '/S08_SCOPE.terminal.json': '6663eba51bc16bc9d9b61f8b023662c314a3e9ee1ef53296f60eb9ed133ba6fa',
         S + '/certificate_r7_a01/terminal.json': '17394690d2d6d9eeae144b47e534c7ac56ee9b8d7592fc59d96bc48536e3d4a1',
         R + '/continuation_20261206_01/S08_CERTIFICATE_CONTINUATION.terminal.json':
             'c2875db1983ec2d3ecf524673d02600826f86b97f35a1d460b7a2665adc9b588',
         S + '/certificate_r7_a01/SERIAL_AUDIT.json': 'db8a39f015b9fda190455efb2e7d2e9467cd8e512fc67ca08b3f6cc5ae4cb88a'}
WRITTEN = {S + '/certificate_r7_a01/access_check.json': 'access_check.json',
           C + '/S08_ADJUDICATION.json': 'S08_ADJUDICATION.json',
           S + '/DELIVERY.json': 'DELIVERY.json'}
DEPLOYED = ('continuation.json', 'continue_s08_disposition_20261206_02.py', 'owner.json', 'decision.json',
            'investigation.json', 'reviewer_record.md')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--readback', required=True, type=Path)
    p.add_argument('--records', required=True, type=Path)
    p.add_argument('--out', required=True, type=Path)
    a = p.parse_args()
    raw = a.readback.read_bytes()
    text = raw.decode('utf-8', errors='strict')
    sums = {m.group(2): m.group(1) for m in re.finditer(r'^([0-9a-f]{64})  (/\S+)$', text, re.M)}
    files = {}
    for m in re.finditer(r'^BEGIN_FILE (\S+) (\d+)\n', text, re.M):
        path, size = m.group(1), int(m.group(2))
        start = m.end()
        body = text[start:].encode('utf-8')[:size]
        end_marker = text[start:].encode('utf-8')[size:size + len(('END_FILE ' + path).encode()) + 1]
        files[path] = (body, end_marker in ((b'END_FILE ' + path.encode() + b'\n'),
                                            (b'\nEND_FILE ' + path.encode())[:len(end_marker)]))
    results = []

    def check(name, ok, detail):
        results.append(bool(ok))
        print('CHECK', name, 'PASS' if ok else 'FAIL', json.dumps(detail, ensure_ascii=True, sort_keys=True))

    built = {n: sha256((a.records / n).read_bytes()).hexdigest() for n in DEPLOYED}
    observed = {n: sums.get(C + '/' + n) for n in DEPLOYED}
    check('deployed_equal_built', observed == built, dict(observed=observed, built=built))
    stops = {k: sums.get(k) for k in STOPS}
    check('stop_records_and_audit_unchanged', stops == STOPS, dict(observed=stops))
    copies = {}
    for path, name in WRITTEN.items():
        body, marker_ok = files.get(path, (b'', False))
        got = sha256(body).hexdigest()
        ok = path in sums and got == sums[path] and marker_ok
        check('copy_' + name, ok, dict(remote=sums.get(path), local=got, bytes=len(body), end_marker=marker_ok))
        copies[name] = body if ok else None
    access = json.loads(copies['access_check.json']) if copies['access_check.json'] else {}
    decision_sha = built['decision.json']
    check('access_check_fields', access.get('status') == 'settled' and access.get('comparison') == 'include'
          and access.get('decision_sha256') == decision_sha and access.get('packing_sha256') == PACKING,
          dict(status=access.get('status'), comparison=access.get('comparison'),
               decision_sha256=access.get('decision_sha256'), packing_sha256=access.get('packing_sha256'),
               keys=sorted(access)))
    delivery = json.loads(copies['DELIVERY.json']) if copies['DELIVERY.json'] else {}
    check('delivery_fields', delivery.get('seed') == 20261008 and delivery.get('method') == 'r7_parallel',
          dict(seed=delivery.get('seed'), method=delivery.get('method'), card=delivery.get('card'),
               keys=sorted(delivery)))
    passed = all(results)
    if all(v is not None for v in copies.values()):
        a.out.mkdir()
        for name, body in copies.items():
            with (a.out / name).open('xb') as handle:
                handle.write(body)
                handle.flush()
                os.fsync(handle.fileno())
            print('KEPT', name, sha256((a.out / name).read_bytes()).hexdigest(), len(body))
    print('READBACK_TOTAL', len(results), 'PASS', sum(results))
    print('READBACK_RESULT', 'PASS' if passed else 'FAIL')
    return 0 if passed else 1


if __name__ == '__main__':
    raise SystemExit(main())
