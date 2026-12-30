"""Local documentation correction only. No dispatch or replay."""
import difflib,hashlib
from pathlib import Path
o=Path(__file__).resolve().parent
t=o.parents[3]
d=t/'cl_mainline_coord_resume_20261226/takeover'
n='RESOLVE_CARD27_243_LOCAL_RESULT_20261227'
a=d/(n+'.md')
b=d/('CLAIMS_'+n+'.txt')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
eq('order',sha(a),'60979b84b5b4af98861e8e12dde86a49ecd0e40efe56880f17c23a383ae1129a')
eq('receipt',sha(b),'9ff802255cc134dab8d251b8d52a2f8a14b11e510bd3f0d9057acc9e6eb458f3')
lines=b.read_text('utf-8-sig').splitlines()
eq('last',lines[-1],'RESULT: PASS')
eq('bound',lines[1],'draft sha256 after fill: '+sha(a))
refs={}
for row in a.read_text('utf8').splitlines():
    if ' | sha | ' in row:
        k,_,name,h=row.split(' | ')
        refs[k]=t/name[3:]
        eq(k,sha(refs[k]),h)
eq('count',len(refs),17)
old=refs['C2182']
first=refs['C2183'].read_text('utf8').splitlines()
eq('first',first[-1],'RESULT: REFUSE')
eq('reason',first[-5],"C30 UNKNOWN KIND 'value'")
eq('first matches',sum(l.endswith(' | MATCH') for l in first),29)
line=refs['C2178'].read_text('utf8').splitlines()[0]
eq('whole line',line,'0, NVIDIA GeForce RTX 5090, 14491, 32607, 94')
src=old.read_bytes().decode('utf8')
old30=next(x for x in src.splitlines() if x.startswith('C30 | value | '))
new30='C30 | line | '+old30.split(' | ')[2]+' | 1 | contains "'+line+'"'
extra=[]
for i,p in enumerate([old,refs['C2183'],a,b],31):
    extra.append(f'C{i} | sha | T5\\{p.relative_to(t)} | {sha(p)}')
note='修订与处置（{{NOW}} 台北）　首次文证因 C30 的 value 类型未获原程序识别而被拒。按本次处置单仅将 C30 改为 line，逐字绑定同一 stdout 第 1 行，正文单列百分数单位。C13 仍绑定整份输出，原读数和判断不变。原稿与拒件原样保留，未再接站。[C10][C13][C30][C31][C32][C33][C34]'
eq('unit occurrence',src.count('利用率 94% [C30]'),1)
dst=src.replace('利用率 94% [C30]','利用率（百分数）94 [C30]').replace(old30,'\n'.join([new30,*extra])).replace('\x60\x60\x60claims',note+'\n\n\x60\x60\x60claims')
eq('original SHA rows unchanged',[x for x in dst.splitlines() if ' | sha | ' in x][:29]==[x for x in src.splitlines() if ' | sha | ' in x],True)
new=old.with_name(old.stem+'_r2.md')
with new.open('xb') as f:f.write(dst.encode())
with (o/'records/resolve12752.diff').open('x',encoding='utf8',newline='') as f:
    f.writelines(difflib.unified_diff(src.splitlines(True),dst.splitlines(True),old.name,new.name,n=0))
print('draft',sha(new))

