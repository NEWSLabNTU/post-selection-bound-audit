import json
from pathlib import Path
HOME=Path(__file__).resolve().parent/'home'
def need(ok):
    if not ok:raise ValueError('hold')
def read(p,pin=None):
    need(p.resolve(strict=True)==p and p.is_file());return p.read_bytes()
def dest(s):return HOME/('MT_CL1330_ORDER_CERT_'+s)
