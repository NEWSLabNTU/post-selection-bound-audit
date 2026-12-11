"""Read-only Step 0 check of the user-bound full-ledger release and named premises."""

import json
from hashlib import sha256
from pathlib import Path
import re


TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
NAME = 'GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2'
RELEASE_SHA = 'a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea'
MANIFEST_SHA = '34551f9eec3174c182845e417817951e713e6173e904177e01411bc87ce1af4a'
LOGS = T5 / 'cl471_wayformer_training/remote/ssh142_log'


def check(label, actual, expected):
    print(f'{label} observed={actual!r} expected={expected!r}', flush=True)
    if actual != expected:
        raise ValueError(label)


def log_event(number, marker):
    directory = LOGS / f'{number:04}_10.2.15.142'
    raw = (directory / 'stdout.txt').read_bytes()
    log = json.loads((directory / 'meta.json').read_bytes())
    check(f'#{number} wrapper exit and raw digest', (log['rc'], sha256(raw).hexdigest()), (0, log['stdout_sha256']))
    event, = [json.loads(line[len(marker)+1:]) for line in raw.decode().splitlines() if line.startswith(marker + ' ')]
    return event


def main():
    receipt = (TASK / ('CLAIMS_' + NAME + '.txt')).read_text(encoding='utf-8').splitlines()
    check('receipt status and digest', (receipt[-1], receipt[1]), ('RESULT: PASS', 'draft sha256 after fill: ' + RELEASE_SHA))
    release = (TASK / (NAME + '.md')).read_bytes()
    check('dispatched bytes', sha256(release).hexdigest(), RELEASE_SHA)
    claims = release.decode('utf-8').split('```claims', 1)[1].split('```', 1)[0].strip().splitlines()
    check('named premise and prose disposition count', len(claims), 15)
    for claim in claims:
        cid, kind, value, *args = [part.strip() for part in claim.split('|')]
        if kind == 'nocode':
            check(cid + ' described scope', bool(value), True)
            continue
        relative = value.removeprefix('T5\\').replace('\\', '/')
        data = (T5 / relative).read_bytes()
        if kind in ('sha', 'exec'):
            check(cid + ' ' + relative, sha256(data).hexdigest(), args[0])
        elif kind == 'line':
            seen = data.decode('utf-8').splitlines()[int(args[0])-1]
            needle = args[1].removeprefix('contains ').strip('"')
            check(cid + ' ' + relative, needle in seen, True)
        elif kind == 'output':
            pattern = args[0].removeprefix('regex ')
            check(cid + ' ' + relative, sum(bool(re.search(pattern, line)) for line in data.decode().splitlines()),
                  int(args[1].split()[-1]))
        else:
            raise ValueError(f'Unexpected claim kind {kind}')

    input_check = log_event(189, 'CL788_STEP_END')
    body = input_check['receipt_body']
    coverage = body['coverage']['all']
    check('accepted full window and action counts', (input_check['rc'], body['checks'], body['scope'],
                                                    coverage['n'], coverage['S0'], coverage['D'], coverage['R']),
          (0, 'pass', 'full', 2915, 2915, 75574, 2484681))
    for call, processes, pct in ((192, 4, 3.63), (194, 8, 3.19)):
        event = log_event(call, 'CL788_PARALLEL_END')
        check('S05 exact shards and trainer protection', (event['processes'], event['actions'], event['all_identical'],
                                                          round(100 * (event['guard_max_ratio'] - 1), 2)),
              (processes, 7537, True, pct))
    after = log_event(195, 'CL788_142_TRAINING')
    check('last S05 training and MIG observation', (after['training_epoch'], log_event(195, 'CL788_142')['gpu0_idle']), (89, True))
    manifest = (TASK / 'SHA256SUMS_CL788_CODE_r6.txt').read_bytes()
    check('r6 manifest identity', sha256(manifest).hexdigest(), MANIFEST_SHA)
    for line in manifest.decode().splitlines():
        expected, relative = line.split('  ', 1)
        check(relative, sha256((T5 / relative).read_bytes()).hexdigest(), expected)
    print('FULL02_STEP0_PASS')


if __name__ == '__main__':
    main()
