"""Read only the named administrative papers, approved ordinary software and this script."""
import sys, json, hashlib, types
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[8]
def h(b):return hashlib.sha256(b).hexdigest()
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b: raise ValueError(k)
code,plan,refs,source=sys.argv[1:]
eq('script',h(Path(__file__).read_bytes()),code)
eq('plan',h((D/'PLAN_START.tsv').read_bytes()),plan)
table=(D/'ORDINARY.json').read_bytes()
eq('source index',h(table),refs)
book={}
for i,p,z in json.loads(table):
    content=(T/p).read_bytes()
    eq(i,h(content),z)
    if i in (6400,6401,6389,6390,6391,6370,6371,6185,6409,6245,6411,6402,6410,6404,6408):
        book[i]=content
for i,j in ((6400,6401),(6389,6390),(6370,6371),(6185,6409)):
    t=book[j].decode('utf-8-sig').splitlines()
    eq('receipt '+str(j),[t[1].split()[-1],t[-1]],[h(book[i]),'RESULT: PASS'])
eq('old refusal',book[6245].decode('utf-8-sig').splitlines()[-2:],['claim C2036 failed','RESULT: REFUSE'])
reply=json.loads(book[6391])['original']['content'][0]['text']
answer=json.loads(reply.splitlines()[1])[0]
eq('owner',answer['answer'],'同意按此范围，核齐后逐颗执行')
eq('r3 explicitly named','ASK_P09_CG_DEV_ONLY_29O_r3.md' in answer['question'],True)
eq('registration and no operational order','本单只发接入准备' in book[6400].decode('utf-8-sig'),True)
src=(D/'origin_ready.py').read_bytes()
eq('loader',h(src),source)
m=types.ModuleType('origin_ready')
exec(compile(src,'origin_ready.py','exec'),vars(m))
eq('C23',m.ORIGIN.encode() in book[6410],True)
eq('historical REVIEW',m.REVIEW.encode() in book[6404],True)
eq('context columns',b'list(range(69, 87))' in book[6408],True)
catalog=m.references(book[6411],book[6402])
eq('identity order',list(catalog),[20261006,20261007,20261008])
for i,s in enumerate(m.SEEDS):
    row=catalog[s]
    days,rec,windows,menu=map(sum,zip(*row['shared']['fold_counts']))
    eq(str(s)+' days/keys',[days,windows],[40,2915])
    eq(str(s)+' common refs',len(row['shared']['common']),6)
    eq(str(s)+' per seed refs',len(row['system']),3)
    eq(str(s)+' ordinal',i+1,s-20261005)
    print(s,'non-sensitive locators: C23 EXPECTED[seed], REVIEW line',i+2,
          'one proposed H5 digest and one logical call for each key. Current authority and live equivalence unexamined.')
eq('script.after',h(Path(__file__).read_bytes()),code)
eq('loader.after',h((D/'origin_ready.py').read_bytes()),source)
print('PASS ordinary identity sources only. No source paths resolved from code.')
