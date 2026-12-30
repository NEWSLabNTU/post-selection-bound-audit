from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from page_review_o import prepare
try:prepare()
except BaseException as exc:
    print('private-item class',type(exc).__name__,getattr(exc,'winerror',None))
    raise SystemExit(1)
