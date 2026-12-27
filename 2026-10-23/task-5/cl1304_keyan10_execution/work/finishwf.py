from context4 import *
q=[('seed','segment','phase_number','original_console','original_line','seal_printed_sha256','end_taipei','rc','sealed','elapsed_s','source_admin','source_event')]
idx={};ts={}
for i,z in enumerate(doc("SS51"),1):
 m=re.fullmatch(r'(waiter_s0([678])\w*/console_(\d+)_(reference|actions|positive|zero_gates)\.txt):(\d+):SEALED ([0-9a-f]{64})',z)
 if m:
    f,s,n,t,a,d=m.groups()
    key=(int(s),t,int(n));assert key not in idx
    idx[key]=(f,a,d,i)
assert len(idx)==len(set(x[2] for x in idx.values()))==39
for code in ['SS18','SS48']:
 for i,l in enumerate(doc(code),1):
    if code=='SS18':
        if re.fullmatch('waiter_s0[678].*',l): cur=int(l[9])
        if not l.startswith('{"kind": "segment_end"'):continue
    else:
        cur=8
        if not l.startswith('waiter_s08_later {"kind": "segment_end"'):continue
        l=l.split(' ',1)[1]
    v=json.loads(l);key=(cur,v["segment"],v["n"])
    assert v['sealed'] is True and v['rc']==0
    if key in ts:assert ts[key][0]==v
    ts[key]=(v,code+':'+str(i))
assert set(idx)==set(ts)
for key in sorted(idx):
 f,a,d,i=idx[key];v,src=ts[key]
 q.append((*key,f,a,d,v['time'],0,True,v.get('wall_seconds','NA'),'SS51:'+str(i),src))
for item in readtsv(identify('WW54')):
 s=int(item['seed'])
 for k,f in [('reference','reference_seal'),('actions','F_seal')]:assert [z[2] for a,z in idx.items() if a[0:2]==(s,k)]==[item[f]]
for l in doc('WW22'):
 if l.startswith('SEG ') and ' SEAL_OK ' in l:
    assert idx[7,'positive' if int(l.split()[1]) else 'zero_gates',int(l.split()[1])][2]==l.split()[4]
x=json.loads(row('SS51',105))
assert x["status"]=="completed" and x["rearms"]==0 and x['result']=='chain complete'
for i in [34,39,55,60,65,80,85,90]:
 assert json.loads(row('SS51',i))['status']=='completed'
start=[json.loads(z.split(' ',1)[1])for z in doc('SS48') if z.startswith('waiter_s08_later ') and '"kind": "segment_start"' in z]
assert [x['n']for x in start]==list(range(11))
for e in start:
 assert 'FLAGS '+Path(e['output']).name+' failure False seal True' in doc('SS48')
 if e['n']:assert e['filled']['zero_gates_seal_sha256']==idx[8,'zero_gates',0][2]
release=row('SS48',93)
assert release in doc("WW08") and json.loads(row("SS48",12).split(' ',1)[1])['release_sha256']==release.split()[1]
assert json.loads(row("SS48",36).split(' ',2)[2])==json.loads(row("SS51",90))
print('matched',len(q)-1)
tab('wayformer/SEALED39.tsv',q)
tab('wayformer/WF08_STATUS.tsv',[('source','line','original_event')]+[(k,n,row(k,n))for k,ns in [('SS48',[1,12,14,34,35,36,92,93]),('SS51',[1,80,85,90,102,105])]for n in ns])
