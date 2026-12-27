"""Coordinator readback of accepted projections. CPU-only, no network, no stream access.
First: own SHA, SSH ticket, two approved file digests. Joint: append metadata, tail and closing proof digests.
No point, endpoint, input file path from the proof, or coverage count is printed.
"""
from pathlib import Path
import sys,hashlib,re,math,json
sha=lambda data:hashlib.sha256(data).hexdigest()
def check(label,v,w):
    print(label,'observed',v,'expected',w,flush=True)
    if v!=w:raise SystemExit(1)
def true(label,b):check(label,bool(b),True)
def get(path,pin):
    buf=path.read_bytes()
    check(path.name,sha(buf),pin)
    return json.loads(buf)
def interval(b):
    return isinstance(b,list) and len(b)==2 and all(type(t) in (float,int) and math.isfinite(t) for t in b) and b[0]<=b[1]
def iso(job,name):
    check(name+' child',job['program'],APP['programs'][name])
    check(name+' exit',job['rc'],0)
    check(name+' stderr',job['stderr'],sha(b''))
    true(name+' process',0<job['started']<=job['ended'] and job['pid']>0)
check('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
true('mode',len(sys.argv) in (5,8))
ticket,fp,proof=sys.argv[2:5]
true('ticket',re.fullmatch(r'[0-9]{4,}_10\.4\.42\.241',ticket))
APP=get(Path(r'cl829_mtr_formal_training_entry\exec\cl1330_mt\sc_one_visit_pc_1227\contract_resource.json'),'f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b')
root=Path(r'cl_mainline_private_20261226\mtr_womd_sc_resume_1227')
r=get(root/'first.json',fp)
p=get(root/'first.proof.json',proof)
check('ticket first',p['ticket'],ticket)
for k,key in [('request','request'),('port','script'),('contract','contract'),('release','release')]:
    check('first '+k,p[k],APP[key])
check('receiver',p['receiver'],'3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5')
check('first binding',p['member'],fp)
iso(p['process'],'first')
c=p['custody']
check('original receipt',c['reference'],APP['reference'])
check('main',c['main'],'c40f857ffad0db9efbd6a69c892c5db57cca52cb8bf70e8156d227a3d713573b')
check('held',c['holds'],'3f4ae5e817c2dfd6dce35459b530479a037af5843ca507335256ab65aa657aeb')
check('first members',len(c['files']),25)
check('unique paths',len(dict(c['files'])),25)
check('batch',tuple(r[x] for x in ('contrast','support','n','unit')),('S|F0-CG|F0','all',5858,'mm'))
true('first result present',math.isfinite(r['point']) and interval(r['ordinary95']))
check('anchor',r['verified_W2_cells'],12)
true('control',r['same_route_W2'] is True)
seeds=[20261006,20261007,20261008]
check('CG seed ids',[x['seed'] for x in r['source']],seeds)
for i,s in enumerate(r['source']):
    true(str(i)+' source',s['length']==8*5858 and s['offset']>0 and re.fullmatch('[0-9a-f]{64}',s['operand']))
    true(str(i)+' closure',0<=s['cg_closed']<=5858 and (s['identity']=='first-acceptance-only' or
         s['identity']=='first-acceptance+closed' and s['cg_closed']>0))
if len(sys.argv)==8:
    mp,tp,cp=sys.argv[5:]
    term=get(root/'complete.json',cp)
    meta=get(Path(r'cl131_post_seed2_tools\phase_b\ssh_log')/ticket/'meta.json',mp)
    table=get(root/'tail.json',tp)
    check('joint ticket',term['ticket'],ticket)
    check('both phases',(term['first'],term['metadata'],term['tail'],term['verified_frames']),(proof,mp,tp,2))
    check('admin',(str(meta['n'])+'_'+meta['host'],meta['request_sha256']),(ticket,APP['request']))
    check('exits',(meta['rc'],term['ssh_rc'],term['wrapper_rc'],term['overdue']),(0,0,0,False))
    check('complete digests',term['raw'],[meta['stdout_sha256'],meta['stderr_sha256']])
    check('empty stderr',meta['stderr_sha256'],sha(b''))
    iso(term['process'],'tail')
    true('sequential',term['process']['started']>=p['process']['ended'])
    true('extra summary',term['extra'][0].endswith('/joint/a01/MTR_F_STATISTICS_PRIVATE.json') and term['extra'][1]==c['statistics'])
    f=table['by_support']['all']['pairs']['CG|F0']
    true('same early row',all(f[k]==r[k] for k in ('point','ordinary95')))
    h=table['H']
    check('native',(h['basis'],h['unit'],h['support'],h['joint95']),('native_single_swap','mm','all',None))
    true('H seed intervals',[i['seed'] for i in h['seed']]==seeds and all(interval(i['existing95']) for i in h['seed']))
    ten=['N1|F0','N2|F0','N3|F0','N4|F0','N5|F0','N6|F0','N6-1se','C|F0','CG|F0','M1']
    for key,n in [('all',5858),('own',table['n_replaceable'])]:
        t=table['by_support'][key]
        d=table['donor'][key]
        true(key+' support',d['n']==t['n']==n and 0<=n<=5858)
        if n<=4:
            true(key+' suppressed',t==d=={'n':n})
            continue
        arms=[a for a in ten if a not in table['missing']]
        true(key+' family',t['comparison_order']==arms and set(t['pairs'])==set(arms)
             and set(t['arms'])==set(arms+['S|F0']))
        true(key+' paired intervals',t['coverage']==(0 if t['undefined_draws'] else len(arms)) and
            all(all(v[a] is None if t['undefined_draws'] else interval(v[a]) for a in ('ordinary95','simultaneous95'))
                for v in t['pairs'].values()))
        true(key+' counts',[x['seed'] for x in t['counts']]==seeds and
            all(set(x['acted'])=={'S|F0','N6|F0','CG|F0'} for x in t['counts']))
        true(key+' donor','point' in d and (interval(d['A95']) if d['missing'] is None else d['A95'] is None))
check('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
