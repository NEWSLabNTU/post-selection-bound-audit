"""Administrative import order only. No model, CUDA execution, inputs or old job access."""
import hashlib, json, os, socket, subprocess, sys
from pathlib import Path
A=Path('/var/tmp/thsxw_mtr_womd07_139_20261210')
PY=A/'runtime/bin/python'
def need(v):
    if not v:raise ValueError
def sha(b):return hashlib.sha256(b).hexdigest()
prefix="""
import os,sys,importlib
sys.path=[p for p in sys.path if p]
from pathlib import Path
def snapshot():
    paths=set()
    for line in Path('/proc/self/maps').read_text().splitlines():
        a=line.split(maxsplit=5)
        if len(a)==6 and a[-1].startswith('/') and '.so' in a[-1].split('/')[-1]:
            p=a[-1]
            if p.endswith(' (deleted)') or os.stat(p).st_ino!=int(a[4]): raise ValueError
            paths.add(p)
    return sorted(paths)
"""
main="""
import ctypes,errno,os,subprocess,shutil,csv,io,sys
import csv,hashlib,io,json,os,sys
import numpy as np
import math,re
from collections import Counter
"""
order="""
import csv,hashlib,importlib,io,json,os,re,socket,sys,time
import numpy as np
import importlib.util,stat,subprocess,resource
from types import SimpleNamespace
"""
common="""
a=snapshot()
import argparse,io,json,os,platform,sys,time
from datetime import datetime,timezone
import torch
if torch.cuda.is_initialized() or str(torch.__version__)!='2.11.0+cu128':raise ValueError
print(json.dumps([a,snapshot()]))
"""
def run():
    need(os.getuid()==os.geteuid()==1000090 and socket.gethostname()=='newslab-server139')
    need(PY.resolve(strict=True)==PY.with_name('python3.10'))
    need(sha(PY.read_bytes())=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
    env=dict(PATH='/usr/bin:/bin',HOME='/home/thsxw',LC_ALL='C.UTF-8',PYTHONNOUSERSITE='1',
             PYTHONHASHSEED='20261007',CUDA_VISIBLE_DEVICES='',CUDA_DEVICE_ORDER='PCI_BUS_ID',
             CUBLAS_WORKSPACE_CONFIG=':4096:8',PYTORCH_CUDA_ALLOC_CONF='expandable_segments:True')
    samples=[]
    for imports in (main,order,main+order):
        r=subprocess.run([str(PY),'-Bsu','-c',prefix+imports+common],env=env,cwd='/',stdin=subprocess.DEVNULL,
                         stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        need(r.returncode==0)
        samples.append(json.loads(r.stdout))
    def keys(v):return sorted(sha(z.encode()) for z in v)
    result=[]
    for triple in zip(*samples):
        a,b,c=map(set,triple)
        result.append(dict(counts=list(map(len,triple)),missing=keys(a-b),extra=keys(b-a),
                           aligned_missing=keys(a-c),aligned_extra=keys(c-a)))
    print(json.dumps(result,sort_keys=True))
try:run()
except BaseException:sys.exit(47)
