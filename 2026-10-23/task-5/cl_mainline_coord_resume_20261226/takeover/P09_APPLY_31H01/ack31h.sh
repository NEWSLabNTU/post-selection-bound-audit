nvidia-smi --help >/dev/null 2>&1 || exit $?
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -c 'from pathlib import Path
import hashlib,json,stat,os
D=Path('"'"'/home/thsxw/wf_nuplan_7b_241_a01'"'"')
assert D.resolve()==D and os.geteuid()==D.stat().st_uid==1000090 and stat.S_IMODE(D.stat().st_mode)==0o700
H=lambda raw:hashlib.sha256(raw).hexdigest()
W=lambda row:(json.dumps(row,sort_keys=True,separators=('"'"','"'"','"'"':'"'"'),allow_nan=False)+'"'"'\n'"'"').encode()
out={}
for key,c in {'"'"'s20261006'"'"': {'"'"'done'"'"': '"'"'c7408157c8a4c862309fd323b776cc9008075cdfcf95874a09745709c76c7fe5'"'"', '"'"'permit'"'"': '"'"'0dd0cd8d84c2e118d2b9105cc717f09dc31e4ef84bcc42a8d9376ce5b33d016a'"'"', '"'"'link'"'"': '"'"'00a13787b18ab6f1d802610ef0ba62f07cdb511290ccdf00fd0db2ccef47baba'"'"', '"'"'files'"'"': 9638, '"'"'size'"'"': 37678564812}, '"'"'s20261007'"'"': {'"'"'done'"'"': '"'"'a0f14ceda90aa3977104ae0fd863f11773dac1021818994226933cdfb3afa433'"'"', '"'"'permit'"'"': '"'"'989e00fb20e6aaaec851c97777fb33d4833edc74c3d7236fa30be5241f68853d'"'"', '"'"'link'"'"': '"'"'368204ada85806b1557f3c246e5d5b1ffafcd88284e162dd57769710010ca7b9'"'"', '"'"'files'"'"': 9638, '"'"'size'"'"': 37678564182}, '"'"'s20261008'"'"': {'"'"'done'"'"': '"'"'3928ebe5a0193a1f82fb19c3ef75a18a0e05636d46c1a14ca70b8617ed473e6f'"'"', '"'"'permit'"'"': '"'"'573ba21624b6a199eb4a6f07824f459bd520287f7978cf5a5e76329762a75005'"'"', '"'"'link'"'"': '"'"'236aa4d56cfdba80555da37cfb386014a5491ba0e140fa3dce31e5e9ee0a8be9'"'"', '"'"'files'"'"': 9638, '"'"'size'"'"': 37678565720}}.items():
 p=D/(key+'"'"'.ack'"'"')
 st=p.lstat()
 assert stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.geteuid() and st.st_size==207
 raw=p.read_bytes()
 a=json.loads(raw)
 assert raw==W(a) and a["stage"]==key and a["link"]==c["link"] and a["files"]==c["files"] and a["bytes"]==c["size"]
 assert H(W(dict(phase="receive_"+key,status="PASS",inventory="7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502",item13="f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6",permit=c["permit"],private=a)))==c["done"]
 out[key]=H(raw)
v=os.statvfs(D)
print(json.dumps([out,v.f_bavail*v.f_frsize,v.f_favail]))'
