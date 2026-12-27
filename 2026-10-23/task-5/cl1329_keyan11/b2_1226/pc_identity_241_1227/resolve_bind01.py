from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
orders=[["RESOLVE_W4ID241_DOC_20261227","722ea30974c0ab46c285c17f55c8313ccf83b07285e24e25c965c68177737c3f","19bc718712c6e13e0fc86a87cd5f2c85d0d71c92684714e4e0dc5667b7c78a64"],["DISPATCH_WOMD_FIRST_ID_241_20261227","5f89a5f95d0a5304cae96f124276395fe112c1d48351a2dd5df8747a2c6a53ac","090f1f1e3786fa5ad2c870e71cf099187fd683a350dbd8e9c444451c1cad0113"]]
d1,d2=[pair(A/(s+'.md'),h,c) for s,h,c in orders]

import re
store={}
for topic,doc,count in [('resolution',d1,19),('dispatch',d2,27)]:
    rows=[line.split(' | ') for line in doc if re.match(r'C\d+ \| (?:sha|exec) \| ',line)]
    ck(topic+' rows',len(rows),count)
    for key,op,name,h in rows:
        f=T/name[3:]
        ck(topic+' '+key+' exists',f.is_file(),True)
        b=f.read_bytes()
        obs=hashlib.sha256(b).hexdigest()
        if key in ('C1936','C1937','C1938'):
            ck(topic+' '+key+' identity only',obs==h,True)
        else:
            ck(topic+' '+key+' '+op,obs,h)
        store[key]=b
for body,receipt,tail in [('C1930','C1931','PASS'),('C1950','C1951','PASS'),('C1953','C1954','REFUSE')]:
    lines=store[receipt].decode('utf-8-sig').splitlines()
    ck(receipt+' binding',lines[1],'draft sha256 after fill: '+hashlib.sha256(store[body]).hexdigest())
    ck(receipt+' prior disposition',lines[-1],'RESULT: '+tail)
ck('original refusal rows',[int(n) for n in re.findall(rb'line (\d+): digest ',store['C1954'])],[20,21,22,23,24,26,27,28])
ck('dispatch execs',[x.split(' | ')[0] for x in d2 if ' | exec | ' in x],['C1925','C1940'])
ck('original request',hashlib.sha256(store['C1940']).hexdigest(),'23bd27d3c2e0020f1d3aea6e822c2b60ebc4b26c858ed7a2e59fed258b47d39e')
print('historical refusals preserved; no deployment or wrapper run')
