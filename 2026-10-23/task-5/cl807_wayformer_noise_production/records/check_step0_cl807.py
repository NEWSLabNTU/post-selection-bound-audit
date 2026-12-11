"""Check exact dispatch, claimed sources, signature, registration, and stage order."""

from hashlib import sha256
import json
from pathlib import Path
import re


TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
DISPATCH = TASK / 'DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md'
EXPECTED = '143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0'
AMENDMENT = T5 / 'cl805_wayformer_amendment_04'
SIGNATURE = AMENDMENT / 'SIGNATURE_2026-11-30_1842_WAYFORMER_AMENDMENT04_r5_b.md'
SIGNATURE_SHA = '80a36269cfa92b217252cf3f2c7d2358e7b15846cd32c65d10bd2b8dc97d920b'
AMENDMENT_SHA = 'b3c1b3b3abc43912f37a3bf4b87448433035652edc1f6d70a8f6e063f4e73ffa'
PUSH_REPORT = T5 / 'cl806_push_amendment04/REPORT_CL806_PUSH.md'
PUSH_SHA = '87838428bbb2fd3f91524e628b38bbe992a435e246c9c2901443b08b0af309e8'
ADDENDUM = TASK / 'RULING_CL807_STAGE_ORDER_20261130_ADDENDUM_01.md'
ADDENDUM_SHA = 'a476bd8068ccb0124e7098b32934c12369c9076c42ca35463ee7410f97affce4'


def check(what, observed, expected):
    print(f'{what}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise ValueError(what)


def verified(path, expected):
    raw = path.read_bytes()
    check(str(path.relative_to(T5)), sha256(raw).hexdigest(), expected)
    return raw.decode('utf-8-sig')


def gate(path, expected):
    receipt = path.with_name('CLAIMS_' + path.stem + '.txt')
    lines = receipt.read_text(encoding='utf-8-sig').splitlines()
    check(receipt.name, (lines[1], lines[-1]), ('draft sha256 after fill: ' + expected, 'RESULT: PASS'))


def claims(dispatch):
    body = dispatch.split('```claims\n', 1)[1].rsplit('```', 1)[0]
    count = 0
    for line in body.splitlines():
        if not line:
            continue
        cid, kind, path, *args = line.split(' | ')
        if kind == 'nocode':
            continue
        if not path.startswith('T5\\'):
            raise ValueError('unsupported claim root')
        path = T5.joinpath(*path.split('\\')[1:])
        if kind in ('sha', 'exec'):
            verified(path, args[0])
        elif kind == 'line':
            n, contains = args
            needle = json.loads(contains.removeprefix('contains '))
            row = path.read_text(encoding='utf-8-sig').splitlines()[int(n) - 1]
            check(f'{cid} {path.relative_to(T5)} {n} contains {needle}', needle in row, True)
        elif kind == 'output':
            regex, number = args
            match = re.compile(regex.removeprefix('regex '))
            rows = path.read_text(encoding='utf-8-sig').splitlines()
            check(f'{cid} {path.relative_to(T5)} matching lines', sum(bool(match.search(row)) for row in rows),
                  int(number.removeprefix('exactly ')))
        else:
            raise ValueError('unsupported claim kind ' + kind)
        count += 1
    return count


def main():
    dispatch = verified(DISPATCH, EXPECTED)
    gate(DISPATCH, EXPECTED)
    old_receipt = DISPATCH.with_name('CLAIMS_' + DISPATCH.stem + '_REFUSED_first_run_superseded.txt')
    old_lines = old_receipt.read_text(encoding='utf-8-sig').splitlines()
    print('SUPERSEDED_RECEIPT', old_lines[1], old_lines[-1], flush=True)
    signature = verified(SIGNATURE, SIGNATURE_SHA)
    gate(SIGNATURE, SIGNATURE_SHA)
    check('signed amendment exact digest', AMENDMENT_SHA in signature, True)
    push = verified(PUSH_REPORT, PUSH_SHA)
    check('registered amendment and remote commit receipt',
          all(text in push for text in (AMENDMENT_SHA, 'ad45acda62b988ab77210723ad2cad0a804505ee',
                                       'git push origin HEAD` 成功更新远端')), True)
    addendum = verified(ADDENDUM, ADDENDUM_SHA)
    gate(ADDENDUM, ADDENDUM_SHA)
    check('lead ruling explicitly includes rehearsal',
          '裁定覆盖演练：演练与长跑都不必等这些子项，期限仍是冻结前、读真值前。' in addendum, True)
    count = claims(dispatch.replace('\r\n', '\n'))
    print(f'CL807_STEP0_IDENTITY_PASS claims={count} registration=ad45acda rehearsal_ruling=bound', flush=True)


if __name__ == '__main__':
    main()
