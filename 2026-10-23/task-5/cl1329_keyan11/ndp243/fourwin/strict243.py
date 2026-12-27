"""Research 11, SUPP_KEYAN11_243_NDPNET_FOURWIN_20261219 (aab9520c). Runs one entry, unchanged, under the four strict settings and the write audit.
Usage: python -B strict243.py <folder where writes are allowed> <receipt.json, new> <window list or -> <entry.py> [its arguments]
  Settings, four and no other: torch.use_deterministic_algorithms(True), cudnn.deterministic=True, cudnn.benchmark=False, CUBLAS_WORKSPACE_CONFIG=:4096:8
  (the last one must already be in the environment this process was started with). Read back from torch before and after the entry, printed and kept.
  Window list: for an entry without a window option. Path.read_text of <--inputs>/windows.jsonl then returns the listed lines in table order;
  the file itself and the digest the entry takes of it are untouched. With '-' nothing is filtered.
  Audit as audit243_k11.py (49f4a2c4): every open, folder creation, rename, removal and sqlite connection. Not seen: files opened inside compiled libraries.
Exit: the entry's own code; 6 a setting is not in effect before; 7 not in effect after; 5 a write or read outside."""
import json, os, runpy, sys, traceback
from pathlib import Path

own, out, wins, entry = os.path.abspath(sys.argv[1]) + '/', Path(sys.argv[2]), sys.argv[3], os.path.abspath(sys.argv[4])
D = '/mnt/disk1/thsxw/'
E, S8 = D + 'ndpnet_densetnt_evalprep_20261203/', D + 'ndpnet_densetnt_evalprep_20261203_s08_20261211/'
LIBRARY = (E + 'venv/', '/usr/', '/lib', '/etc/', '/proc/', '/sys/', '/dev/', '/opt/', '/run/')
READ = (own, D + 'cl1180_ndpnet_n1zero243/', E, S8, D + 'k11_ndp_replay_20261219/', D + 'k11_ndp_fourwin_20261219/') + tuple(x for x in os.environ.get('K11_READ_EXTRA', '').split(':') if x) + LIBRARY
WRITE = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND
WANT = {'use_deterministic_algorithms': True, 'warn_only': False, 'cudnn.deterministic': True, 'cudnn.benchmark': False, 'CUBLAS_WORKSPACE_CONFIG': ':4096:8', 'CUBLAS_WORKSPACE_CONFIG at process start': ':4096:8'}
reads, writes = {}, {}


def note(table, p):
    if isinstance(p, int) or p is None: return
    p = os.path.abspath(os.fsdecode(p)); table[p] = table.get(p, 0) + 1


def hook(event, args):
    if event == 'open': note(writes if (args[2] or 0) & WRITE else reads, args[0])
    elif event in ('os.mkdir', 'os.remove', 'os.rmdir', 'os.truncate', 'os.chmod', 'shutil.rmtree'): note(writes, args[0])
    elif event in ('os.rename', 'os.link', 'os.symlink'): note(writes, args[0]); note(writes, args[1])
    elif event == 'sqlite3.connect': p = os.fsdecode(args[0]); note(reads if 'mode=ro' in p else writes, p.replace('file:', '').split('?')[0])


sys.addaudithook(hook)
import numpy as np  # noqa: E402
import torch  # noqa: E402


def state():
    start = dict(x.split('=', 1) for x in Path('/proc/self/environ').read_bytes().decode(errors='replace').split('\0') if '=' in x)
    return {'use_deterministic_algorithms': torch.are_deterministic_algorithms_enabled(), 'warn_only': torch.is_deterministic_algorithms_warn_only_enabled(), 'cudnn.deterministic': torch.backends.cudnn.deterministic,
            'cudnn.benchmark': torch.backends.cudnn.benchmark, 'CUBLAS_WORKSPACE_CONFIG': os.environ.get('CUBLAS_WORKSPACE_CONFIG'), 'CUBLAS_WORKSPACE_CONFIG at process start': start.get('CUBLAS_WORKSPACE_CONFIG')}


def finish(code, after=None):
    bad_w = sorted(p for p in writes if not (p + '/').startswith(own) and not p.startswith(('/dev/null', '/dev/shm/', '/dev/nvidia')))
    bad_r = sorted(p for p in reads if not (p + '/').startswith(READ))
    card = dict(name=torch.cuda.get_device_name(0), peak_allocated_mib=round(torch.cuda.max_memory_allocated(0) / 2 ** 20), peak_reserved_mib=round(torch.cuda.max_memory_reserved(0) / 2 ** 20)) if torch.cuda.is_initialized() else None
    doc = dict(exit=code, entry=entry, arguments=sys.argv[1:], strict_before=before, strict_after=after, filtered=filtered, card=card, writes_outside=bad_w, reads_outside=bad_r, writes=sorted(writes), data_files_read=sorted(p for p in reads if not p.startswith(LIBRARY)),
               versions=dict(python=sys.version.split()[0], executable=sys.executable, torch=torch.__version__, numpy=np.__version__, cuda=torch.version.cuda, cudnn=torch.backends.cudnn.version()),
               environment={k: os.environ.get(k) for k in ('CUDA_VISIBLE_DEVICES', 'OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'N0_MAIN_ENTRY', 'N0_SOURCES', 'TMPDIR', 'PYTHONDONTWRITEBYTECODE')})
    with out.open('x') as f: f.write(json.dumps(doc, indent=1))
    print('AUDIT', json.dumps(dict(exit=code, files_read=len(reads), files_written=len(writes), writes_outside=bad_w, reads_outside=bad_r)), flush=True)
    sys.exit(code or (7 if after != WANT else 5 if bad_w or bad_r else 0))


filtered = []
torch.use_deterministic_algorithms(True)
torch.backends.cudnn.deterministic = True
torch.backends.cudnn.benchmark = False
before = state(); print('STRICT_BEFORE', json.dumps(before), flush=True)
sys.argv = sys.argv[4:]; sys.argv[0] = entry
if before != WANT: finish(6, before)
sys.path[0] = os.path.dirname(entry)  # what `python entry.py` has there
if wins != '-':
    wanted, target, real = set(Path(wins).read_text().split()), os.path.abspath(os.path.join(sys.argv[sys.argv.index('--inputs') + 1], 'windows.jsonl')), Path.read_text

    def read_text(self, *a, **k):
        t = real(self, *a, **k)
        if os.path.abspath(self) != target: return t
        keep = [x for x in t.splitlines() if json.loads(x)['window_id'] in wanted]
        got = [json.loads(x)['window_id'] for x in keep]
        if sorted(got) != sorted(wanted): raise ValueError('the listed windows are not in the table once each')
        filtered.append(dict(lines_of_the_table=len(t.splitlines()), lines_given=len(keep), windows=got)); print('WINDOWS_GIVEN', json.dumps(filtered[-1]), flush=True)
        return '\n'.join(keep) + '\n'
    Path.read_text = read_text
code = 0
try:
    runpy.run_path(entry, run_name='__main__')
except SystemExit as e:
    code = e.code if isinstance(e.code, int) else int(e.code is not None)
except Exception:  # the receipt is kept for a failed entry as well
    traceback.print_exc(); code = 1
after = state(); print('STRICT_AFTER', json.dumps(after), flush=True)
finish(code, after)
