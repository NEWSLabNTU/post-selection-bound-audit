nvidia-smi --query-gpu=index,name,uuid,memory.total,memory.free,driver_version --format=csv || exit 3
set -eu
export LC_ALL=C
date -Is
hostname
uname -mr
lscpu | grep -E 'Architecture:|CPU\(s\):|Model name:|Socket\(s\):|Core\(s\) per socket:'
grep -E 'MemTotal|MemAvailable' /proc/meminfo
command -v tmux
tmux -V
v=/home/thsxw/cl464/venv310
df -PB1 "$v"
"$v/bin/python" -IBS -V
nice -n 19 "$v/bin/python" -IBS - <<'PY'
import pathlib,hashlib,importlib.metadata as md
base=pathlib.Path('/home/thsxw/cl464/venv310')
for p in sorted((base/'lib').glob('python*/site-packages')):
 for d in sorted(md.distributions(path=[str(p)]),key=lambda x:str(x._path)):
  if not d._path.resolve().is_relative_to(base): continue
  r=d._path/'RECORD'
  print(d.name,d.version,hashlib.sha256(r.read_bytes()).hexdigest() if r.is_file() and r.resolve().is_relative_to(base) else '-')
PY
date -Is
