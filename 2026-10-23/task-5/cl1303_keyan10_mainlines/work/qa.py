from context3 import *
reports=[('auto','K12','K13'),('wf','C08','C09'),('site2','O03','O04'),('paper2','S06','S07'),('dense','J65','J66'),('ndp','J67','J68')]
def receipt(a,b):
    r=doc(b)
    assert r[1].split()[-1]==sha(identify(a)) and r[-1]=='RESULT: PASS',(a,b)
    return r
def validate():
    refs={}
    def add(k,group,h=None):
        p=identify(k)
        assert p.is_file() and p.resolve().is_relative_to(T) and 'custody_local_only' not in str(p)
        d=sha(p)
        if h:assert h==d,(k,group)
        if k in refs:assert refs[k][:2]==[str(p),d]
        else:refs[k]=[str(p),d,[]]
        if group not in refs[k][2]:refs[k][2].append(group)
    outs=[('report','sha256','claims','receipt','receipt_sha256','open_refs','status')]
    for stem,k,t in reports:
        rec=receipt(k,t)
        add(k,'reports');add(t,'receipts')
        pins=readtsv(F/'work'/(stem+'.refs'))
        assert len(pins)==int(rec[2].split()[1]) and len(pins)==len(set(r['claim'] for r in pins))
        for r in pins:
            code,h,p,n=[r[x] for x in ('code','sha256','path','claim')]
            assert p==str(identify(code)) and ('['+n+']') in identify(k).read_text('utf8')
            assert (n+' sha '+p+' expected '+h+' | observed '+h+' | MATCH') in rec
            add(code,stem+':'+n,h)
        outs.append((str(identify(k).relative_to(F)),sha(identify(k)),len(pins),identify(t).name,sha(identify(t)),0,'digest and receipt MATCH'))
    for k in 'I44 I45 I46 I48 I40 I41 O10 I37 I43 I06 I07 I08 H00 V82 V83 Q13 I16 G06 L01 G05 G08 W02 W04 X01 X05 X06 Y16 Z05 Z19 V70 G00 G14 G15 L07 L27 T06 T07 T08 T09 T10 T11 T12 T13 H20 H21 H22 M19 M31 H14 Y26'.split():add(k,'coordination')
    a=readtsv(identify('I03'))
    assert [int(x['负责人原话行']) for x in a]==[i for i in range(12,len(doc('I00'))+1) if row('I00',i).strip()]
    assert all(x['原文']==row('I00',int(x['负责人原话行'])) and x['原件SHA256']==sha(identify('I00')) for x in a)
    assert sha(identify('H00'))=='b5aef779f1938fcf16f849ee328823930ea0158d293d71be0db9a8225f5e8cdf'
    for k,t in [('H00','V82'),('I08','I07'),('Y23','Y25'),('Y24','Y26'),('W10','V79')]:receipt(k,t)
    assert [sha(identify(k)) for k in ['Y23','W10']]==[row('I00',n) for n in [19,40]]
    for r in readtsv(identify('I06')):
        assert sha(E/r['member'])==r['sha256']
    for k in ['I48','T10']:assert sha(identify(k))==sha(identify('I48'))
    assert 432760+2718026==3150786 and 718+5140==5858
    assert (49+5*2400+32)*14451==174582531 and 2*9446433+36729==18929595
    assert (2*50416+1399)/3600==28.3975
    p=readtsv(identify('S02'))
    for x in p[:2]:
        c,y,b,n,s,z,f,g,r,u,v,w=[float(z) for z in list(x.values())[5:17]]
        assert max(map(abs,[c+y-n,z-y-b,c+z-s,f-n/s,g-y/z,r+u+v-1,w+g-1]))<1e-12
    assert len(p)==10 and all(r['通过']=='NA' for r in p[2:])
    checks=readtsv(identify('S08'))
    print('checks',len(checks),max(float(a['绝对差']) for a in checks))
    for keys in ['I06 I07 Y26 I24 V82 V83 H27','I37 K10 C07 S01 J71 J76']:
        key=min(keys.split(),key=lambda x:sha(identify(x)))
        print('sample',key,sha(identify(key)),len(doc(key)))
    print('rulings',len(a),'paths',len(refs),'claims',sum(r[2] for r in outs[1:]))
    tab('work/RECHECK.tsv',outs)
    tab('SOURCES_CL1303.tsv',[('代号','本机路径','sha256','有效报告与锚点或用途')]+[(k,q,d,', '.join(ns)) for k,(q,d,ns) in sorted(refs.items())])
if __name__=='__main__':validate()
