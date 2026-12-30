"""Single 29L composite check. Run only against a committed plan and fresh output."""
from dataclasses import replace
from pathlib import Path
from datetime import datetime
from hashlib import sha256
import json
import sys
from intake_l import here, root, checked, receipt

PINS = {
15: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\intake_l.py","19077edda0142d1c55029e33b6582c867e55732dd49fd275de4fce81ff2f135e"],
16: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28d\\HANDOFF_MTR_WOMD_A04_28D.md","de771827df93a931aa488b3df32207243ab3fb3077e65d0643cec0eb402221d9"],
17: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\mtr_projection_h.py","8d1113f0663d6bc5777d701fcc2b4ec96155c4742012dfbfc77f26204f5417b8"],
18: ["cl1329_keyan11\\range_a04_28d_distance\\history_d1.py","7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"],
19: ["cl1329_keyan11\\range_a04_28d_distance\\summary_d1.py","98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"],
20: ["cl1329_keyan11\\range_a04_28e\\counts_e.py","b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"],
21: ["cl1329_keyan11\\range_a04_28h\\route_h.py","88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"],
23: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\connect_l.py","314e50834aacff8767ba41727ed45f06446906271e0d9f9eaf3397b0e0a927ab"],
24: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\example_l.py","97d18c0930ff1a6ed109bddcc4777f2ff2c58bf067d53c9c86a9ee6b9fd35f9d"],
25: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\manual_l.py","09d3284c48177f1b2370b6a4913c6063984d8be4b53dc06db0f4b24719168127"],
27: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\wiring_l.py","f58f6c80f0af0a12a694f2ef598359c4f317c833d9294e680ce391d305755527"],
}
count = 0


def compare(label, got, want):
    global count
    count += 1
    print(count, label, 'observed=',got, 'expected=',want, flush=True)
    if got != want:
        raise SystemExit(1)


def bound(me, plan, proof):
    checked(Path(__file__), me)
    for name, digest in PINS.values():
        checked(root/name, digest)
    raw = checked(here/'PLAN_MT_29L.md',plan)
    receipt(checked(here/'CLAIMS_PLAN_MT_29L.txt',proof),plan)
    compare('plan bound to checker', me.encode('ascii') in raw, True)


def expect_rejection(label, code, invoke):
    try:
        invoke()
    except ValueError as ex:
        actual = str(ex)
    else:
        actual = 'accepted'
    compare(label, actual, code)


def run():
    from wiring_l import link
    api = link()
    import example_l as ex
    import manual_l as hand
    import route_h as routes
    for i in (17,18,19,20,21,23,24,25,27):
        p = root/PINS[i][0]
        compare('import '+p.name, Path(sys.modules[p.stem].__file__).resolve()==p.resolve(),True)

    s, p, offers = ex.TARGET, ex.PROOF, ex.OFFERS
    batch = ex.fixture()
    def submit(data=batch, evidence=offers):
        return api.connect(s, p, evidence, data)

    # Exactly one new reduction. The remaining trials compare the saved object
    # or terminate at the input or descriptor boundary, before any arithmetic.
    calls = dict(adapt=0,report=0,increment=0)
    def trace(frame, event, arg):
        if event == 'call' and frame.f_code in targets:
            calls[targets[frame.f_code]] += 1
    targets = {f.__code__:f.__name__ for f in (api.mt.adapt,api.d.report,api.e.increment)}
    prior = sys.getprofile()
    sys.setprofile(trace)
    try:
        result = submit()
        compare('normal chain', calls.copy(), dict(adapt=1,report=1,increment=1))
        compare('signed once', result.reused, hand.OLD)
        compare('awaiting receipt', result.pending, hand.PENDING)
        compare('per-measure gaps', result.gaps, hand.GAPS)
        compare('payload present', type(result.delta) is bytes, True)
        body = json.loads(result.delta)
        compare('boundary', sorted(body), ['definitions','fields'])
        meta = body['definitions']
        compare('definitions',meta,dict(
            domain='WOMD',model='MTR',quantile_percent=[0,1,5,25,50,75,95,99,100],
            acc_ge=[1,2,3,4],dist_le=[2,5,10,20],speed_edges=[0.5,5.0],near_lt=.05,
            status_order=['yes','no','unknown'],count_axis='le14_15to31_gt31',
            count_unit='windows',pool='pre_truncation_non_ego',
            count_columns=['[0,0.5)','[0.5,5)','[5,inf)','missing'],
            distance_definition=dict(unit='m',cross_dataset_comparable=False,
                nearest_last='paired_centres_anchor_only',
                nearest_min='paired_centres_history_including_anchor')))
        fields = body['fields']
        all_names = hand.names()
        expected = all_names-set(hand.OLD)-{hand.PENDING[0][0]}
        compare('universe/fresh', (len(all_names),len(fields)), (144,141))
        compare('missing or extra logical units', sorted(set(fields)^expected), [])
        def aggregate_shape(v):
            if type(v) is dict:
                allowed = {'q','valid','missing','speed_bins_n','speed_bins_share',
                           'threshold_n','threshold_share'}
                return set(v)<=allowed and all(map(aggregate_shape, v.values()))
            if type(v) is list:
                return all(map(aggregate_shape,v))
            return v is None or type(v) in (int,float)
        compare('numeric cells only', aggregate_shape({'q':list(fields.values())}), True)
        compare('split speed keeps independent fields',
                fields['by_womd_count.15-31.all.metrics.speed.valid+q+speed_bins_share'],hand.SPLIT)
        compare('eligible empty remains undefined',
                fields['by_womd_count.15-31.eligible.metrics.speed.valid+q+speed_bins_share'],
                dict(valid=0,q=[None]*9,speed_bins_share=[None]*3))
        compare('pool cross',fields['all.pool_x_status'],hand.CROSS)
        compare('pool min/median/max', fields['all.metrics.pool_count']['q'][::4], [0,32,65])
        compare('speed by peak',fields['all.speed_x_peak'],hand.HEAT)
        compare('speed by peak cumulative',fields['all.speed_x_peak_ge'],hand.GE)
        for name in ('long_peak','brake','yaw_abs','lateral_peak'):
            m = fields['all.metrics.'+name]
            compare(name+' separate denominators',(m['valid'],m['missing']),(9,1))
            if name!='yaw_abs':
                compare(name+' cutoffs',m['threshold_n'],[0 if name=='lateral_peak' else 1]*4)
        for g,(n,sp,last,closest) in hand.COVER.items():
            compare(g+' size',fields[g+'.n'],n)
            speed = fields[g+'.metrics.speed']
            compare(g+' speed',speed['speed_bins_n']+[speed['missing']],sp)
            compare(g+' speed share',speed['speed_bins_share'],[k/sum(sp[:3]) for k in sp[:3]])
            for name,values in (('nearest_last',last),('nearest_min',closest)):
                m = fields[g+'.metrics.'+name]
                compare(g+' '+name,(m['valid'],m['missing'],m['q'][4],m['threshold_n']),values)
                compare(g+' '+name+' denominator',m['threshold_share'],
                        [x/values[0] for x in values[3]])
        for name, q in hand.DIST_Q.items():
            compare('all '+name+' quantiles',fields['all.metrics.'+name]['q'],q)
        compare('no simultaneous pair in eligible low pool',
                fields['by_womd_count.le14.eligible.metrics.nearest_min']['threshold_share'],[None]*4)

        cells = {}
        for axis, lines in hand.VECTORS.items():
            for state, vector in zip(('all','eligible','no','unknown'),lines):
                key = 'count.'+axis+'.'+state
                if key in hand.OLD:
                    compare(key+' not reissued',key in fields,False)
                    continue
                compare(key,fields[key],vector)
                cells[axis,state] = fields[key]
        # In the check only, close margins with the two separately stipulated toy
        # vectors. No value is supplied through an Offer or added to the delta.
        cells['15-31','all'] = [0,1,0,1]
        cells['65+','eligible'] = [0,0,0,1]
        def total(axes,state):
            return list(map(sum,zip(*(cells[axis,state] for axis in axes))))
        for st,v in zip(('all','eligible','no','unknown'),
                        ([4,2,2,2],[2,0,1,1],[2,1,0,1],[0,1,1,0])):
            compare('children '+st,total(('32-44','45-64','65+'),st),cells['gt31',st])
            compare('coarse '+st,total(('le14','15-31','gt31'),st),v)
        compare('confirmed bytes',api.confirm(result,result.delta),True)

        def bad_cell(label, key, value):
            changed = {**body, 'fields':{**fields,key:value}}
            proposal = json.dumps(changed,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
            expect_rejection(label,'aggregate-only',lambda:api.confirm(result,proposal))
        bad_cell('alter eligible', 'all_eligible.n', 6)
        bad_cell('include boundary in near', 'near.n', 4)
        bad_cell('fill speed', 'count.15-31.no', [1,1,0,0])
        bad_cell('double count parent','count.gt31.all',[4,2,4,2])
        bad_cell('fill distance', 'all.metrics.nearest_last',
                 {**fields['all.metrics.nearest_last'],'missing':0})
        bad_cell('echo accepted','count.15-31.all',[0,1,0,1])
        bad_cell('extra row column','row',[])
        expect_rejection('conflicting binding','conflicting-fields',lambda:submit(
            evidence=(offers[0],replace(offers[1],binding='@other'),*offers[2:])))
        expect_rejection('wrong definition','definition',lambda:submit(
            evidence=(replace(offers[0],definition='count-only'),*offers[1:])))
        expect_rejection('other pool','input-scope',
                         lambda:submit(replace(batch,scope=replace(s,pool='@other'))))
        expect_rejection('other issuer batch','original-batch',
                         lambda:submit(replace(batch,original=replace(batch.original,batch='@other'))))
        def one(i,**edit):
            f = list(batch.fields)
            f[i] = replace(f[i], **edit)
            return replace(batch,fields=tuple(f))
        expect_rejection('key not original','order',lambda:submit(one(0,key=batch.fields[1].key)))
        refs = batch.original.ordered
        bad = replace(refs[4],roster=refs[4].roster[:-1])
        expect_rejection('drop outside before count','full-pool',lambda:submit(
            replace(batch, original=replace(batch.original,ordered=refs[:4]+(bad,)+refs[5:]))))
        expect_rejection('drop replacement','action-cover',
                         lambda:submit(one(4,actions=batch.fields[4].actions[:-1])))
        def held(label, r, reason, n):
            compare(label,(r.delta is None,len(r.pending),r.gaps),(True,n,(reason,)))
            compare(label+' held causes',sum(why==(reason,) for k,why in r.pending),
                    n-(1 if 'near_eligible.metrics.brake' in dict(r.pending) else 0))
        held('shortened',submit(replace(batch,fields=batch.fields[:-1])),'all-windows',142)
        held('no outside',submit(one(4,outside=None)),'outside-history',142)
        held('no history authority',submit(replace(batch,original=replace(batch.original,
             history_only=False))),'isolated-history',142)
        held('no input',submit(None),'history-batch',142)
        # Descriptors alone exercise the no-work paths without any reduction.
        catalog = routes.catalog(s)
        provided = tuple(routes.Offer(s,src,path,meaning,'@issued'+str(i),True,p)
                         for i,((src,path),(k,meaning,req)) in enumerate(catalog.items()))
        ready = api.connect(s,p,provided)
        compare('complete receipt skips input',(set(ready.reused)==all_names,ready.pending,
                                               ready.gaps,ready.delta),(True,(),(),None))
        no_base = submit(evidence=tuple(o for o in provided if o.source=='28D01'))
        held('descriptor cannot supply base',no_base,'intact-base',18)
        for flag,name,n in (('ordered','all.n',0),('legal_basis','all_eligible.n',1),
                            ('anchor_source','near.n',1)):
            hold = api.connect(s,replace(p,**{flag:False}),provided)
            compare('missing '+flag,(dict(hold.pending)[name],int('all.n' in hold.reused),
                                      hold.delta),((flag,),n,None))
    finally:
        sys.setprofile(prior)
    compare('actual reductions total',(calls['report'],calls['increment']),(1,1))


if __name__=='__main__':
    print('29L local artificial only', datetime.now().astimezone().isoformat(),sys.version)
    bound(*sys.argv[1:])
    run()
    bound(*sys.argv[1:])
    print('PASS 29L comparisons excluding file/receipt checks',count,flush=True)
