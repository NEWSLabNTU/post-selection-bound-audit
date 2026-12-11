set -euo pipefail
date -Iseconds
ctl=/home/thsxw/mtr_formal_241/evo_switch_20261202
test ! -e "$ctl/io_runner.sh"
cat > "$ctl/io_runner.sh" <<'CL829_FINITE_COPY_JOB'
set -euo pipefail
ctl=/home/thsxw/mtr_formal_241/evo_switch_20261202
trap 'printf "%s\n" "$?" > "$ctl/io_exit_code.txt"' EXIT
date -Iseconds
ionice -c2 -n7 nice -n19 /usr/bin/python3 -I -S -B "$ctl/relocate_old_candidate.py" "$ctl/reloc_data" /mnt/evo/thsxw/unitraj_av2_v1/data
ionice -c2 -n7 nice -n19 /usr/bin/python3 -I -S -B "$ctl/relocate_old_candidate.py" "$ctl/reloc_womd_train" /mnt/evo/thsxw/womd_train
ionice -c2 -n7 nice -n19 /usr/bin/python3 -I -S -B "$ctl/copy_mtr_inputs_candidate.py"
date -Iseconds
CL829_FINITE_COPY_JOB
nohup /usr/bin/bash --noprofile --norc "$ctl/io_runner.sh" > "$ctl/io_stdout.txt" 2> "$ctl/io_stderr.txt" < /dev/null &
job_pid=$!
/usr/bin/python3 -I -S -B - "$job_pid" "$ctl/io_launch.json" <<'CL829_IO_STARTED'
import json,sys
from datetime import datetime,timezone
from pathlib import Path
with Path(sys.argv[2]).open('x') as stream:
    json.dump({'pid':int(sys.argv[1]),'observed_utc':datetime.now(timezone.utc).isoformat(),'finite_job':True},stream,sort_keys=True)
print('CL829_FINITE_IO_STARTED',sys.argv[1])
CL829_IO_STARTED
