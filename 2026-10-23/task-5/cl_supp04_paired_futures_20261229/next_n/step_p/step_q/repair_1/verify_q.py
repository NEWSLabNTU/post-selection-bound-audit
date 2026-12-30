"""Run once from this directory or use an absolute path with python -IB -u."""
from pathlib import Path
import sys, json, csv, datetime
from copy import deepcopy
from dataclasses import replace

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from intake_q import rec, sha, sources, check, t5

def verify_files():
    for i,p,h in sources():
        check('source '+str(i),sha(p),h)
    for line in (rec/'freeze.txt').read_text('utf8').splitlines():
        f,h=line.split()
        check(f,sha(t5/f),h)


print('Start',datetime.datetime.now().astimezone().isoformat(),sys.executable)
print('Freeze',sha(rec/'freeze.txt'))
verify_files()
files={i:p for i,p,h in sources()}
sys.path[1:1]=[str(files[i].parent) for i in (31,33,34)]
import route_h as r
import sample_q as sample
from check_cell_q import check_cell
for i,mod in ((31,sample.h),(32,sample.d),(33,sample.e),(34,r)):
    check('module '+str(i),Path(mod.__file__).resolve(),files[i].resolve())

ncheck=nreject=0
def ok(tag,got,want):
    global ncheck
    ncheck+=1
    check('case '+str(ncheck)+' '+tag,got,want)


def reject(tag,reason,fn,**args):
    global nreject
    nreject+=1
    try:
        fn(**args)
    except ValueError as exc:
        ok(tag,str(exc),reason)
    else:
        ok(tag,'accepted',reason)


def change(doc,path,v):
    obj=deepcopy(doc)
    row=obj
    for k in path[:-1]:
        row=row[k]
    row[path[-1]]=v
    return obj


def offer(s,key,receipt=True):
    ((producer,path),(_,meaning,_)),=[a for a in r.catalog(s).items()
                                       if a[1][0]==key and a[0][0]!='A32']
    return r.Offer(s,producer,path,meaning,'@prior',receipt,proof)


def wire(v):
    return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')


def catalog_rows(s):
    native={}
    a32={}
    for (source,path),(key,meaning,needs) in r.catalog(s).items():
        if source=='A32':
            a32[key]=path
        else:
            native[key]=(source,path,meaning,','.join(needs))
    return [(s.domain,s.model,k,*v,a32.get(k,'')) for k,v in sorted(native.items())]


proof=r.Proof(True,True,True,True,True,True,True)
womd=('AutoBot','NDPNet','Wayformer','MTR','DenseTNT')
devs=('AutoBot','Wayformer','MTR')
cells=[('WOMD',m) for m in womd]+[('nuPlan_dev',m) for m in devs]
matrix=list(csv.DictReader((here/'cells_q.tsv').read_text('utf8').splitlines(),delimiter='\t'))
ok('matrix',[(x['domain'],x['model']) for x in matrix],cells)
manifest=[]
for domain,model in cells:
    dev=domain=='nuPlan_dev'
    view='@registered' if dev else ('F0-29' if model in ('NDPNet','DenseTNT') else 'F0')
    s=r.Scope(domain,model,'@same',view,'@sourceOrder','@originalPool')
    print('CELL',domain,model)
    manifest.extend(catalog_rows(s))
    base,inc=sample.make(s)
    before=wire(base),inc
    doc=json.loads(inc)
    expected=52 if dev else 144
    def run(**kw):
        args=dict(base=base,increment=inc,source=s,proof=proof)
        args.update(kw)
        return check_cell(s,**args)
    z=run()
    f=z.new
    ok('one cell',(len(f),z.complete,z.missing,z.gaps),(expected,True,(),()))
    ok('common wire',run(base=wire(base),increment=doc)==z,True)
    ok('base only gaps',len(run(increment=None).missing),4 if dev else 18)
    ok('supports',[f[g+'.n'] for g in ('all','all_eligible','near','near_eligible')],[9,3,2,1])
    ok('eligible from legal action',f['all_eligible.metrics.speed']['speed_bins_n'],[1,0,2])
    ok('speed incl missing',f['all.metrics.speed']['speed_bins_n']+[f['all.metrics.speed']['missing']],[3,3,2,1])
    ok('speed shares',f['all.metrics.speed']['speed_bins_share'],[3/8,3/8,2/8])
    ok('speed by peak',f['all.speed_x_peak'],[[3,0,0,0,0,0],[2,0,0,0,0,1],[1,0,0,0,1,0],[1,0,0,0,0,0]])
    ok('missing acceleration',f['all.metrics.long_peak']['missing'],1)
    ok('threshold shares',f['all.metrics.long_peak']['threshold_share'],[1/8]*4)
    ok('distance definitions',list(map(z.definitions['distance_definition'].get,['nearest_last','nearest_min'])),
       ['object_last_valid_to_fixed_origin','object_valid_to_fixed_origin'] if dev else
       ['paired_centres_anchor_only','paired_centres_history_including_anchor'])
    a,b=[f['all.metrics.'+k] for k in ('nearest_last','nearest_min')]
    ok('own denominators',(a['valid'],a['missing'],b['valid'],b['missing']),(9,0,9,0) if dev else (6,3,8,1))
    ok('at most two metres',(a['threshold_share'][0],b['threshold_share'][0]),(4/9,4/9) if dev else (2/6,4/8))
    ok('prior only',(f['near.metrics.nearest_last']['threshold_share'][0],f['near.metrics.nearest_min']['q'][0]),
       (1.,2.) if dev else (None,1.))
    if dev:
        ok('top1',a['top1'],{'windows':1,'recordings':1,'vehicle_days':1})
        ok('actual axes',[v[0] for v in f['count.actual.all']],[14,15,31,32,44,45,64,65])
        ok('same size distinct qualification',[f['count.actual.'+k][3] for k in ('eligible','no')],
           [[32,[0,0,1,0]],[32,[0,1,0,0]]])
        reject('dev axis reorder','actual-axis',run,increment=change(doc,('counts','actual',1,0),14))
        reject('bad coverage','top1',run,base=change(base,('all','metrics','nearest_last','top1','vehicle_days'),2))
    else:
        ok('pre-cut by legal status',z.observed_status,[[0,0,1,0],[1,0,2,0],[2,3,3,0]])
        ok('fine plus parent',[f['count.'+k+'.all'] for k in ('32-44','45-64','65+','gt31')],
           [[0,1,1,1],[1,1,0,0],[0,0,1,0],[1,2,2,1]])
        reject('child count','children',run,increment=change(doc,('counts','inside_gt31',0,1,0,1),0))
        reject('merge denominator','denominator',run,base=change(base,('all','metrics','nearest_last','missing'),1))
        reject('undefined share zero','share',run,base=change(base,('near','metrics','nearest_last','threshold_share',0),0.))
    reject('other scope','input-scope',run,source=replace(s,order='@other'))
    reject('crossed distance','definitions',run,base=change(base,('distance_definition','nearest_last'),
           'paired_centres_anchor_only' if dev else 'object_last_valid_to_fixed_origin'))
    reject('identity','columns',run,base=change(base,('all','window_id'),'toy'))
    reject('missing speed','denominator',run,base=change(base,('all','metrics','speed','missing'),0))
    reject('extra measure','columns',run,base=change(base,('all','metrics','other'),0))
    reject('pre-cut','count-definitions',run,increment=change(doc,('pool',),'truncated'))
    reject('2d grid','ge',run,base=change(base,('all','speed_x_peak_ge',0,0),1))
    reject('unproved qualification','qualification',run,status=change(z.observed_status,(0,3),1))
    ok('no order',len(run(proof=replace(proof,ordered=False)).new),0)
    ok('no anchor','near.n' in run(proof=replace(proof,anchor_source=False)).new,False)
    if not dev and model in ('AutoBot','NDPNet'):
        offers=tuple(r.Offer(s,src,p,definition,'@old',True,proof)
                     for (src,p),(key,definition,needs) in r.catalog(s).items() if src=='A32')
        v=run(offers=offers)
        ok('A32 new reuse',(len(v.new),len(v.reuse),v.complete),(120,24,True))
        ok('retain speed distribution','by_womd_count.gt31.all.metrics.speed.valid+q+speed_bins_share' in v.new,True)
        ok('suppress old count','count.gt31.all' in v.new,False)
        held=check_cell(s,replace(proof,legal_basis=False),offers=offers)
        ok('unproved menu reuse',len(held.reuse),6)
        ok('descriptors alone',len(check_cell(s,proof,offers=offers).unchecked_reuse),24)
        reject('disagree with old','conflicting-values',run,offers=offers,reused={'count.gt31.all':[1,2,2,0]})
        reject('other batch','scope',run,offers=(replace(offers[0],scope=replace(s,batch='@foreign')),))
    if not dev and model in ('MTR','DenseTNT'):
        pack=sample.w29(s,base,inc)
        raw='fields' if model=='MTR' else 'new'
        def joined(**kw):
            return run(base=None,increment=None,**kw)
        ok('29L round trip',joined(delta=wire(pack))==z,True)
        taken='count.gt31.all'
        prior=offer(s,taken)
        skip='all.metrics.brake'
        both=(prior,offer(s,skip,False))
        reduced=deepcopy(pack)
        del reduced[raw][taken],reduced[raw][skip]
        if model=='DenseTNT':
            reduced.update(reuse=[taken],pending={skip:['independent-receipt']})
        held=joined(delta=wire(reduced),offers=both)
        ok('delta held',(len(held.new),held.unchecked_reuse,held.pending,held.complete),
           (142,(taken,),((skip,('independent-receipt',)),),False))
        restored=joined(delta=wire(reduced),offers=both,reused={taken:[1,2,2,1]})
        ok('restored only counted vector',(restored.unchecked_reuse,restored.complete),((),False))
        reject('double delivery','duplicate-delta',joined,delta=wire(pack),offers=(prior,))
        reject('other group','logical-key',joined,delta=change(pack,(raw,'window'),42))
        if model=='DenseTNT':
            reject('omitted anchor','absent-speed',joined,delta=change(pack,('absent_windows','anchor_mps'),0))
            noinput=joined(delta={'state':'no-input','gaps':['full_pool']},proof=replace(proof,full_pool=False))
            ok('no input',(len(noinput.pending),len(noinput.new),noinput.complete),(144,0,False))
            b2,i2=sample.make(s,unknown=True)
            raw2=run(base=b2,increment=i2)
            obs=[[0,0,1,0],[1,0,2,0],[2,3,2,1]]
            ok('explicit unknown',(raw2.observed_status,raw2.complete),(obs,False))
            d2=sample.w29(s,b2,i2)
            d2.update(gaps=['legal_basis'],observed_status_only=obs)
            d2['absent_windows']['qualification']=1
            for k,definition,needs in r.catalog(s).values():
                if 'legal_basis' in needs:
                    d2['pending'][k]=['legal_basis']
                    del d2['new'][k]
            out=joined(delta=wire(d2))
            ok('partial witness',(out.observed_status,out.complete,'all_eligible.n' in out.new),(obs,False,False))
            reject('unknown as no','unknown',joined,delta=change(d2,('observed_status_only',2,3),0))
    ok('intact inputs',(wire(base),inc)==before,True)

ok('inventory groups',len(manifest),876)
ok('A32 candidate positions',sum(bool(v[-1]) for v in manifest),48)
with (rec/'registry_q.tsv').open('x',encoding='utf8',newline='') as f:
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow(('domain','model','logical','native','path','meaning','extra_proof','conditional_A32'))
    writer.writerows(manifest)
print('Comparison totals',ncheck,'including expected rejections',nreject)
verify_files()
print('Freeze after',sha(rec/'freeze.txt'))
print('RESULT: PASS')
