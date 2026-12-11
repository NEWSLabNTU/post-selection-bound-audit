"""CL447 supplement 10: config v5g = v5f with only driver path/SHA, control-file names and the note changed; conditional launch script."""
import hashlib
import json
import re

sha = lambda b: hashlib.sha256(b).hexdigest()
base = open('deploy/wf_config_v5f.json', 'rb').read()
assert sha(base).startswith('125ba3d3')
c = json.loads(base)
drv = open('code/wf_driver_v3g.py', 'rb').read()
S = '/mnt/disk1/thsxw/cl447_wayformer_h5'
c['wf_code']['wf_driver.py'] = {'path': S + '/code/wf_driver_v3g.py', 'sha256': sha(drv)}
del c['note_v5f']
c.update(stop_file='STOP_V3G', lanes_file='LANES_V3G',
         note_v5g='v5g: v5f with driver v3g (solo retry neither waits behind new claims nor hangs); same launch conditions')
cfg = json.dumps(c, sort_keys=True, indent=1).encode()
open('deploy/wf_config_v5g.json', 'xb').write(cfg)
old = json.loads(base)
print('changed keys', sorted(k for k in set(old) | set(c) if old.get(k) != c.get(k)))
t = open('remote/s_d13_v3f.sh', encoding='utf-8').read().split('\n')
start = next(i for i, l in enumerate(t) if 'test -e $S/code/wf_driver_v3f.py' in l)
head = '\n'.join(t[:start]).replace('deploy 13', 'deploy 14').replace('v3f', 'v3g').replace('v5f', 'v5g')
hexfile = lambda path, data: ('python3 -c "import sys,binascii; sys.stdout.buffer.write(binascii.unhexlify(sys.stdin.read().strip()))" '
                              "> %s <<'HEXEOF'\n%s\nHEXEOF\n" % (path, data.hex()))
s = head + '\ntest -e $S/code/wf_driver_v3g.py && { echo "v3g exists"; exit 7; }\n'
s += hexfile('$S/code/wf_driver_v3g.py', drv) + hexfile('$S/inputs/wf_config_v5g.json', cfg)
s += ('cat > $S/inputs/deploy14.sha256 <<\'SUMEOF\'\n%s  code/wf_driver_v3g.py\n%s  inputs/wf_config_v5g.json\nSUMEOF\n'
      '(cd $S && sha256sum -c inputs/deploy14.sha256) || exit 3\n'
      'chmod 555 $S/code/wf_driver_v3g.py; chmod 444 $S/inputs/wf_config_v5g.json\n'
      'echo 2 > $S/runtime/LANES_V3G\n'
      'PY=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python\n'
      'cd $S/runtime && $PY -B -I $S/code/wf_driver_v3g.py launch $S/inputs/wf_config_v5g.json %s run < /dev/null || exit 8\n'
      'sleep 20\n'
      'pgrep -f "cl447_wayformer_h5/code/wf_driver_v3g.py run" || { echo "v3g not running"; exit 9; }\n'
      'echo "LAUNCHED_V3G"\n') % (sha(drv), sha(cfg), sha(cfg))
open('remote/s_d14_v3g.sh', 'x', encoding='utf-8', newline='\n').write(s)
print(sha(drv), sha(cfg))
print('deny', re.findall(r'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-cuda-mps)\b', s), 'rm', re.findall(r'\brm\s', s))
