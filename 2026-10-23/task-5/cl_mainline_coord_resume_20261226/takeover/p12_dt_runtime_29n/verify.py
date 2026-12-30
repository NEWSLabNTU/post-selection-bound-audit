import sys,hashlib
from pathlib import Path
def check(name,val,want):
    print(name, 'observed', val,'expected', want,flush=True)
    if val!=want: raise SystemExit(1)
src=Path(__file__).resolve()
digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
check('self',digest(src),sys.argv[1])
check('isolated',(sys.flags.isolated,sys.dont_write_bytecode),(1,True))
check('interpreter',Path(sys.executable),src.parent/'py312/Scripts/python.exe')
check('scipy artifact',digest(src.parent/'wheel/scipy-1.15.3-cp312-cp312-win_amd64.whl'),'52092bc0472cfd17df49ff17e70624345efece4e1a12b23783a1ac59a1b728ed')
import numpy,psutil,scipy
from scipy.optimize import minimize
check('versions',(sys.version_info[:3],numpy.__version__,psutil.__version__,scipy.__version__),((3,12,14),'2.3.5','7.1.3','1.15.3'))
check('venv only',Path(scipy.__file__).resolve().is_relative_to(src.parent/'py312'),True)
check('meter',psutil.Process().memory_info().rss>0,True)
check('equal',list(zip([1],[2],strict=True)),[(1,2)])
try:list(zip([1],[2,3],strict=True))
except ValueError:check('length mismatch','refused','refused')
else:raise SystemExit(1)
check('scipy.optimize.minimize', callable(minimize),True)
check('after',digest(src),sys.argv[1])
print('PC ONLY READY')
