date -Is
python3 -B - <<'PY'
import sys,importlib.util
print(sys.version,sys.executable)
for x in ['torch','numpy','Cython','torch_geometric','pytorch_lightning','scipy']:
 s=importlib.util.find_spec(x); print(x,s.origin if s else None)
PY
ls -d /mnt/p5plus/thsxw/*
find /mnt/p5plus/thsxw -maxdepth 4 -name pyvenv.cfg -print
