"""Verify completed Supplement 05 full-cache receipts and authoritative counts."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import tarfile


task = Path(__file__).resolve().parents[1]
t5 = task.parent
out = task/'records/s05_full_01'


def expect(label, observed, expected):
    print(f'{label} observed={observed} expected={expected}')
    if observed != expected:
        raise ValueError(label)


def bound(path, expected):
    raw = path.read_bytes()
    expect(path.name + ' SHA-256', sha256(raw).hexdigest(), expected)
    return raw


def terminal(host, number, op):
    ip = '10.4.42.241' if host == 241 else '10.2.15.142'
    root = 'cl131_post_seed2_tools/phase_b/ssh_log' if host == 241 else 'cl471_wayformer_training/remote/ssh142_log'
    folder = t5/root/f'{number:04d}_{ip}'
    meta = json.loads((folder/'meta.json').read_bytes())
    text = bound(folder/'stdout.txt', meta['stdout_sha256']).decode()
    end, = [json.loads(line.split(' ',1)[1]) for line in text.splitlines() if line.startswith('CL788_STEP_END ')]
    start, = [json.loads(line.split(' ',1)[1]) for line in text.splitlines() if line.startswith('CL788_STEP_START ')]
    expect(op + ' actual scope and rc', (end['host'],end['step'],end['scope'],end['rc'],meta['rc']), (host,op,'full',0,0))
    print('FULL_STEP', json.dumps(dict(op=op, host=host, start=start['time'], end=end['time'], receipt=end['receipt']),sort_keys=True))
    return end


def reproduction(values):
    values = sorted(values)
    def quantile(numerator):
        low, remainder = divmod((len(values)-1)*numerator,3)
        return values[low] + remainder/3 * (values[low+1]-values[low])
    cuts = [quantile(1),quantile(2)]
    return cuts, [sum(x <= cuts[0] for x in values), sum(cuts[0] < x <= cuts[1] for x in values), sum(x > cuts[1] for x in values)]


def main():
    p = argparse.ArgumentParser()
    for name in ('cache','transfer','receive','input'):
        p.add_argument(name,type=int)
    args = p.parse_args()
    built = terminal(241,args.cache,'cache')
    sent = terminal(241,args.transfer,'transfer')
    received = terminal(142,args.receive,'receive')
    inputs = terminal(142,args.input,'input_check')
    build = json.loads(bound(out/'cache_build_241.receipt.json', built['receipt']['sha256']))
    send = json.loads(bound(out/'history_cache.receipt.json', sent['receipt']['sha256']))
    recv = json.loads(bound(out/'receive.receipt.json', received['receipt']['sha256']))
    proof = json.loads(bound(out/'INPUT_PREFLIGHT.json', inputs['receipt']['sha256']))
    counts = json.loads(bound(out/'WINDOW_COUNTS.json', proof['windows_sha256']))
    speed = json.loads(bound(out/'SPEED_WINDOWS.json', proof['speed_sha256']))
    expect('receipt 241 and 142', send, recv)
    expect('cache identities', (build['cache_sha256'], send['cache_sha256']), (proof['cache_sha256'],proof['cache_sha256']))
    expect('full window counts', [proof['coverage'][k]['n'] for k in ('all','original','added')], [2915,2132,783])
    widths = divmod(sum(row['L'] > 0 for row in counts), 4)
    speed_count = sum(min(25, widths[0] + int(level < widths[1])) for level in range(4))
    expect('full input receipts and speed selection', (proof['scope'], proof['checks'], len(counts), len(speed)), ('full','pass',2915,speed_count))
    with tarfile.open(out/'CL788_FULL_CODE_S05.tar') as bundle:
        with bundle.extractfile('runmeta/autobot_positive_L.json') as ref:
            data = ref.read()
    expect('AutoBot payload digest',sha256(data).hexdigest(),proof['autobot_sha256'])
    cuts, groups = reproduction(json.loads(data)['positive_L'])
    expect('AutoBot type-7 cuts',cuts,[26,52])
    expect('AutoBot positive L membership',groups,[837,818,800])
    totals = {k: {a: proof['coverage'][k][a] for a in ('S0','D','R')} for k in ('all','original','added')}
    expect('full action rows sum', sum(x['native']+x['deletions']+x['replacements'] for x in counts), sum(totals['all'].values()))
    print('FULL_CACHE_SUMMARY',json.dumps(dict(cache_sha256=proof['cache_sha256'], input_sha256=inputs['receipt']['sha256'],
          archive_sha256=send['archive_sha256'], archive_bytes=sent['archive_logical_bytes'], members=send['members'],
          coverage=proof['coverage'], actions=totals, total_actions=sum(totals['all'].values()),
          autobot_cuts=cuts, autobot_counts=groups, wayformer_cuts=proof['positive_L_cuts'],
          wayformer_positive_L_counts=proof['positive_L_counts'], fixed_speed_windows=len(speed)),sort_keys=True))


if __name__ == '__main__':
    main()
