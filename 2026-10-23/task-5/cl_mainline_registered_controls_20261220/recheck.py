from pathlib import Path
import sys, math, statistics, hashlib, json, itertools
from collections import Counter
p=Path(__file__).resolve().parent
h=p.parent/'cl999_heldout_protected_build_prep/exec_glue/cl999h'
sha=lambda b:hashlib.sha256(b).hexdigest()
manifest=(h/'SHA256SUMS_SUMMARIES_CL999H_02.txt').read_text(encoding='utf-8-sig')
out=['Python '+sys.version.split()[0]+', stdlib only. No resampling, exact on released point estimates up to floating point.']
def log(*a):out.append(' '.join(str(x) if type(x)!=float else f'{x:.10f}' for x in a))
def read(name):
    f='registered/'+name
    b=(h/'summaries'/f).read_bytes()
    assert sha(b)+' *'+f in manifest
    log('IN',name,sha(b));return json.loads(b)
def eq(a,b,tol=1e-7):assert abs(a-b)<tol,(a,b)
rec=json.loads((p/'RECEIPT.json').read_bytes()); sent=json.loads((p/'SENT.json').read_bytes())
ack=json.loads((p/'ACK.json').read_bytes());req=(p/'request.json').read_bytes();obj=json.loads(req)
assert rec['status']=='completed' and rec['id']==ack['id'] and sha(req)==sent['request_sha']
assert obj['input']==(p/'QUESTION.md').read_text(encoding='utf8') and sha(obj['input'].encode())==sent['body_sha']
assert sha((p/'ANSWER.md').read_bytes())==rec['body_sha']
assert rec['max_output_tokens']==obj['max_output_tokens']==100000 and rec['reasoning']['effort']==obj['reasoning']['effort']=='max'
assert rec['model']==obj['model']=='gpt-6.3-astra'
log('API',rec['status'],rec['model'],rec['reasoning']['effort'],rec['max_output_tokens'],rec['usage']['input_tokens'],rec['usage']['output_tokens'],rec['usage']['output_tokens_details']['reasoning_tokens'],rec['completed_at']-rec['created_at'],rec['body_sha'])
m=read('contrasts_theta.json.indexed'); t=m['tables']
sizes=sorted(Counter(x[0] for x in m['bundles'][0]['signature']).values())
assert sizes==[19,21,22,40,141]
n=sum(sizes)
possible=sorted(set(sum(i)/n for k in range(6) for i in itertools.combinations(sizes,k)))
log('5 strata',sizes,'number of possible masses',len(possible))
d=read('difficulty.json');speed=read('speed.json');r=read('action_rates.json');dis=read('displacement_v11.json.indexed')['systems']
q=(p.parent/'cl131_post_seed2_tools/phase_b/ssh_log/10200_10.4.42.241/stdout.txt').read_bytes()
assert sha(q)=='d1c7204221701ca54e766b1e4648907a2783a023b7ba6103a7bb3f78da09bfdf'
gg=json.loads(q.splitlines()[0])['supplement']['gain21_tables']['gain_appendix_mm'][:3]
assert speed['unavailable_speed_windows']==0
def num(c,a):
    z=c['counts']['windows']*c[a+'_rate']['raw'];eq(z,round(z));return round(z)
def meet(s,cells,total):
    cc=[(c['counts']['windows'],num(c,'S'),num(c,'N6')) for c in cells]
    assert list(map(sum,zip(*cc)))==[total,r[s]['S']['acted'],r[s]['N6']['acted']]
    return sum(max(0,x+y-n) for n,x,y in cc),sum(min(x,y) for n,x,y in cc)
def info(s,key):return t[key][s]
def mean(key):return info(s,key)['point']
def vars(key):
    a=info(s,key)
    assert a['day']['usable'] and a['cluster']['usable'] and a['day']['index_sha256']==m['bundles'][0]['sha256']
    return (a['day']['se']**2,*a['cluster']['components'])
def daily(key):return (n-1)*vars(key)[-1]
def cap(key,abs_mean=False):
    mu=mean(key)
    v=daily(key)-n*(1-1/min(sizes))*vars(key)[0]
    assert v>=0
    if abs_mean:mu=abs(mu)
    c=(math.sqrt(v+mu*mu)-mu)/2
    cut=max(math.sqrt(v*z*(1-z))-mu*z for z in possible)
    assert 0<=cut<=c+1e-10
    return c,cut
avg=statistics.mean
city=[];day=[];ordered=[]
for j,s in enumerate(['20261006','20261007','20261008','average']):
    log('---',s)
    if s!='average':
        for k in ['P_diff','actual_J']:
            panel=d[k][s]
            assert panel['suppressed']['cells']==0
            log(k,'original gates intersection bounds',*meet(s,panel['cells'].values(),4081))
        v=[speed['bands'][k][s] for k in ('v0<0.5','0.5<=v0<5','v0>=5')]
        lo,hi=meet(s,v,4817)
        show=[(num(c,'S'),num(c,'N6')) for c in v]
        log('speed S N counts',show,'intersection lo hi',lo,hi,'min disagreement',sum(abs(x-y) for x,y in show))
        panel=d['P_diff'][s]
        def stats(c):
            return c['H_native']['value'],c['S_rate']['day_equal']['value'],c['S - N6']['value']+c['N6 - C-med']['value']
        changes=[]
        for k in range(1,6):
            a,b=[stats(panel['cells'][f'Q{k}|'+mark]) for mark in ['L=1-26','L>=53']]
            changes.append((b[0]>a[0],b[1]>a[1],b[2]<a[2]))
            if k==5:
                log('Q5 high minus low changes H, S day rate, S gain vs C',*[x-y for x,y in zip(b,a)])
        ordered.append(changes)
        log('H up, S freq up, S gain down by Q',*[int(all(z)) for z in changes])
        size=[(c['counts']['windows'],num(c,'S')) for key,c in panel['margins'].items() if key.startswith('all Q|')]
        assert [v[0] for v in size]==[1268,1199,1614]
        for order in [size,size[::-1]]:
            k=r[s]['S']['acted'];hit=0
            for v,a in order:
                hit+=min(a,k);k=max(0,k-v)
            log('L first size',order[0][0],'missed at least',r[s]['S']['acted']-hit)
        group=dis[s]['groups']['V']
        eq(group['V'],group['group_U']-group['sigma']*group['acted_U'])
        log('displacement group d, share, V',group['group_U'],group['sigma'],group['V'])
        w=mean('S-N6')
        assert gg[j][1]==[int(s)]
        oracle3=gg[j][4]+gg[j][5]-w
        daily3=-(mean('S-C-med')+w)/3+math.sqrt((2/9)*sum(daily(k)+mean(k)**2 for k in ['S-C-med','N6-C-med','S-N6']))
        day.append((oracle3,daily3))
        log('three options excess over S window actual and daily ceiling',oracle3,daily3)
    for arm in ['S','N6']:
        a,b,c=arm+'-W-'+arm+'-recording',arm+'-allocation',arm+'-W-'+arm+'-system'
        eq(mean(a)+mean(b),mean(c))
        q=[2*x+2*y-z for x,y,z in zip(vars(a),vars(b),vars(c))]
        assert min(q)>=0 and q[1]+q[2]>q[3]
        mu=mean(a)-mean(b); se=math.sqrt(q[1]+q[2]-q[3])
        log('linear rec-minus-allocation',arm,mu,math.sqrt(q[0]),se,'component',*q[1:])
        if s=='average':
            rr=info(s,a)['cluster'];critical=(rr['high']-rr['low'])/(2*rr['se'])
            log('only arithmetic at inherited t (posthoc)',critical,mu-critical*se,mu+critical*se)
    adv=mean('S-N6')-max(mean('S-W-S-system'),mean('S-W-S-recording'))
    c0,c1,c2=cap('N6-C-med'),cap('N6-M1'),cap('S-allocation',True)
    log('5 strata worst W-S vs N; continuous, subset upper on C, M1, worse of two W-S',adv,*c0,*c1,*c2)
    if s!='average':
        city.append((adv-c0[0]-c1[0],adv-c0[0]-c1[0]-c2[0],adv-c0[1]-c1[1],adv-c0[1]-c1[1]-c2[1]))
        log('bounds by seed',*city[-1])
    else:log('fixed S vs joint stratified C/N',mean('S-N6')-c0[0],mean('S-N6')-c0[1])
log('5 strata average margins continuous, then finite, with vs without extra power to weaken W-S',*map(avg,zip(*city)))
log('three arms window excess daily cap and ratio',*map(avg,zip(*day)),sum(x[1] for x in day)/sum(x[0] for x in day))
log('number of seeds matching three directions for each quintile',*[sum(all(item) for item in tr) for tr in zip(*ordered)])
log('Cross-check completed')
(p/'RECHECK.txt').write_text('\n'.join(out)+'\n',encoding='utf8')
print(*out[-7:],sep='\n')
