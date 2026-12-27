"""Research 11. CL1180's run_audited243_n1.py with one change: the folder where writes are allowed is argument 1 (own folder of the replay).
Usage: python -B audit243_k11.py <folder where writes are allowed> <out.json, new> <script> [its arguments]
Every open, folder creation, rename, removal and sqlite connection raises a Python audit event. Writes outside the folder and reads
outside READ are listed; the process then ends with code 5. Not seen: files opened inside compiled libraries."""
import json, os, runpy, sys
from pathlib import Path

J = sys.argv[1].rstrip('/') + '/'
E = '/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/'
LIBRARY = (E + 'venv/', '/usr/', '/lib', '/etc/', '/proc/', '/sys/', '/dev/', '/opt/', '/run/')
READ = (J, '/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/', '/mnt/disk1/thsxw/cl1167_ndpnet_repeat243/weights/', E + 'native_v1/', E + 'entry/', E + 'sources/') + LIBRARY
out = Path(sys.argv[2]); reads, writes = {}, {}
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
sys.argv = sys.argv[3:]; code = 0
try:
    runpy.run_path(sys.argv[0], run_name='__main__')
except SystemExit as e:
    code = e.code if isinstance(e.code, int) else int(e.code is not None)
reads, writes = dict(reads), dict(writes)
bad_w = sorted(p for p in writes if not (p + '/').startswith(J) and not p.startswith(('/dev/null', '/dev/shm/', '/dev/nvidia')))
bad_r = sorted(p for p in reads if not (p + '/').startswith(READ))
doc = dict(exit=code, writes=sorted(writes), writes_outside=bad_w, reads_outside=bad_r, data_files_read=sorted(p for p in reads if not p.startswith(LIBRARY)))
with out.open('x') as f:
    f.write(json.dumps(doc, indent=1))
print('AUDIT', json.dumps(dict(exit=code, files_read=len(reads), files_written=len(writes), writes_outside=bad_w, reads_outside=bad_r)), flush=True)
sys.exit(code or (5 if bad_w or bad_r else 0))
