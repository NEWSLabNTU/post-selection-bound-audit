from pathlib import Path
from hashlib import sha256
import difflib
D=Path(__file__).resolve().parent
b=(D.parent/'install_ready'/'HANDOFF_DT_29O.md').read_bytes()
def eq(k,v,w):
    print(k,'observed',v,'expected',w,flush=True)
    if type(v)!=type(w) or v!=w:raise ValueError(k)
eq('old bytes',sha256(b).hexdigest(),'8ed11851ee7c5dfb74ead3f392771919f01c8c04beac6262e85865b9db621948')
marker=b'\n\n'+b'\x60'*3+b'claims\n'
eq('marker count',b.count(marker),1)
s='SUPERSEDED-OK commands.json C67 保存 start、writer、runner 三项公共定义，commands1.json 至 commands6.json 按编号承载第 1 至 108 项调用并引用这些定义，六段与前缀由扫描程序配合使用，分段不能替代前缀 [C63][C65][C67][C68][C69][C70][C71][C72][C89][C92]。'.encode()
a,c=b.split(marker)
r=a+b'\n'+s+marker+c
p=D/'HANDOFF_DT_29O_r2.md'
with p.open('xb') as f:f.write(r)
data=p.read_bytes()
eq('unchanged after insertion',data.replace(b'\n'+s+marker,marker)==b,True)
eq('claim count',len([k for k in c.splitlines() if b' | ' in k]),111)
diff=list(difflib.unified_diff(b.decode().splitlines(),data.decode().splitlines(),'original','r2',n=0,lineterm=''))
print(*diff,sep='\n')
eq('added lines',diff[3:],['+'+s.decode()])
print('HANDOFF_DT_29O_r2.md',sha256(data).hexdigest())
