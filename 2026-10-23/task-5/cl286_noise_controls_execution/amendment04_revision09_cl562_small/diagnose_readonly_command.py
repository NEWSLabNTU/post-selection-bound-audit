"""Print native Windows command construction values only; never sends SSH."""
from pathlib import Path
import base64,json,shlex,subprocess
C=Path(__file__).resolve().parent;B=C.parent
cfg=json.loads((B/'amendment04_revision09_candidate_r1/amendment04/config.json').read_bytes());raw=(B/'BINDINGS_CL286_TRUTH_v2.json').read_bytes()
ssh=[cfg['desktop']['ssh'],'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30',cfg['desktop']['target']]
parts=['nice','-n','19','ionice','-c2','-n7','env','OMP_NUM_THREADS=1','OPENBLAS_NUM_THREADS=1','MKL_NUM_THREADS=1',cfg['launch']['python'],'-B','-',base64.b64encode(json.dumps(cfg).encode()).decode(),base64.b64encode(raw).decode()]
commandline=subprocess.list2cmdline(ssh+[shlex.join(parts)])
print(json.dumps(dict(native_command_utf16_units=len(commandline.encode('utf-16-le'))//2,config_argument_chars=len(parts[-2]),bindings_argument_chars=len(parts[-1]),windows_createprocess_documented_limit_utf16_units=32767,ssh_executable_exists=Path(ssh[0]).exists(),query_remote_process_started=False,first_error='Windows CreateProcess WinError 206; nvidia-smi had already returned 0'),indent=2))
