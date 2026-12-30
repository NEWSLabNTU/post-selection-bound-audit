from pathlib import Path
import hashlib,sys
t=Path("cl_mainline_coord_resume_20261226/takeover")
d=Path(__file__).resolve().parent
base=Path(__file__).stem
o=(d/'records'/(base+'.txt')).open('x',encoding='utf8')
def ck(k,a,b):
    print(k,'observed=',a,'expected=',b,file=o,flush=True)
    if a!=b: raise SystemExit(2)
def src(path,h):
    data=path.read_bytes()
    ck(path.name,hashlib.sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig')
m=Path("cl_mainline_operations_20261222")
r=src(t/'CLAIMS_DISPATCH_FOUR_RECEIPT_TRACE_PC_20261228.txt','14b71ff6034eaa4a335418e352e0c51c7f9e48fa5a177d147f7dd16291beba1f')
ck('source current', '5f517bcc6a82ad77e52d6ab9c0d04408f57a99809a9b914b08d306c9bf862dde' in r.lower(),True)
ck('source terminal',r.strip().splitlines()[-1],'RESULT: PASS')
docname='DISPATCH_FOUR_RECEIPT_TRACE_PC_20261228.md'
paper=t/docname
pt=src(paper,'5f517bcc6a82ad77e52d6ab9c0d04408f57a99809a9b914b08d306c9bf862dde')
items={}
for raw in pt.splitlines():
    if ' | sha | T5\\' not in raw: continue
    i,tag,p,h=raw.split(' | ')
    items[i]=Path(p[3:]),h
ck('claim identifiers',sorted(items),sorted('C13 C1800 C1812 C1813 C1814 C1815 C1816 C1817 C1818 C1819 C1922 C1923 C1996 C1997 C2003 C2310 C2311 C2591 C2592 C27 C2700'.split()))
docs={}
for i,(p,h) in items.items():
    data=p.read_bytes()
    ck(i+' bound local admin reference',hashlib.sha256(data).hexdigest()==h,True)
    if i in {'C1814','C1922','C1996','C2310','C2591'}: docs[i]=data.decode('utf-8-sig')
for i in (1812,1814,1816,1818,1922,1996,2310,2591):
    a=items['C'+str(i)]
    b=items['C'+str(i+1)][0].read_text('utf-8-sig')
    ck(str(i)+' paired terminal',b.strip().splitlines()[-1]=='RESULT: PASS' and a[1] in b.lower(),True)
for n,doc,expected,receipt in [('scope','DENSE_FOUR_ISSUE_20261222_r3','39d81b837c55532952d9324467adae14c6a81d161bc7e9bbca4097f14406d38e','baafc251841aed52998e633fd49f2fd025ed2618d518c81d75b525596cb4253d'),('auth','DENSE_FOUR_AUTH_REFERENCE_20261222_r4','483a4ea880a9685177ffeb9f6c6f8eb408796fd45d5c2eb7d5f9a86ed2e21bb8','bc8c8f5f097d546ece2c2b070cef158bfadc4817842749b339731e75efcf57b0')]:
    b=src(m/('CLAIMS_'+doc+'.txt'),receipt)
    ck(n+' paired terminal',b.strip().splitlines()[-1]=='RESULT: PASS' and expected in b.lower(),True)
    docs[n]=src(m/(doc+'.md'),expected)
def at(i,num,*terms):
    line=docs[i].splitlines()[num-1]
    for word in terms: ck(i+' L'+str(num)+' '+word,word in line,True)
at('C1814',25,'runtime.accept','首颗独立签收')
at('C1814',26,'原序','原折')
at('C1922',21,'NDPNet','独立键序')
at('C1922',24,'DenseTNT','受限封装到原行与门源')
at('C1922',28,'供体序')
at('C1922',30,'N6','内存变量')
for idx in range(3):
    at('C1996',30+idx,'DenseTNT 0'+str(6+idx),'历史绑定入口','实体未核')
at('C2310',46,'NDPNet','派生流与原库身份不同')
at('C2310',48,'DenseTNT','原账本的校验机制','原文件全摘要')
at('scope',19,'对应提交和联合回执','禁止逐窗文件')
at('auth',13,'提交记录','同一原计算')
tokens=[["A","01a291c6","mcpToolCall",["#9689","receipt.end.result.acks","#9719","event.binding.seeds","#9690","#9693","#9696","B4_CLOSED","#9697","#9700","readback_sha"]],["B","01a29bc1","mcpToolCall",["#10439","G 与两端 start","双 bind","transfer","detach","本机重核均合实发清单","B2_admin","ACK","anchor","三份 B4 readback 各异"]],["C","01a29c57","mcpToolCall",["#10458","#10398","#10457","PRIMARY_RECEIVED","complete=true","release=false"]],["D","01a29c7b","agentMessage",["#10471","一次受限收件成功","原绑定及接收校验通过"]],["E","01a2b7f1","agentMessage",["预测账本","原机制留有全摘要","尚缺可独立采信的原文件全摘要"]],["F","01a29610","mcpToolCall",["K31","OWNER_CL1257_READER","L8–10","#9368","#9375","S5","同源"]],["G","01a29998","mcpToolCall",["#9375","K31","#8358","#8443","训练","原序"]],["H","01a299ab","agentMessage",["合成","未签发","训练校正","正式清单"]]]
rows=(d/'records/desk.tsv').read_text(encoding='utf8').splitlines()
ck('administrative message rows',len(rows),len(tokens))
for (k,turn,kind,terms),s in zip(tokens,rows):
    fields=s.split('\t')
    ck(k+' duty key',fields[:3],[k,turn,'handoff' if kind=='mcpToolCall' else 'reply'])
    ck(k+' exact tokens',fields[3].split(' | '),terms)
print('Local administrative trace only. 21 bound references, 8 original pairs, 2 historical scope pairs, 8 prior duty notes.')
