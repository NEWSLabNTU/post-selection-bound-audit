"""Build a proposed additive launcher; do not change or execute the reviewed serial package."""
import ast
import base64
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CTL = '/home/thsxw/mtr_formal_241/evo_switch_20261202'
raw = (HERE / 'parallel_copy_r2.py').read_bytes()
ast.parse(raw)
digest = hashlib.sha256(raw).hexdigest()
encoded = base64.b64encode(raw).decode()
stage = """set -euo pipefail
date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL829_STAGE_PARALLEL_R2'
import base64,hashlib
from pathlib import Path
ctl=Path(%r)
assert ctl.resolve(strict=True)==ctl
assert (ctl/'concurrency_pause_targets.json').is_file()
assert not (ctl/'io_parallel_r2_launch.json').exists()
raw=base64.b64decode(%r,validate=True)
assert hashlib.sha256(raw).hexdigest()==%r
with (ctl/'parallel_copy_r2.py').open('xb') as stream: stream.write(raw)
print('CL829_PARALLEL_R2_INSTALLED',hashlib.sha256(raw).hexdigest())
CL829_STAGE_PARALLEL_R2
ctl=/home/thsxw/mtr_formal_241/evo_switch_20261202
set -o noclobber
cat > "$ctl/parallel_r2_runner.sh" <<'CL829_PARALLEL_RUNNER'
set -uo pipefail
ctl=/home/thsxw/mtr_formal_241/evo_switch_20261202
ionice -c2 -n7 nice -n19 /usr/bin/python3 -I -S -B "$ctl/parallel_copy_r2.py"
rc=$?
/usr/bin/python3 -I -S -B - "$rc" "$ctl/io_parallel_r2_wrapper_exit.json" <<'CL829_PARALLEL_EXIT'
import json,sys
from datetime import datetime,timezone
from pathlib import Path
with Path(sys.argv[2]).open('x') as stream:
    json.dump({'exit_code':int(sys.argv[1]),'observed_utc':datetime.now(timezone.utc).isoformat()},stream,sort_keys=True)
CL829_PARALLEL_EXIT
exit "$rc"
CL829_PARALLEL_RUNNER
nohup /usr/bin/bash --noprofile --norc "$ctl/parallel_r2_runner.sh" > "$ctl/io_parallel_r2_stdout.txt" 2> "$ctl/io_parallel_r2_stderr.txt" < /dev/null &
runner_pid=$!
/usr/bin/python3 -I -S -B - "$runner_pid" "$ctl/io_parallel_r2_wrapper_launch.json" <<'CL829_PARALLEL_STARTED'
import json,sys
from datetime import datetime,timezone
from pathlib import Path
with Path(sys.argv[2]).open('x') as stream:
    json.dump({'runner_pid':int(sys.argv[1]),'observed_utc':datetime.now(timezone.utc).isoformat()},stream,sort_keys=True)
print('CL829_PARALLEL_R2_STARTED',sys.argv[1])
CL829_PARALLEL_STARTED
""" % (CTL, encoded, digest)
(HERE / 'stage_and_start_parallel_r2.sh').write_bytes(stage.encode())
for marker in ('CL829_STAGE_PARALLEL_R2', 'CL829_PARALLEL_EXIT', 'CL829_PARALLEL_STARTED'):
    body = stage.split("<<'" + marker + "'\n", 1)[1].split('\n' + marker, 1)[0]
    ast.parse(body)
record = {'controller_sha256': digest, 'controller_ast': 'PASS', 'embedded_python_ast': 'PASS',
          'existing_bound_files_modified': [], 'remote_execution': False,
          'new_entry_sha256': hashlib.sha256(stage.encode()).hexdigest()}
(HERE / 'LOCAL_SOURCE_RECORD.json').write_bytes((json.dumps(record, indent=2) + '\n').encode())
print(json.dumps(record, indent=2))
