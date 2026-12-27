"""Build a CPU rehearsal of the existing R3/R6 comparison on 142 with the 07 seed."""
import hashlib, json
from pathlib import Path
d=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def input_file(n):
    p,h=[["cl829_mtr_formal_training_entry\\exec\\mig08_accept_r2_20261213\\pause08\\resume\\tools\\test_stop_resume_cpu_r4.py","8d36ca8f7db0d4a704472ce2c61c9a931b223385ebc025bde21fed33123529a6"],["cl829_mtr_formal_training_entry\\exec\\mig08_accept_r2_20261213\\package\\acceptance\\tools\\compare_acceptance.py","d87fbe62e246fa7848dcc335ebb4762247ec4e1d956cdf56ecaaf8462aecc7f3"],["cl829_mtr_formal_training_entry\\exec\\nuplan_mig08_acceptance_20261206\\configs\\r2\\MTR_NUPLAN_S20261007_CANDIDATE.json","395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4"],["cl829_mtr_formal_training_entry\\exec\\mtr0708_autoresume_20261212\\facts\\FACTS_S07.json","0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4"]][n]
    b=Path(p).read_bytes()
    assert sha(b)==h
    return b
f=input_file(0)
assert f.count(b'20261008, 3, 22')==1
g=f.replace(b'20261008, 3, 22',b'20261007, 3, 22')
comp=input_file(1)
config=json.loads(input_file(2))['fields']
facts=json.loads(input_file(3))
assert config['seed']['value']==facts['seed']==20261007
print('S07',facts['config_sha256'], 'TEST',sha(g),'CMP',sha(comp))
base=Path(r'cl829_mtr_formal_training_entry\exec')/'mtr0708_autoresume_20261212'
s="""set -eu
umask 077
test "$(hostname)" = arm-a100
test "$(id -un)" = thsxw
date -Is
D=/home/thsxw/cl1207_s07
test ! -e "$D" && test ! -L "$D" || exit 7
if tmux has-session -t '=cl1207_s07_cpu' 2>/dev/null; then exit 8;fi
F=/tmp3/thsxw_cl1103_rehearsal_20261213/exec/mtr0708_autoresume_20261212/entry_bound_142
R=/tmp3/thsxw_mtr_formal/mtr0708_resume/package_r1/entry_resume
"""
for label,var,pins in [('entry_bound_142','F',config['entry_code_sha256']['value']),('entry_resume','R',facts['entry_resume_sha256'])]:
    observed={p.name:sha(p.read_bytes()) for p in (base/label).glob('*.py')}
    assert observed==pins,(label,observed.keys()^pins.keys(),[n for n in pins if pins[n]!=observed.get(n)])
    print(label,len(pins),'entries bound')
    s+='(cd "$'+var+'" && sha256sum -c - <<\'SHAS\'\n'+''.join(h+'  '+name+'\n' for name,h in sorted(pins.items()))+'SHAS\n)\n'
s+='mkdir "$D"\ncd "$D"\n'
for name,data in [('test07.py',g),('compare.py',comp)]:
    (d/name).open('xb').write(data)
    s+="/usr/bin/python3 -I -S -B - <<'PY'\nfrom pathlib import Path\nPath('"+name+"').open('xb').write(bytes.fromhex('"+data.hex()+"'))\nPY\n"
    s+="echo '"+sha(data)+"  "+name+"' | sha256sum -c -\n"
s+="""
tmux new-session -d -s cl1207_s07_cpu -c "$D" "exec env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' nice -n 19 ionice -c 3 /home/thsxw/cl464/venv310/bin/python -B test07.py $D/trial --first-entry $F --resume-entry $R --compare $D/compare.py > $D/console.log 2>&1"
tmux list-panes -t '=cl1207_s07_cpu' -F '#S #{pane_pid} #{pane_dead}'
sha256sum test07.py compare.py
date -Is
"""
(d/'arm_cpu.sh').open('xb').write(s.encode())
print('SCRIPT',sha(s.encode()))
