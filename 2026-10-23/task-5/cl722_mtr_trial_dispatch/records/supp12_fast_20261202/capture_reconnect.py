"""Capture pinned 241/142 wrapper receipts for the exact bound requests."""

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
RELAY = HERE.parent / 'supp08_09_20261201'
WRAPPERS = {
    '243': ('10.4.42.243', 'cl131_post_seed2_tools/phase_b/ssh_log.py', 'ssh_log',
            'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'),
    '241': ('10.4.42.241', 'cl131_post_seed2_tools/phase_b/ssh_log.py', 'ssh_log',
            'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'),
    '142': ('10.2.15.142', 'cl471_wayformer_training/remote/ssh142.py', 'ssh142_log',
            '03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d'),
}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def save(filename, raw):
    with (HERE / filename).open('xb') as target:
        target.write(raw)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('site', choices=WRAPPERS)
    parser.add_argument('script')
    parser.add_argument('digest')
    parser.add_argument('record')
    opts = parser.parse_args()
    assert re.fullmatch(r'[a-z0-9_]+\.sh', opts.script)
    assert re.fullmatch(r'(142|241|243)_[a-z0-9_]+', opts.record) and opts.record.startswith(opts.site + '_')
    host, relative, log_name, wrapper_sha = WRAPPERS[opts.site]
    wrapper = T5 / relative
    request = (RELAY if opts.script == 'stage_relay_receiver_142_candidate.sh' else HERE) / opts.script
    assert sha(wrapper.read_bytes()) == wrapper_sha and sha(request.read_bytes()) == opts.digest
    command = [sys.executable, '-B', str(wrapper), host, '--script', str(request), '--timeout', '55']
    if opts.script == 'end_own_prior_trial_241.sh':
        assert opts.site == '241'
        command.append('--allow-term-own')
    result = subprocess.run(command, cwd=T5, capture_output=True, timeout=65)
    match = re.search(rb'\[ssh_log\] #(\d+) host=(\S+) rc=(\S+)', result.stdout)
    if not match:
        save(f'{opts.record}_wrapper_stdout.txt', result.stdout)
        save(f'{opts.record}_wrapper_stderr.txt', result.stderr)
        sys.stdout.buffer.write(result.stdout[-3500:] + result.stderr[-3500:])
        return 1
    assert match[2].decode() == host
    number = int(match[1])
    receipt = wrapper.parent / log_name / f'{number:04d}_{host}'
    raw = {name: (receipt / name).read_bytes() for name in ('request.txt', 'stdout.txt', 'stderr.txt', 'meta.json')}
    meta = json.loads(raw['meta.json'])
    assert (meta['n'], meta['host'], meta['request_sha256']) == (number, host, opts.digest)
    assert (meta['stdout_sha256'], meta['stderr_sha256']) == (sha(raw['stdout.txt']), sha(raw['stderr.txt']))
    assert sha(request.read_bytes()) == opts.digest
    for name, data in raw.items():
        save(f'{opts.record}_{name}', data)
    save(f'{opts.record}_receipt_origin.txt', (str(receipt.relative_to(T5)) + '\n').encode())
    print('SUPP10_RECEIPT', opts.record, receipt.name, meta['start'], meta['end'], 'rc', meta['rc'], flush=True)
    sys.stdout.buffer.write(raw['stdout.txt'][-13000:] + raw['stderr.txt'][-4000:])
    return int(meta['rc'] != 0)


if __name__ == '__main__':
    sys.exit(main())
