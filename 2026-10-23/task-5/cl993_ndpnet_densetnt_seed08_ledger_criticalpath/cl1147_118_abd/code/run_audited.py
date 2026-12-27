"""CL1147 N-3: run one script and list every file it opens from Python; used for the two-window start check of each model.
Usage: python -B run_audited.py <out.json, new; or - for the screen> <script> [its arguments]
Every open, folder creation, rename, removal and sqlite connection raises a Python audit event. Writes outside the job folder and
reads outside READ are listed; the process then ends with code 5. Not seen: files opened inside compiled libraries."""
import json, os, runpy, sys
from pathlib import Path

J = '/home/thsxw/cl1147_118_abd/'
NATIVE = '/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1/'
READ = (J, NATIVE, '/home/thsxw/cl820/', '/usr/', '/lib', '/etc/', '/proc/', '/sys/', '/dev/', '/opt/', '/run/',
        '/home/thsxw/ndp_hours118_20261211/entry/', '/home/thsxw/ndp_hours118_20261211/sources/', '/home/thsxw/dense_n1zero118_20261213/entry/', '/home/thsxw/dense_n1zero118_20261213/sources/',
        '/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/20261006/', '/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261006/last.pt')
DRY = ('/home/thsxw/ndp_hours118_20261211/code/', '/home/thsxw/ndp_hours118_20261211/cpu_dryrun/', '/home/thsxw/ndp_hours118_20261211/smoke/',
       '/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/20261007/', '/home/thsxw/ndpnet_womd_prep_20261202/formal_08/20261008/', '/home/thsxw/dense_x118_20261211/run/N1_0.sqlite')
if sys.argv[2].endswith('/dryrun_abd.py'):
    READ += DRY
elif sys.argv[2].endswith('/dryrun_dense.py'):
    READ += ('/home/thsxw/dense_x118_20261211/run/N1_0.sqlite',)
LIBRARY = ('/home/thsxw/cl820/', '/usr/', '/lib', '/etc/', '/proc/', '/sys/', '/dev/', '/opt/', '/run/')
out = Path(sys.argv[1]); reads, writes = {}, {}
WRITE = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND


def note(table, p):
    if isinstance(p, int) or p is None:
        return
    p = os.path.abspath(os.fsdecode(p)); table[p] = table.get(p, 0) + 1


def hook(event, args):
    if event == 'open':
        note(writes if (args[2] or 0) & WRITE else reads, args[0])
    elif event in ('os.mkdir', 'os.remove', 'os.rmdir', 'os.truncate', 'os.chmod', 'shutil.rmtree'):
        note(writes, args[0])
    elif event in ('os.rename', 'os.link', 'os.symlink'):
        note(writes, args[0]); note(writes, args[1])
    elif event == 'sqlite3.connect':
        p = os.fsdecode(args[0]); note(reads if 'mode=ro' in p else writes, p.replace('file:', '').split('?')[0])


sys.addaudithook(hook)
sys.argv = sys.argv[2:]; code = 0
try:
    runpy.run_path(sys.argv[0], run_name='__main__')
except SystemExit as e:
    code = e.code if isinstance(e.code, int) else int(e.code is not None)
reads, writes = dict(reads), dict(writes)
bad_w = sorted(p for p in writes if not (p + '/').startswith(J) and not p.startswith(('/dev/null', '/dev/shm/', '/dev/nvidia')))
bad_r = sorted(p for p in reads if not (p + '/').startswith(READ))
doc = dict(exit=code, writes=sorted(writes), writes_outside=bad_w, reads_outside=bad_r, data_files_read=sorted(p for p in reads if not p.startswith(LIBRARY)))
if str(out) == '-':
    print('AUDIT_LIST', json.dumps(doc), flush=True)
else:
    with out.open('x') as f:
        f.write(json.dumps(doc, indent=1))
print('AUDIT', json.dumps(dict(exit=code, files_read=len(reads), files_written=len(writes), writes_outside=bad_w, reads_outside=bad_r)), flush=True)
sys.exit(code or (5 if bad_w or bad_r else 0))
