"""Assemble finite, existing-style SSH command candidates without executing them."""
import base64
import hashlib
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
CTL='/home/thsxw/mtr_formal_241/evo_switch_20261202'


def main():
    names=('relocate_old_candidate.py','copy_mtr_inputs_candidate.py','install_evo_candidates.py',
           'MTR_INPUT_COPY_MANIFEST.json','CANDIDATE_INSTALL_PACKET.json','read_evo_throughput.py')
    payload=[]
    for name in names:
        raw=(HERE/name).read_bytes()
        payload.append({'name':name,'sha256':hashlib.sha256(raw).hexdigest(),'base64':base64.b64encode(raw).decode()})
    encoded=base64.b64encode(json.dumps(payload,sort_keys=True).encode()).decode()
    stage="""set -euo pipefail
date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL829_STAGE_CANDIDATES'
import base64,hashlib,json
from pathlib import Path
root=Path(%r)
root.mkdir(exist_ok=False)
assert root.resolve(strict=True)==root
rows=json.loads(base64.b64decode(%r,validate=True))
for row in rows:
    assert Path(row['name']).name==row['name']
    raw=base64.b64decode(row['base64'],validate=True)
    assert hashlib.sha256(raw).hexdigest()==row['sha256']
    with (root/row['name']).open('xb') as stream: stream.write(raw)
for name in ('reloc_data','reloc_womd_train'): (root/name).mkdir()
print('CL829_CANDIDATES_STAGED',json.dumps([{k:v for k,v in row.items() if k!='base64'} for row in rows],sort_keys=True))
CL829_STAGE_CANDIDATES
"""%(CTL,encoded)
    (HERE/'stage_evo_candidates.sh').write_bytes(stage.encode())
    io="""set -euo pipefail
date -Iseconds
ctl=/home/thsxw/mtr_formal_241/evo_switch_20261202
test ! -e "$ctl/io_runner.sh"
cat > "$ctl/io_runner.sh" <<'CL829_FINITE_COPY_JOB'
set -euo pipefail
ctl=/home/thsxw/mtr_formal_241/evo_switch_20261202
trap 'printf "%s\\n" "$?" > "$ctl/io_exit_code.txt"' EXIT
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
"""
    (HERE/'begin_evo_copy_candidate.sh').write_bytes(io.encode())
    install="""set -euo pipefail
date -Iseconds
ctl=/home/thsxw/mtr_formal_241/evo_switch_20261202
test -f "$ctl/MTR_INPUT_COPY_RECEIPT.json"
/usr/bin/python3 -I -S -B "$ctl/install_evo_candidates.py" "$ctl/CANDIDATE_INSTALL_PACKET.json"
"""
    (HERE/'install_evo_candidates.sh').write_bytes(install.encode())
    current=(HERE.parent/'read_current.sh').read_text(encoding='utf-8')
    current=current.replace('formal_training_20261202','formal_training_evo_20261202')
    current=current.replace('formal_preparation_20261202/final','evo_preparation_20261202')
    current=current.replace("f'MTR_WOMD_S{seed}_FINAL.json'","f'MTR_WOMD_S{seed}_EVO_CANDIDATE.json'")
    current=current.replace("f'cl829-mtr-womd-s{seed}-a0001'","(f'cl829-mtr-womd-s{seed}-a0002' if seed==20261006 else f'cl829-mtr-womd-s{seed}-a0001')")
    (HERE/'read_current_evo.sh').write_bytes(current.encode())
    manifest={path.name:{'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size}
              for path in sorted(HERE.iterdir()) if path.is_file() and path.name!='FINAL_BYTE_MANIFEST.json'}
    for path in sorted((HERE/'candidates').rglob('*')):
        if path.is_file(): manifest[str(path.relative_to(HERE)).replace('\\','/')]={'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size}
    (HERE/'FINAL_BYTE_MANIFEST.json').write_bytes((json.dumps(manifest,indent=2,sort_keys=True)+'\n').encode())
    print(json.dumps({name:manifest[name] for name in ('stage_evo_candidates.sh','begin_evo_copy_candidate.sh','install_evo_candidates.sh',
          'start_20261006_evo_candidate.sh','stop_a0001_candidate.sh','read_current_evo.sh','read_evo_throughput.py')},indent=2))


if __name__=='__main__':
    main()
