#!/bin/bash
nvidia-smi --help </dev/null >/dev/null 2>&1 || { printf '%s\n' HOLD; exit 75; }
set -euo pipefail
umask 077
ulimit -c 0
exec 2>/dev/null
trap 'printf "%s\n" HOLD' EXIT
cd /home/thsxw/WF_W06_30H
[[ "$(hostname)" == newslab-server-241 && "$(id -u)" == 1000090 && "$(id -un)" == thsxw && "$(pwd -P)" == "$PWD" ]]
py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
printf '%s  %s\n' '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8' "$py" | sha256sum --status --strict -c -
exec env -u LD_PRELOAD -u LD_LIBRARY_PATH -u BASH_ENV -u ENV CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 "$py" -IB -X utf8 -c '
import hashlib,json,sys
from pathlib import Path
try:
    loader_bytes=bytes.fromhex("222222496d706f7274207468652065786163742041504920696e20746865206f726967696e616c2069736f6c617465642070726f6365737320776974686f7574206c6f63616c207061746820736561726368696e672e2222220a696d706f7274207379732c686173686c69622c74797065732c7a697066696c652c696f0a0a646566206c6f61642862756e646c652c6578706563746564293a0a20202020696620747970652862756e646c6529206973206e6f74206279746573206f7220686173686c69622e7368613235362862756e646c65292e6865786469676573742829213d65787065637465643a72616973652056616c75654572726f72282762756e646c6527290a202020206966206e6f74207379732e666c6167732e69736f6c61746564206f72206e6f74207379732e646f6e745f77726974655f62797465636f6465206f72207379732e666c6167732e6f7074696d697a653a72616973652056616c75654572726f72282772756e74696d6527290a202020206e616d65733d2827616e63686f725f6b272c27636f6e74726163745f68272c276f726465725f68272c27686f6c6465725f6b272c2761646d697373696f6e5f6b27290a20202020696620616e79286e20696e207379732e6d6f64756c657320666f72206e20696e206e616d6573293a72616973652056616c75654572726f7228276f6363757069656427290a2020202077697468207a697066696c652e5a697046696c6528696f2e4279746573494f2862756e646c652929206173207a3a0a20202020202020206966206c656e287a2e6e616d656c697374282929213d6c656e28736574287a2e6e616d656c697374282929293a72616973652056616c75654572726f7228276475706c696361746527290a2020202020202020666f72206e20696e206e616d65733a0a2020202020202020202020206d3d74797065732e4d6f64756c6554797065286e290a2020202020202020202020207379732e6d6f64756c65735b6e5d3d6d0a2020202020202020202020206578656328636f6d70696c65287a2e72656164286e2b272e707927292c6e2c2765786563272c646f6e745f696e68657269743d54727565292c76617273286d29290a2020202072657475726e207379732e6d6f64756c65735b2761646d697373696f6e5f6b275d0a")
    if hashlib.sha256(loader_bytes).hexdigest()!="89fe7038b7cb55cf1a814db2e2342f0a21cd79be00aca73f696c2416636da400":
        raise ValueError("loader")
    pin="e64a1dc079263ca42e267c7dff48e9d0326511687cc2b994e7606aa83fd585e4"
    boot={}
    exec(compile(loader_bytes,"boot_k.py","exec",dont_inherit=True),boot)
    api=boot["load"](Path("batch_m.pyz").read_bytes(),pin)
    api.h.host()
    import re
    h=api.h
    o,b=h.ONCE,h.BATCH
    h._dir(h.HOME)
    h._dir(o)
    def exists_dir(p):
        try:h._dir(p)
        except FileNotFoundError:return False
        return True
    def outer(r):
        v=h._marker(o/("W06-"+r+".outer"),True)
        if v is None:return None
        k=b"" if r=="K" else r.encode()+b" "
        m=re.fullmatch(b"START "+k+rb"[1-9][0-9]*\n(?:OUTER "+k+rb"([0-9]{1,3})\n)?",v)
        h.need(m is not None)
        return "START" if m[1] is None else int(m[1])
    def brief(p,*fields):
        row=h._admin(p)
        if row is None:return None
        out={}
        for key in fields:
            value=row[key]
            if key in ("state","status"):h.need(value in ("HOLD","EXIT_CHAIN_OK"))
            elif key=="stage":h.need(value in ("custody","admit","predictions","runtime","record","single_pass","commit"))
            else:h.need(type(value) is int and (-255<=value<=255 if key=="rc" else 0<value<10**20))
            out[key]=value
        return out
    found=exists_dir(b)
    a=dict(batch=found,outer=outer("K"))
    if found:
        for name in ("claimed","ready","HOLD"):
            a[name]=h._marker(b/(name+".json"))
        a["terminal"]=brief(b/"terminal.json","status","at")
    for r in ("06","07"):
        job=o/("W06-"+r)
        x=a[r]=dict(outer=outer(r),once=exists_dir(job))
        if found:
            x["accepted"]=h._marker(b/("accepted-"+r+".json"))
            x["wait"]=brief(b/("wait-"+r+".json"),"state","rc","at")
            x["hold"]=h._marker(b/("hold-"+r+".json"))
        if x["once"]:
            x["claim"]=h._marker(job/"claim.json")
            x["before_target"]=h._marker(job/"before_target.json")
            x["HOLD"]=brief(job/"HOLD.json","stage","utc_ns")
            x["exit"]=brief(job/"EXIT.json","rc","time_ns")
    print(json.dumps(a,sort_keys=True,separators=(",",":")),flush=True)
except BaseException:
    print("HOLD",flush=True)
    sys.exit(75)
'
