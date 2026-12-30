from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gate_private_o import gate
try:gate()
except BaseException as exc:
    print('private-item class',type(exc).__name__,getattr(exc,'winerror',None))
    raise SystemExit(1)
