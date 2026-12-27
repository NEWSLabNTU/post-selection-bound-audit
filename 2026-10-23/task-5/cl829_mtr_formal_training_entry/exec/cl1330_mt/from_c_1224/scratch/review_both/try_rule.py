import sys,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import share,supervisor as S
H=S.HOME
def fresh():
    if H.exists():shutil.rmtree(H)
    H.mkdir()
def show(t,g):print(t,share.rule('07',g),'free needed',8192*share.rule('07',g)[1])
g=dict(s08_expected=True)
fresh();show('08B expected, never sent',g)
(H/'MT_CL1330_08B').mkdir();(H/'MT_CL1330_08B/EXIT').write_bytes(b'0\n');show('08B passed, 08 number never sent',g)
(H/'MT_CL1330_ORDER_CERT_08_code').mkdir();show('08B passed, 08 folder left empty by a broken delivery',g)
(H/'MT_CL1330_ORDER_CERT_08_code/EXIT').write_bytes(b'1\n');show('08 stopped before reservation',g)
fresh();show('08 not expected',dict(s08_expected=False))
fresh();(H/'MT_CL1330_08B').mkdir();(H/'MT_CL1330_08B/EXIT').write_bytes(b'3\n');show('08B not applicable',g)
