#!/usr/bin/env python3
"""CL447 watch v7 rehearsal: the unchanged ssh_log.py itself, with its ssh process replaced by stored bytes.

ssh_log.main() is run from the original file, so the numbering, the log files, the meta, the 4,000-character tail and the
final line are the real ones.  No process is started and nothing is connected: the wrapper's subprocess module is replaced.
It logs into the case's own "raw_log".  A second, new copy of the entry is then written for the watch to read, with the
case's mutation (so no file is ever overwritten).

argv: <spec .json> <the wrapper's own arguments...>
spec: wrapper, dir, rounds [{stdout, stderr, rc}], mutation, other (a complete entry of another round, for wrong_round)
"""
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import subprocess
import sys
import types

sys.dont_write_bytecode = True
H243, H241 = '10.4.42.243', '10.4.42.241'
spec = json.load(open(sys.argv[1], encoding='utf-8'))
loader = importlib.util.spec_from_file_location('ssh_log_replayed', spec['wrapper'])
W = importlib.util.module_from_spec(loader)
loader.loader.exec_module(W)
base = spec['dir']
W.LOG = type(W.LOG)(os.path.join(base, 'raw_log'))
done = len([x for x in os.listdir(str(W.LOG)) if os.path.isdir(os.path.join(str(W.LOG), x))]) if W.LOG.is_dir() else 0
round_ = spec['rounds'][min(done, len(spec['rounds']) - 1)]


def read(p):
    with open(p, 'rb') as f:
        return f.read()


def stored_run(cmd, **kw):
    so, se = read(round_['stdout']), read(round_['stderr'])
    if round_['rc'] == 'timeout':
        raise subprocess.TimeoutExpired(cmd, kw.get('timeout'), output=so, stderr=se)
    return types.SimpleNamespace(returncode=round_['rc'], stdout=so, stderr=se)


W.subprocess = types.SimpleNamespace(run=stored_run, DEVNULL=subprocess.DEVNULL, TimeoutExpired=subprocess.TimeoutExpired)
if spec['mutation'] == 'wrapper_crash':
    sys.exit(1)
sys.argv = [spec['wrapper']] + sys.argv[2:]
said = io.StringIO()
with contextlib.redirect_stdout(said):
    code = W.main()
text = said.getvalue()
if code:
    sys.stdout.write(text)
    sys.exit(code)

n = done + 1
entry = os.path.join(str(W.LOG), '%04d_%s' % (n, H243))
files = {x: read(os.path.join(entry, x)) for x in ('meta.json', 'stderr.txt', 'stdout.txt')}
mark = '[ssh_log] #%d host=%s' % (n, H243)
meta = json.loads(files['meta.json'].decode('utf-8'))
where = '%04d_%s' % (n, H243)
kind = spec['mutation']


def flip(b):
    return b[:10] + bytes([b[10] ^ 1]) + b[11:]


def remeta():
    files['meta.json'] = json.dumps(meta, indent=1).encode('utf-8')


if kind == 'stderr_byte':
    files['stderr.txt'] = flip(files['stderr.txt'])
elif kind == 'stdout_byte':
    files['stdout.txt'] = flip(files['stdout.txt'])
elif kind == 'meta_host':
    meta['host'] = H241
    remeta()
elif kind == 'meta_n':
    meta['n'] = n + 1
    remeta()
elif kind == 'meta_rc':
    meta['rc'] = 255
    remeta()
elif kind == 'meta_unreadable':
    files['meta.json'] = files['meta.json'][:-3]
elif kind == 'entry_other_host':          # the number exists in the log, but only as another host's call
    meta['host'] = H241
    remeta()
    where = '%04d_%s' % (n, H241)
elif kind == 'line_other_host':           # the line names another host's (complete, consistent) entry
    meta['host'] = H241
    remeta()
    where = '%04d_%s' % (n, H241)
    text = text.replace(mark, '[ssh_log] #%d host=%s' % (n, H241))
elif kind == 'wrong_round':               # the line names another round of 243, complete and consistent in itself
    other = spec['other']
    files = {x: read(os.path.join(other, x)) for x in files}
    m = json.loads(files['meta.json'].decode('utf-8'))
    m['n'] = 9000
    files['meta.json'] = json.dumps(m, indent=1).encode('utf-8')
    where = '9000_%s' % H243
    text = text.replace(mark, '[ssh_log] #9000 host=%s' % H243)
elif kind in ('round_stdout', 'round_stderr'):   # another consistent entry that differs in one of the two streams only
    if kind == 'round_stdout':
        files['stdout.txt'] = flip(files['stdout.txt'])
    else:
        files['stderr.txt'] = read(os.path.join(spec['other'], 'stderr.txt'))
    meta['n'] = 9000
    for x in ('stdout', 'stderr'):
        meta[x + '_sha256'] = hashlib.sha256(files[x + '.txt']).hexdigest()
    remeta()
    where = '9000_%s' % H243
    text = text.replace(mark, '[ssh_log] #9000 host=%s' % H243)
elif kind == 'no_line':
    kept = text.split('\n')
    text = '\n'.join(x for x in kept if not x.startswith('[ssh_log]'))
elif kind == 'two_lines':
    line = [x for x in text.split('\n') if x.startswith('[ssh_log]')][0]
    text += line + '\n'
elif kind == 'entry_absent':
    where = None
elif kind != 'none':
    sys.exit('unknown mutation ' + kind)
if where:
    target = os.path.join(base, 'phb', 'ssh_log', where)
    os.makedirs(target)
    for name, data in files.items():
        with open(os.path.join(target, name), 'xb') as f:
            f.write(data)
sys.stdout.write(text)
sys.exit(0)
