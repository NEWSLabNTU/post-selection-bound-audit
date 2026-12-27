import json
import os
import subprocess
import sys
from pathlib import Path
from world import build
H = Path(__file__).resolve().parent


def run(name, during, before=(), to_file=False):
    W = build(name, before)
    err = open(W / 'err.txt', 'wb')
    out = open(W / 'out.txt', 'wb') if to_file else subprocess.PIPE
    q = subprocess.Popen([sys.executable, '-B', '-X', 'utf8', str(H / 'child.py'), name], stdout=out, stderr=err)
    if not to_file:
        during(q, W)
    rc = q.wait()
    c = json.loads((W / 'const.json').read_text('utf-8'))
    r = [json.loads(x) for x in (W / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
    print('\n==', name, '| exit', rc, '| entries still there', sum(os.path.lexists(x[0]) for x in c['ENTRIES']), 'of 4 | stays', (W / 'scratch/stays/s.txt').exists())
    print('   receipt lines', len(r), '| last line keys', sorted(r[-1]), '| end written', 'well' in r[-1])
    if 'well' in r[-1]:
        z = r[-1]
        print('   stopped', z['removed']['stopped'], '| left', z['removed']['left'], '| new', ascii(z.get('not_in_the_list_new_or_changed')), '| after', z['after'], '| well', z['well'])
    else:
        print('   last line', ascii(r[-1]))
    e = (W / 'err.txt').read_text('utf-8', 'replace').strip().splitlines()
    print('   stderr', *[ascii(x) for x in e[-7:]], sep='\n      ')


def read_all(q, W):
    q.stdout.read()


def close_after(n):
    def f(q, W):
        for _ in range(n):
            q.stdout.readline()
        q.stdout.close()
    return f


def write_name(name):
    """Another process (this one) writes a file beside the entries as soon as the line 'before' is out, so after state() and while the first entries go."""
    def f(q, W):
        q.stdout.readline(); q.stdout.readline(); q.stdout.readline()     # looked at, before, 1 of 4
        open(str(W / 'scratch' / name), 'xb').close()
        q.stdout.read()
    return f


def write_name_inside(name):
    def f(q, W):
        q.stdout.readline(); q.stdout.readline()
        q.stdout.read()
    return f


run('p0_pipe_read_to_the_end', read_all)
run('p1_file', None, to_file=True)
run('p2_reader_closes_after_first_entry', close_after(3))
run('p3_reader_closes_after_two_lines', close_after(2))
run('s0_plain_name', write_name('half_x.txt'))
run('s1_half_pair_during', write_name('half_\ud83d.txt'))
run('s2_half_pair_there_before', read_all, before=('half_\ud83d.txt',))
