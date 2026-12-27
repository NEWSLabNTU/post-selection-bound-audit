"""Common to the reproductions: releases on the ready set, the entry called as on the site, label openings counted by the hooks module."""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import issue41
from store41 import wire, sha
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
ME = Path(__file__).resolve().parent
PARTS = json.loads((W / 'run41/v2/varied_ppp/parts.json').read_bytes())
HOOKS = Q / 'rehearsal/hooks41.py'
SEEDS = ('20261006', '20261007', '20261008')


def folder(name):
    k = 1
    while (ME / ('%s_%02d' % (name, k))).exists():
        k += 1
    p = ME / ('%s_%02d' % (name, k))
    p.mkdir()
    return p


def release(here, code=Q / 'code', faults={}, **more):
    r = dict(root=str(W), files='disk', module=dict(path=str(HOOKS), sha256=hashlib.sha256(HOOKS.read_bytes()).hexdigest()),
             args=dict(faults=faults, generated='none', note=str(here / 'opened_labels.txt')))
    return issue41.issue(here / 'issue', code, PARTS, **dict(dict(root=str(here / 'root'), run='review', rehearsal=r), **more))


def start(rel, pin, step, code=Q / 'code'):
    env = {k: os.environ[k] for k in ('PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'HOME') if k in os.environ}
    return subprocess.Popen([sys.executable, '-B', '-s', str(code / 'parent41.py'), str(rel), pin, step], stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)


def call(rel, pin, step, code=Q / 'code'):
    p = start(rel, pin, step, code)
    out, err = p.communicate()
    said = [json.loads(x) for x in out.decode().splitlines()]
    print('  %-9s -> exit %s  %s' % (step, p.returncode, [(x.get('step'), x.get('state'), x.get('category', x.get('rc'))) for x in said][-3:]), err.decode()[-300:], flush=True)
    return p.returncode, said


def labels(here):
    p = here / 'opened_labels.txt'
    return [Path(x).name for x in p.read_text().splitlines()] if p.exists() else []


def step_said(root, name):
    return [{k: v for k, v in json.loads(x).items() if k in ('state', 'category', 'why', 'rc')} for p in sorted((root / 'admin').glob(name + '_*.out')) for x in p.read_text().splitlines()]
