"""CL1017-11: derive scripts_r2/launch08_03.sh from launch08_02.sh (refuses to overwrite) and record the diff.
Usage: <python> -B make_s08_scripts_r3.py <diff record (new)>
Only the card condition changes (REPLY_CL1017_11): instead of 'no compute process on the card', the launch requires
  - no compute process on the card owned by this account (uid of /proc/<pid>) and none whose owner cannot be read;
  - free memory of the bound GPU >= THRESHOLD_FREE_MIB (corun/THRESHOLD_CORUN_01.txt, read here and written in);
  - (it touches no other process; it only reads nvidia-smi and /proc/<pid> ownership).
The other processes on the card, their owners and the free memory are printed in dry mode and kept in launch.json.
"""
import difflib, hashlib, re, sys
from pathlib import Path

D = Path(__file__).resolve().parents[1]
src = D / 'scripts_r2/launch08_02.sh'
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == 'f1be06541393d9e96d90f8d75c60cb331b7c6f5093059fd8019a0106200f4558'
T = int(re.search(r'^THRESHOLD_FREE_MIB (\d+) = ', (D / 'corun/THRESHOLD_CORUN_01.txt').read_text(encoding='utf-8'), re.M).group(1))
text = raw.decode('utf-8')
subs = [
    ("# write test on that folder, then stop before anything is created or started. Written by make_s08_scripts_r2.py.\n",
     "# write test on that folder, then stop before anything is created or started. Written by make_s08_scripts_r2.py.\n"
     "# r3 (CL1017-11), supersedes launch08_02.sh: other accounts' processes may share the card; the launch needs no process\n"
     "# of this account (or of unreadable owner) on the card and free GPU memory >= THRESHOLD_FREE_MIB. make_s08_scripts_r3.py.\n"),
    ("if DRY:\n    print('DRY compute apps on the card now:', repr(apps))\nelse:\n"
     "    assert apps == '', 'compute processes on the card, not launched: ' + apps\n",
     f"THRESHOLD_FREE_MIB = {T}  # dense08_ledger/corun/THRESHOLD_CORUN_01.txt (CL1017-11)\n"
     "me = os.getuid(); cotenants = []; blocked = []\n"
     "for line in filter(None, apps.splitlines()):\n"
     "    a_uuid, a_pid, a_name, a_mem = [x.strip() for x in line.split(',')]\n"
     "    try:\n"
     "        a_uid = os.stat(f'/proc/{a_pid}').st_uid\n"
     "    except FileNotFoundError:\n"
     "        a_uid = None\n"
     "    (blocked if a_uid is None or a_uid == me else cotenants).append(dict(pid=int(a_pid), uid=a_uid, name=a_name, mem=a_mem, gpu=a_uuid))\n"
     "free_mib = int(subprocess.run(['nvidia-smi', '--id=' + os.environ['CUDA_VISIBLE_DEVICES'], '--query-gpu=memory.free',\n"
     "                               '--format=csv,noheader,nounits'], capture_output=True, text=True, check=True).stdout.strip())\n"
     "corun = dict(cotenants=cotenants, blocked=blocked, free_mib=free_mib, threshold_free_mib=THRESHOLD_FREE_MIB, self_uid=me)\n"
     "if DRY:\n"
     "    print('DRY card:', json.dumps(corun), flush=True)\n"
     "else:\n"
     "    assert not blocked, ('a process of this account or of unreadable owner is on the card, not launched', blocked)\n"
     "    assert free_mib >= THRESHOLD_FREE_MIB, ('free GPU memory below the threshold, not launched', free_mib, THRESHOLD_FREE_MIB)\n"),
    ("print('DRY_OK', json.dumps(dict(entry_sha256=ENTRY, ", "print('DRY_OK', json.dumps(dict(entry_sha256=ENTRY, corun=corun, "),
    ("entry_sha256=ENTRY, checkpoint_sha256=rec['checkpoint_sha256'], available_bytes=avail,",
     "entry_sha256=ENTRY, checkpoint_sha256=rec['checkpoint_sha256'], available_bytes=avail, corun=corun,"),
]
for o, n in subs:
    assert text.count(o) == 1, o[:70]
    text = text.replace(o, n)
out = D / 'scripts_r2/launch08_03.sh'
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
diff = ''.join(difflib.unified_diff(raw.decode('utf-8').splitlines(keepends=True), text.splitlines(keepends=True),
                                    fromfile='scripts_r2/launch08_02.sh', tofile='scripts_r2/launch08_03.sh', n=0))
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write(diff)
print(hashlib.sha256(text.encode('utf-8')).hexdigest(), out, 'threshold', T)
