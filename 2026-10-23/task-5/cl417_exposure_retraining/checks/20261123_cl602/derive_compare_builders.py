"""CL602 section 4 item 3: the comparison builders for the replays, derived from the CL587 builder r2 (checks/20261123_cl587/
build_replication_cl587_r2.py, 8695ffa5..., accepted by CL589) with only its run table changed: lines 52-56 (RUNS, PAIRS, GROWING).
Every other byte is kept, including the copied deep_compare and the E5' output.  Prints the diff of each derived builder against the
original; writes two new files.

  M_X: the replay cl417-mx-s20261007-rp1 against the real run v2; v2 is read only through the first K lines.
  M_Y: the replay cl417-my-s20261007-rp1 against the real M_Y run cl417-my-s20261007-v1 (after its first epoch); the real run is read only
       through the first K lines.

usage: python -I -B derive_compare_builders.py OUT_DIR"""
import difflib, hashlib, os, sys

SRC = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl587/build_replication_cl587_r2.py'
SRC_SHA = '8695ffa5cbbdc0e81fc54a4e0db2b95e03300e82ccc6dc0fa3913a3c817519bc'
OLD = ("RUNS = (('v1', H + '/mx/runtime', 'cl417-mx-s20261007-v1'),\n"
       "        ('b1', H + '/smoke/mx_b1/runtime', 'cl417-mx-smokeb1-s20261007-v1'),\n"
       "        ('v2', H + '/mx_r2/runtime', 'cl417-mx-s20261007-v2'))\n"
       "PAIRS = (('v1', 'v2'), ('b1', 'v2'))\n"
       "GROWING = ('v2',)\n")
NEW = {'mx': ("RUNS = (('rp', H + '/mx_rp1/runtime', 'cl417-mx-s20261007-rp1'),\n"
              "        ('v2', H + '/mx_r2/runtime', 'cl417-mx-s20261007-v2'))\n"
              "PAIRS = (('rp', 'v2'),)\n"
              "GROWING = ('v2',)\n"),
       'my': ("RUNS = (('rp', H + '/my_rp1/runtime', 'cl417-my-s20261007-rp1'),\n"
              "        ('my', H + '/my_r2/runtime', 'cl417-my-s20261007-v1'))\n"
              "PAIRS = (('rp', 'my'),)\n"
              "GROWING = ('my',)\n")}
out_dir = sys.argv[1]
with open(SRC, 'rb') as f:
    src = f.read()
if hashlib.sha256(src).hexdigest() != SRC_SHA:
    sys.exit('STOP: the CL587 builder r2 is not %s' % SRC_SHA)
text = src.decode('utf-8')
if text.count(OLD) != 1:
    sys.exit('STOP: the run table occurs %d times' % text.count(OLD))
os.makedirs(out_dir)
for arm, table in sorted(NEW.items()):
    new = text.replace(OLD, table)
    path = os.path.join(out_dir, 'build_replication_cl602_%s.py' % arm)
    with open(path, 'x', encoding='utf-8', newline='\n') as f:
        f.write(new)
    diff = list(difflib.unified_diff(text.split('\n'), new.split('\n'), 'build_replication_cl587_r2.py', os.path.basename(path), n=0, lineterm=''))
    print('BUILDER %s sha256=%s changed_lines=%d' % (os.path.basename(path), hashlib.sha256(new.encode('utf-8')).hexdigest(),
                                                     sum(1 for d in diff if d[:1] in '+-' and not d.startswith(('+++', '---')))))
    for d in diff:
        print('  ' + d)
