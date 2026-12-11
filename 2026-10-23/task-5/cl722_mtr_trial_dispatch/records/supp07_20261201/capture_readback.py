"""Run one named Supplement 07 probe and preserve the wrapper's exact receipt."""

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
COMMON = 'cl131_post_seed2_tools/phase_b/ssh_log.py'
ROUTES = {
    '243': ('10.4.42.243', COMMON, 'ssh_log', 'build_readback.sh'),
    '241': ('10.4.42.241', COMMON, 'ssh_log', 'build_readback.sh'),
    '142': ('10.2.15.142', 'cl471_wayformer_training/remote/ssh142.py', 'ssh142_log', 'receiver_readback_142.sh'),
}
WRAPPER_HASH = {
    COMMON: 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2',
    ROUTES['142'][1]: '03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d',
}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def save(name, data):
    with (HERE / name).open('xb') as target:
        target.write(data)


def pin(path, digest):
    actual = sha(path.read_bytes())
    print('SUPP07_LOCAL_SHA expected', digest, 'observed', actual, path.name, flush=True)
    assert actual == digest


def remote(site, digest):
    host, relative, log_name, script = ROUTES[site]
    wrapper = T5 / relative
    request = HERE / script
    pin(wrapper, WRAPPER_HASH[relative])
    pin(request, digest)
    result = subprocess.run([sys.executable, '-B', str(wrapper), host, '--script', str(request), '--timeout', '75'],
                            cwd=T5, capture_output=True, timeout=90)
    match = re.search(rb'\[ssh_log\] #(\d+) host=(\S+) rc=(\S+)', result.stdout)
    if not match:
        save(f'{site}_wrapper_stdout.txt', result.stdout)
        save(f'{site}_wrapper_stderr.txt', result.stderr)
        raise ValueError(f'{site}: no wrapper receipt')
    assert match[2].decode() == host
    n = int(match[1])
    receipt = wrapper.parent / log_name / f'{n:04d}_{host}'
    raw = {name: (receipt / name).read_bytes() for name in ('request.txt', 'stdout.txt', 'stderr.txt', 'meta.json')}
    record = json.loads(raw['meta.json'])
    assert (record['n'], record['host'], record['request_sha256']) == (n, host, digest)
    assert (record['stdout_sha256'], record['stderr_sha256']) == (sha(raw['stdout.txt']), sha(raw['stderr.txt']))
    for name, data in raw.items():
        save(f'{site}_{name}', data)
    save(f'{site}_receipt_origin.txt', (str(receipt.relative_to(T5)) + '\n').encode('utf-8'))
    pin(request, digest)
    print('SUPP07_REMOTE', site, receipt.name, record['start'], record['end'], 'expected_rc=0 observed_rc=', record['rc'])
    lines = raw['stdout.txt'].decode('utf-8').splitlines()
    markers = ('SUPP07_BUILD_SUMMARY ', 'SUPP07_WF_STATE ')
    for line in lines:
        if line.startswith(markers):
            print(line)
    if record['rc'] != 0:
        print(raw['stderr.txt'].decode('utf-8', errors='replace')[-2500:])
        return 1
    return 0


def pc(digest):
    script = HERE / 'pc_readback.ps1'
    pin(script, digest)
    result = subprocess.run(['pwsh', '-NoProfile', '-File', str(script)], cwd=T5, capture_output=True, timeout=45)
    save('pc_stdout.txt', result.stdout)
    save('pc_stderr.txt', result.stderr)
    pin(script, digest)
    output = result.stdout.decode('utf-8').splitlines()
    print('SUPP07_PC_CAPTURE', 'expected_rc=0', f'observed_rc={result.returncode}')
    if result.returncode:
        print(result.stderr.decode('utf-8', errors='replace')[-2500:])
        return result.returncode
    line, = [row for row in output if row.startswith('SUPP07_PC ')]
    record = json.loads(line.partition(' ')[2])
    old = HERE.parent / 'supp06_20261129'
    events = (old / 'relay_events.jsonl').read_bytes()
    stderr = (old / record['stderr']).read_bytes()
    assert sha(events) == record['events_sha256'] and sha(stderr) == record['stderr_sha256']
    save('pc_relay_events_snapshot.jsonl', events)
    save('pc_relay_last_stderr.txt', stderr)
    print('SUPP07_PC_OBS', json.dumps({k: record[k] for k in ('observed', 'own_matching_processes', 'query_error',
          'bound_launches', 'last_event_at', 'stderr_mtime')}, ensure_ascii=True, sort_keys=True))
    return 0


def main():
    args = argparse.ArgumentParser()
    args.add_argument('site', choices=(*ROUTES, 'pc'))
    args.add_argument('request_sha')
    bound = args.parse_args()
    return pc(bound.request_sha) if bound.site == 'pc' else remote(bound.site, bound.request_sha)


if __name__ == '__main__':
    sys.exit(main())
