"""CL522 section 3 item 2: every file operation in formal_daemon_v3_1.py and the scripts it calls, as file:line.

usage: python s09_static_inventory_v1.py LIVE_FACTS_FILE
First: the local copy of each script must equal the SHA the facts script read on 142; otherwise exit 3 and nothing is listed.
Then, from the syntax tree (so a comment cannot count): every call that can write, create, rename or read a file or start a process,
with its mode and path expression; and every string literal that names /home.  Classes: WRITE, READ, EXEC, PROBE.
Not seen: writes inside third-party libraries (see the facts and the trace), and paths that are only known at run time (they are shown as
their expression)."""
import ast
import collections
import hashlib
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
facts = pathlib.Path(H / sys.argv[1]).read_text(encoding='utf-8')
live = {p: s for s, p in re.findall(r'^([0-9a-f]{64})  (/\S+)$', facts.split('END_LIVE_SHA')[0], re.M)}
W, T = '/home/thsxw/wf_train/', '/tmp3/thsxw_wf/'
files = [('remote/formal_daemon_v3_1.py', W + 'tools/formal_daemon_v3_1.py'), ('remote/make_frozen.py', W + 'tools/make_frozen.py'),
         ('remote/make_config.py', W + 'tools/make_config.py'), ('remote/launch_preconditions_v1.py', W + 'tools/launch_preconditions_v1.py')]
files += [('entry/' + p.name, W + 'entry/' + p.name) for p in sorted((H / 'entry').glob('*.py'))]
diff = 0
for loc, rem in files:
    got = hashlib.sha256((H / loc).read_bytes()).hexdigest()
    same = live.get(rem) == got
    diff += not same
    print('%s %s %s' % ('SAME' if same else 'DIFF', got, loc))
print('SHA_COMPARED %d differences %d' % (len(files), diff))
if diff:
    raise SystemExit(3)

ALWAYS_WRITE = {'os.makedirs', 'os.mkdir', 'os.replace', 'os.rename', 'os.link', 'os.symlink', 'os.remove', 'os.unlink', 'os.truncate', 'os.chmod',
                'shutil.copy', 'shutil.copy2', 'shutil.copyfile', 'shutil.move', 'shutil.rmtree'}
EXEC = {'subprocess.run', 'subprocess.Popen', 'subprocess.call', 'os.execve'}
READS = {'os.listdir', 'glob.glob', 'os.lstat', 'os.stat', 'os.read', 'shutil.disk_usage', 'sha', 'sha256_file', 'lineage_check.sha256_file', 'load',
         'rt.torch.load'}
PROBE = {'os.path.exists', 'os.path.lexists', 'os.path.isfile', 'os.path.isdir', 'os.path.realpath'}
METHOD_WRITE = {'write_new', 'append_row', 'makedirs', 'make_root', 'save_checkpoint', 'save_state_bounded', 'write_text', 'write_bytes', 'mkdtemp',
                'NamedTemporaryFile', 'mkstemp'}
count = collections.Counter()
for loc, _ in files:
    text = (H / loc).read_text(encoding='utf-8')
    tree = ast.parse(text)
    src = lambda n: ast.get_source_segment(text, n) or ''
    out = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and '/home' in n.value and len(n.value) < 200:
            out.append((n.lineno, 'HOME_LITERAL', repr(n.value)))
        if not isinstance(n, ast.Call):
            continue
        name = src(n.func)
        kind = None
        if name in ('open', 'io.open', 'os.fdopen'):
            mode = src(n.args[1]) if len(n.args) > 1 else next((src(k.value) for k in n.keywords if k.arg == 'mode'), "'r'")
            literal = re.fullmatch(r"['\"]([a-z+]+)['\"]", mode)
            if literal:
                kind = 'WRITE' if set(literal.group(1)) & set('wax+') else 'READ'
            else:
                kind = 'WRITE' if re.search(r"['\"][a-z+]*[wax+]", mode) else 'READ'
            detail = 'open mode=%s path=%s' % (mode, src(n.args[0]) if n.args else '')
        else:
            detail = src(n)
            if name == 'os.open':
                kind = 'READ' if 'flags' in detail else 'WRITE'  # entry_stop: flags are O_RDONLY (checked by reading)
            elif name in ALWAYS_WRITE or name.endswith('torch.save') or name.split('.')[-1] in METHOD_WRITE:
                kind = 'WRITE'
            elif name in EXEC:
                kind = 'EXEC'
            elif name in READS:
                kind = 'READ'
            elif name in PROBE:
                kind = 'PROBE'
        if kind:
            out.append((n.lineno, kind, ' '.join(detail.split())[:230]))
    print('##### %s' % loc)
    for line, kind, detail in sorted(out):
        count[kind] += 1
        print('%s:%d %s %s' % (loc, line, kind, detail))
print('TOTAL %s' % dict(sorted(count.items())))
