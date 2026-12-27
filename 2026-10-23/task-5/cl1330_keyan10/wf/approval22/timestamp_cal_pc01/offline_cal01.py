"""Offline handoff only. No git, sockets, remote checks, or publication."""
from pathlib import Path
from datetime import datetime
from hashlib import sha256
import os,stat,sys
D=Path(__file__).resolve().parent
T=D.parents[3]
PARENT='e1cbf1856df7eab9a6ecfa604c0f2b9e1438cb6d'
NAME='PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md'
TITLE='CL1330_Wayformer_nuPlan_7b_calibration_cosine_v1'
OPS=T/'cl_mainline_operations_20261222'
ORIGINAL=OPS/'registration_candidate'/TITLE
DEST=D/'staging'/TITLE
PINS={NAME:(11146,'e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10'),
      'SHA256SUMS':(109,'5b3bd30a808a9a5aa08cf7c944bca13956e536a7b4bbfe070138fd0241361ba6')}
def check(k,x,y):
    print(k,'expected',y,'observed',x,flush=True)
    if x!=y:raise ValueError(k)
def raw(p):
    st=p.lstat()
    check(str(p.name)+' regular',stat.S_ISREG(st.st_mode) and p.resolve(strict=True)==p,True)
    return p.read_bytes()
def readset(d):
    check('directory real',d.resolve(strict=True)==d and stat.S_ISDIR(d.lstat().st_mode),True)
    check('entries',sorted(i.name for i in d.iterdir()),sorted(PINS))
    data={}
    for k,v in PINS.items():
        data[k]=raw(d/k)
        check(k,(len(data[k]),sha256(data[k]).hexdigest()),v)
    check('sum line',data['SHA256SUMS'],(PINS[NAME][1]+'  '+NAME+'\n').encode('ascii'))
    check('original v2 in plan',PARENT.encode('ascii') in data[NAME],True)
    return data
if __name__=='__main__':
    print('OFFLINE ONLY',datetime.now().astimezone().isoformat())
    receipt=raw(D.parent/'timestamp_pc01/registration_v2_01.txt')
    check('original receipt',sha256(receipt).hexdigest(),'c4f3c9c462a24e93826edb7a48ab652e31a80194af064283017eb1a3587c72d1')
    check('historical base',receipt.splitlines()[-1].split()[-1].decode('ascii'),PARENT)
    check('original v2',sha256(raw(OPS/'PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md')).hexdigest(),
          'd00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438')
    data=readset(ORIGINAL)
    if sys.argv[1:]==['prepare']:
        check('new directory',os.path.lexists(DEST),False)
        DEST.mkdir(parents=True,exist_ok=False)
        for k,value in data.items():
            with (DEST/k).open('xb') as stream:
                stream.write(value)
                stream.flush()
                os.fsync(stream.fileno())
    else:
        check('offline check',sys.argv[1:],['check'])
    check('two exact byte matches',readset(DEST)==data,True)
    print('Offline copy only. No claim about current remote state or timestamp.',datetime.now().astimezone().isoformat())
