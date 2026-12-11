python3 -B - <<'PY'
from pathlib import Path
p=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sources/densetnt/formal/native')
for rel in ['utils_cython.pyx','utils.py','modeling/vectornet.py','modeling/decoder.py']:
 ls=(p/rel).read_text().splitlines(); print('FILE',rel)
 for i,l in enumerate(ls):
  if any(x in l for x in ['rand(', 'random.', 'def select_goals_by_NMS','def Normalizer','class Normalizer']):
   print('\n'.join(str(j+1)+': '+ls[j] for j in range(max(0,i-2),min(len(ls),i+(65 if 'def select_goals' in l or 'class Normalizer' in l else 4)))))
PY
