from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "4667": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "4774": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r5/foreground.sh",
  "c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b"
 ],
 "4777": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AB_FOREGROUND_29K_r2.md",
  "5fa2be8cbdb7d1be5ceb06d35461991fbd645aea168e5a3c1c20b87e476ee6bf"
 ],
 "4778": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AB_FOREGROUND_29K_r2.txt",
  "5f91c8c36be4ca17d489b4a99596fdc6ba1e1da185189950dddda7d7c885cbfc"
 ],
 "4780": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12782_10.4.42.241/stdout.txt",
  "17f5617d27bcb97a2df28a857c39a684e3669233259b0ed7501baf6cfd9384d0"
 ],
 "4783": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/worker_wf_k.py",
  "74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577"
 ],
 "4835": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/start.sh",
  "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
 ],
 "4856": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_WF_FRONT_29K.md",
  "935da7a47a94a11cd19c473d7aa769a662a84acefe8d0183302622c10bbefa19"
 ],
 "4857": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_WF_FRONT_29K.txt",
  "d4b5d067267ff4e45780cd4d50ff48b3597dea31fbc461739c44cc336fa5bc64"
 ],
 "4881": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12788_10.4.42.241/stdout.txt",
  "4b48ae4593065350125a9445e99a71eedcc1a7f7febde97595330d2bdf7f95ee"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [4777,4856]:pair(j)
import math
from datetime import datetime,timezone,timedelta
def validate_end(d,prior,tag):
    check('name',d['attempt'],tag+'29K01')
    check('first frame',prior['state'],'RUNNING')
    for k in ('bind','start_ns','attempt'):
        check(k,d[k],prior[k])
    check('station result',[d['rc'],d['state']],[0,'COMPLETE'])
    check('time order',0<d['start_ns']<prior['sample_ns']<=d['end_ns'] and d['elapsed_ns']>0,True)
    c=d['report']
    check('worker',[c[k] for k in ['worker_exit','terminal','failed_stages','unmeasured','sample_misses']],[0,'ok',[],[],0])
    names=['total','read','project-and-draw']+[w+'/'+stage for w in ('AB','none','A','B') for stage in ('generate','fit-combine','fixed','profile')]
    ss=c['stages']
    check('all stages',sorted(ss),sorted(names))
    for k in names:
        f=ss[k]
        check('stage '+k,[f['status'],f['misses'],math.isfinite(f['seconds']) and f['seconds']>=0,f['tree_peak_rss_bytes']>0],['ok',0,True,True])
    total=ss['total']
    check('wall and samples',total['seconds']<=d['elapsed_ns']/1e9 and total['tree_peak_rss_bytes']==max(row['tree_peak_rss_bytes'] for row in ss.values()),True)
    if tag=='WF':
        j=d['journal'];roles=j['events_per_role']
        check('journal done',j['last'],['returned','worker'])
        check('journal roles',[roles[k] for k in ['read','history','trajectory','consume']],[1,11716,35148,1])
    print('from/to',[datetime.fromtimestamp(d[k]/1e9,timezone(timedelta(hours=8))).isoformat() for k in ['start_ns','end_ns']])
    print('full launch s',d['elapsed_ns']/1e9,'single child HWM GiB',d['max_child_rss_bytes']/2**30)
    print('P12 measured s',total['seconds'],'sampled tree peak GiB',total['tree_peak_rss_bytes']/2**30,'bytes',total['tree_peak_rss_bytes'])

tag=sys.argv[2]
check('named',tag in ('AB','WF'),True)
n,r,prior=(12781,4774,4780) if tag=='AB' else (12787,4835,4881)
parent=Path('cl131_post_seed2_tools/phase_b/ssh_log')/(str(n)+'_10.4.42.241')
m=json.loads((parent/'meta.json').read_bytes())
check('request',[m['n'],m['host'],m['request_sha256']],[n,'10.4.42.241',pins[str(r)][1]])
check('logged bytes',(parent/'request.txt').read_text('utf-8')==v[r],True)
out=(parent/'stdout.txt').read_bytes()
err=(parent/'stderr.txt').read_bytes()
check('bytes',[sha(out),sha(err)],[m['stdout_sha256'],m['stderr_sha256']])
check('ssh status',[m['rc'],len(err)],[0,0])
validate_end(json.loads(out),json.loads(v[prior]),tag)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
