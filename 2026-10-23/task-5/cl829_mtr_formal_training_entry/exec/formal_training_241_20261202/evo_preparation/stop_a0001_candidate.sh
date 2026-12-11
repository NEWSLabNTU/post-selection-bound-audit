set -euo pipefail
date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL829_STORAGE_STOP_IDENTITY'
import json,os
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
proc=Path('/proc/1352964')
assert proc.stat().st_uid==os.getuid()
args=(proc/'cmdline').read_bytes().split(b'\0')
expected=str(root/'formal_preparation_20261202/final/MTR_WOMD_S20261006_FINAL.json').encode()
assert b'--mode' in args and args[args.index(b'--mode')+1]==b'train'
assert b'--config' in args and args[args.index(b'--config')+1]==expected
assert b'b45939c5ea7d4fa35451febc0efd11b9506172f48b6f43faf201c50ff8e0c34f' in args
output=root/'runs/cl829-mtr-womd-s20261006-a0001'
assert not list((output/'checkpoints').glob('*.ckpt')), 'A checkpoint now exists; obtain its actual disposition before changing this prefix-only proposal'
print('CL829_STORAGE_STOP_PRECONDITION',json.dumps({'pid':1352964,'uid':os.getuid(),'arguments':[s.decode() for s in args if s],
      'complete_checkpoint_count':0,'basis':'storage migration; training curve not used'},sort_keys=True))
CL829_STORAGE_STOP_IDENTITY
p=1352964
kill -TERM "$p"
for attempt in $(seq 1 60); do
    if [ ! -d "/proc/$p" ]; then break; fi
    sleep 1
done
test ! -d "/proc/$p"
date -Iseconds
cat /home/thsxw/mtr_formal_241/formal_training_20261202/s20261006/exit.json
