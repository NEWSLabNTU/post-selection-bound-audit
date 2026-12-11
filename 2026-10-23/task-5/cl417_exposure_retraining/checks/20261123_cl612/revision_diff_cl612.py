"""CL612: the revision against rev11.  Prints the SHA-256 of every file in both folders, the unified diff of every file that differs
(only train_entry.py may), and whether each revised .py file parses (ast.parse) under the interpreter running this script.  Read-only.

usage: python -I -B revision_diff_cl612.py"""
import ast, difflib, hashlib, os, sys

T5 = 'D:/Codex/2026-10-23/task-5/' if os.name == 'nt' else '/mnt/d/Codex/2026-10-23/task-5/'
REV11 = T5 + 'cl117_port_entry/rev11/src/'
REV = T5 + 'cl417_exposure_retraining/entry_rev11_cl612/src/'
FILES = ('entry_budget.py', 'entry_checkpoint.py', 'entry_config.py', 'entry_determinism.py', 'entry_env.py', 'entry_launcher.py', 'entry_ledger.py',
         'entry_lr_adapter.py', 'entry_samples.py', 'entry_stop.py', 'entry_verification.py', 'lineage_check.py', 'train_entry.py')
sha = lambda b: hashlib.sha256(b).hexdigest()
print('PYTHON %s' % sys.version.split()[0])
changed, problems = [], []
for n in FILES:
    a, b = open(REV11 + n, 'rb').read(), open(REV + n, 'rb').read()
    print('FILE %s rev11=%s revision=%s %s' % (n, sha(a), sha(b), 'same' if a == b else 'CHANGED'))
    if a != b:
        changed.append(n)
        for line in difflib.unified_diff(a.decode('utf-8').split('\n'), b.decode('utf-8').split('\n'), 'rev11/' + n, 'rev11_cl612/' + n, lineterm='', n=1):
            print('  ' + line)
    try:
        ast.parse(b.decode('utf-8'), filename=n)
    except SyntaxError as exc:
        problems.append('%s: %s' % (n, exc))
print('CHANGED %s (expected: train_entry.py only)' % changed)
print('PARSE %s' % ('ok' if not problems else problems))
sys.exit(0 if changed == ['train_entry.py'] and not problems else 10)
