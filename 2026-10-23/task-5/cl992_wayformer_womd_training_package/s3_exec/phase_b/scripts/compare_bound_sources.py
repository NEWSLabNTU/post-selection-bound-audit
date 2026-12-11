# CL992-S3 binding table: compare the UniTraj files' digests read on 142 at #2486 (records\BINDING_INPUTS_142.txt,
# section "== unitraj bound files") with the bound_source_sha256 list that each nuPlan baseline config carries, as
# printed by the 142 read of 2026-11-30 (ssh142_log\0168_10.2.15.142\stdout.txt, lines "CONFIG <seed> <path> <sha> {json}").
# Prints one line per file and per seed, then RESULT PASS or FAIL.  Reads two files; writes nothing.
# usage: python -I -B compare_bound_sources.py BINDING_INPUTS_142.txt 0168_stdout.txt
import json, re, sys

U = '/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/'


def main():
    inputs, log = sys.argv[1:3]
    now, on = {}, False
    for l in open(inputs, encoding='utf-8').read().splitlines():
        if l.startswith('== '):
            on = l == '== unitraj bound files'
            continue
        if on:
            m = re.match(r'([0-9a-f]{64})  (\S+)$', l)
            assert m, l
            now[m.group(2)[len(U):]] = m.group(1)
    ok, seeds = True, 0
    for l in open(log, encoding='utf-8').read().splitlines():
        m = re.match(r'CONFIG (\d+) (\S+) ([0-9a-f]{64}) (\{.*\})$', l)
        if not m:
            continue
        seeds += 1
        bound = json.loads(m.group(4))['bound_source_sha256']
        for name in sorted(set(bound) | set(now)):
            same = bound.get(name) == now.get(name)
            ok &= same
            print('%s %s bound=%s now=%s %s' % (m.group(1), name, (bound.get(name) or '-')[:16], (now.get(name) or '-')[:16], 'SAME' if same else 'DIFF'))
    ok &= seeds == 3 and len(now) == 17
    print('files_now=%d seeds=%d' % (len(now), seeds))
    print('RESULT %s' % ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
