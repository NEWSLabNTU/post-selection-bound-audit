"""Arithmetic on approved aggregates and administrative status only."""
from pathlib import Path
from datetime import datetime, timedelta
from math import ceil
import json, re
here=Path(__file__).resolve().parent
t=here.parent
def txt(p):
    return (t/p).read_text('utf-8-sig')
def tab(p):
    return [s.split('\t') for s in txt(p).splitlines()[1:]]
def match(a,b):
    assert abs(float(a)-float(b))<1e-9,(a,b)
def fmt(*args):
    return ' '.join('%.9f'%v for v in args)
ab=json.loads(txt('cl1323_arm241/RECEIPT_9679.json'))
wf=json.loads(txt('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[3])
folder='cl1329_keyan11/supp_w2/r2/'
out=tab(folder+'W2_ORDERING_WOMD.tsv')
da=tab(folder+'DA_EXISTING.tsv')
print('WOMD seed W2 a b Sbest Nbest Nworst Sworst Dplus Dminus R D_A_lo D_A_hi  (last two only inequalities)')
for m,obj in enumerate([ab,wf]):
    assert len(obj['W2_side_mm'])==len(obj['gain_appendix_mm'])==4
    for i,(r,z) in enumerate(zip(obj['W2_side_mm'],obj['gain_appendix_mm'])):
        w,a,b=r[3:]
        hs,hn,p,q,rc1,rc2,R=z[3:]
        match(w,a+b)
        match(b,hn-hs)
        match(p-a,rc1)
        match(q-b,rc2)
        match(w-hn,R)
        row=out[4*m+i]
        check=[w,hs,hn,p,q,b,a,p,p-a,q,q-b,p+q,rc1+rc2,R]
        assert len(check)==len(row[2:])
        for x,y in zip(check,row[2:]): match(x,y)
        print(*row[:2],fmt(w,a,b,p,p-a,q,q-b,p+q,rc1+rc2,R,w-q,w+p-a))
        if i==1 and m==0: print('AB07 f0 signed equalizer (%) and minimum non-inferior (%)',fmt(100*w/hn,max(0,100*w/hn)))
print('AB seed W2 DA Doff')
dx=tab('cl1303_keyan10_mainlines/paper/DISPLACEMENT.tsv')
db=tab('cl1303_keyan10_mainlines/paper/BANDS.tsv')
ct=tab('cl1304_keyan10_execution/paper/CONTROL.tsv')
for j,domain in enumerate(['WOMD','nuPlan held-out']):
    rows=[l for l in dx if l[0]==domain and l[2]=='S-N6' and l[3]=='D\u2032']
    assert len(rows)==4
    for i,l in enumerate(rows):
        w=float(l[8]) if j else ab['W2_side_mm'][i][3]
        d=float(l[9])
        k=da[4*j+i]
        for x,y in zip([w,d,w-d],k[2:5]):match(x,y)
        print(domain,l[1],fmt(w,d,w-d))
print('held-out seed S-C N_A-C U-C S-U S-N_A N_A-U N_off-C')
vals=[]
for l in rows:
    key=l[1]
    s,=[float(v[3]) for v in db if v[0]==domain and v[1]==key and v[2]=='S-C-med']
    u,=[float(v[2]) for v in ct if v[1]==key and v[0]=='S-A-S']
    d=float(l[9])
    v=[s,s-d,s-u,u,d,u-d,d-float(l[8])]
    match(u,d+v[-2])
    vals.append(v)
    print(key,fmt(*v))
for x in zip(*vals):match(sum(x[:3])/3,x[3])
a=txt(here/'SITE241.txt')
b=txt(here/'SITE139.txt')
admin=json.loads(a.splitlines()[128])
I=admin['cache']['init_seconds']
print('K6 seconds since cache (NOT G), I, RSS_GiB, host_GiB, gap_GiB, max_G_48s, max_G_64s',fmt((admin['at_ns']-admin['cache']['at_ns'])/1e9,I,admin['original_memory_kib']['VmRSS']/2**20,admin['host_memavailable_bytes']/2**30,(107045211160-admin['host_memavailable_bytes'])/2**30,*[((hours-2)*3600-I)/133.5 for hours in [48,64]]))
marks={int(k):(int(stamp),int(v)) for k,stamp,v in re.findall(r'^mark (\d+) (\d+) (\d+)',a,re.M)}
last,part=marks[5546]
done=2866008+(part-1203070)
n=3150786
base=datetime.fromisoformat(a[:25])
def date(dt):return dt.strftime('%m-%d %H:%M')
print('06 done / left / interval / actions per sec / compute / handoff if +2h')
for k in [5346,5496]:
    sec0,v0=marks[k]
    r=(part-v0)*1e9/(last-sec0)
    end=base+timedelta(seconds=(n-done)/r)
    print(done,n-done,5546-k,round(r,3),date(end),date(end+timedelta(hours=2)))
print('provisional HP07 and hypothetical streamlined new K6, includes 2h scenario wrap, not tested')
for hp,g in [(30.38,1367),(56.88,1650)]:
    quote=ceil(I+133.5*g)+7200
    elapsed=I+107*g+106*9+7200
    ready=end+timedelta(hours=2+hp)
    print('HP07 h',hp,'ready',date(ready),'G',g,'quote h',round(quote/3600,2),'wall scenario h',round(elapsed/3600,2),'K6 end',date(ready+timedelta(seconds=elapsed)))
v7=int(re.search(r'^C_COUNT 3111 (\d+) ',b,re.M)[1])
life=int(re.search(r'^ *4126006 +2496744 +\w +(\d+)',b,re.M)[1])
prev=txt('cl829_mtr_formal_training_entry/exec/cl1312_139/c1312018_139.out')
ts0,v0=map(int,re.findall(r'^C_COUNT (\d+) 2841 (\d+)',prev,re.M)[-1])
t7=datetime.fromisoformat(b[:25])
remote=datetime.fromisoformat([l for l in b.splitlines() if re.match(r'^2026-12-18T.*08:00$',l)][-1])
print('139 basis rate / projected C7 / both incl 6.605h for F8 and closure')
for mode,r in [('recent',(v7-v0)/(remote.timestamp()-ts0/1e9)),('since process start',v7/life),('slower',8.824)]:
    e=t7+timedelta(seconds=(n-v7)/r)
    print(mode,round(r,3),date(e),date(e+timedelta(seconds=n/r,hours=6.605)))
