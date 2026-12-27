from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import difflib
say('reason: sole document refusal about two co-used modules. Scope: one SUPERSEDED-OK line, exact prior claims, new name only.')
p=home/'HANDOFF_HELD_PC.md'
t=home/'HANDOFF_HELD_PC_r2.md'
b=p.read_bytes()
pin='af1bf3505a2601e5ae6884c39506027e21e0b5a52dec9de18b7fe5012b229afd'
ck('first original',sha(b),pin)
f=rec/'doc_held_HANDOFF_HELD_PC.txt'
refusal='a9905813459d760fbebbeaa1abe72d66eab9a0b758deb741c41bf838d55a1f4a'
ck('first refusal',sha(f.read_bytes()),refusal)
ck('basis',sha((rec/'basis_held_r2.txt').read_bytes()),'bb868d2c1e9ec50a0880caf6f6b45048d02aabb0bfcce06332fe60f9dc01fbcc')
marker=b'SUPERSEDED-OK ssh_log.py '
ck('one preexisting exception',b.count(marker),1)
pos=b.index(b'\n',b.index(marker))+1
line="SUPERSEDED-OK projection_sign.py 在原发布清单中与 projection_sign_joint.py 并用。前者定义 CELL_KEYS 并生成逐颗点、配套项和区间的保留标记，原 SHA-256 为 c223652409978cdb92478568b430623b0026fb4ac0b73663f2b7af0b46c79244。\
后者第 14 行直接从前者导入 ANALYSIS、CELL_KEYS、_blank、category_of 和 load_core，第 131 行合并各颗保留标记，原 SHA-256 为 fcef416ca01d0969fc44625eb93b7107b10036d6f6969329791cbee07831aca2。两件均由原发布清单分别锁定。交班 r2 只补此并用说明并取代首稿的交班用途，保留原绑定 [C92][C945][C943]。".encode('utf8')+b'\n'
new=b[:pos]+line+b[pos:]
ck('only designated insertion',new.replace(line,b'',1)==b,True)
delimiter=b'\x60\x60\x60claims'
ck('claims block byte match',new.split(delimiter)[1]==b.split(delimiter)[1],True)
ck('bindings',len(re.findall(rb'^C[0-9]+ \| sha \| ',new,re.M)),56)
with t.open('xb') as h:h.write(new)
ck('r2 written',sha(t.read_bytes()),sha(new))
diff=''.join(difflib.unified_diff(b.decode('utf8').splitlines(True),new.decode('utf8').splitlines(True),fromfile=p.name,tofile=t.name,n=0))
with (rec/'held_r2_draft.diff').open('xb') as h:h.write(diff.encode('utf8'))
say(diff)
ck('original after',sha(p.read_bytes()),pin)
ck('refusal after',sha(f.read_bytes()),refusal)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
