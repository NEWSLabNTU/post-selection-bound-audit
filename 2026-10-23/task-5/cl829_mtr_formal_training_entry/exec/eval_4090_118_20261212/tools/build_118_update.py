"""Build remote/update_118_c1_02.sh: new formal_model_118.py in place (old one kept as formal_model_118.r1.py), SUMS line
updated, real build again in two workers.  usage: python -B build_118_update.py"""
import base64
import hashlib
import re
import sys
from pathlib import Path

E = Path(__file__).resolve().parent.parent
sha = lambda b: hashlib.sha256(b).hexdigest()


def b64(b):
    t = base64.b64encode(b).decode()
    return '\n'.join(t[i:i + 76] for i in range(0, len(t), 76))


new = (E / 'tools' / 'formal_model_118.py').read_bytes()
deploy = (E / 'remote' / 'deploy_118_c1.sh').read_text(encoding='utf-8')
m = re.search(r'^timeout 1800s env .*build2.stderr"$', deploy, re.M)
build = m.group(0).replace('"$E/build2"', '"$E/build2_r2"').replace('"$E/build2.stdout"', '"$E/build2_r2.stdout"').replace('"$E/build2.stderr"', '"$E/build2_r2.stderr"')
old = '07f266813c7e2d89c61250a3a761e5cab587615e375c7cbb4c5ca254a70f75d5'
L = ['nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader', 'set -eu', 'E=/home/thsxw/mtr_eval_118_20261212', 'date -Is',
     'test ! -e "$E/launch_c1"', 'test ! -e "$E/build2_r2"', 'cp -n "$E/tools/formal_model_118.py" "$E/tools/formal_model_118.r1.py"',
     "echo '%s  %s' | sed 's#  #  #' > /dev/null" % (old, 'formal_model_118.r1.py'),
     "base64 -d > \"$E/tools/formal_model_118.py\" <<'B64'", b64(new), 'B64',
     "sed -i 's#^%s  tools/formal_model_118.py$#%s  tools/formal_model_118.py#' \"$E/SUMS.sha256\"" % (old, sha(new)),
     '(cd "$E" && sha256sum -c SUMS.sha256)', 'sha256sum "$E/tools/formal_model_118.r1.py"', 'cd "$E"', 'set +e', build, 'echo "BUILD2_RC $?"',
     'cut -c1-1800 "$E/build2_r2.stdout"', 'for f in "$E"/build2_r2/worker_*.err; do echo "$f $(stat -c %s "$f")"; tail -c 600 "$f"; done',
     'nvidia-smi -i GPU-911e7491-9515-5b40-860a-2a3e24c60be8 --query-gpu=memory.used --format=csv,noheader', 'echo UPDATE_118_DONE']
L = [x for x in L if 'sed \'s#  #' not in x]
out = E / 'remote' / 'update_118_c1_02.sh'
if out.exists():
    sys.exit('exists')
data = ('\n'.join(L) + '\n').encode()
out.write_bytes(data)
print('%s  remote/update_118_c1_02.sh' % sha(data))
