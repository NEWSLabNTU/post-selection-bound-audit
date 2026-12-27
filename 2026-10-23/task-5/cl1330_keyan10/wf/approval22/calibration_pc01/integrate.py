"""Only the pinned in-memory fixture. All scalar files are temporary synthetic data."""
from pathlib import Path
import hashlib, tempfile
D=Path(__file__).resolve().parent
ref=D.parent/'supplement_pc01'/'joint_check.py'
source=ref.read_bytes()
assert hashlib.sha256(source).hexdigest()=='42f416c74201b210e7100ad9505e0c7a04f4c452aa70c6bf8815f3a3b93ac608'
d={'__file__':str(ref),'__name__':'synthetic_fixture'}
exec(compile(source,str(ref),'exec'),d)
from wf_k31_day_mt.cosine22 import bands
load=d['load']
assert d['sha'](Path(bands.__file__).read_bytes())=='8c87627fe90f8eea1f263895095d5db071ededd6f4b44f603e64840f280a086b'
v3=d['ROOT']/'cl1328_wf_origin/nuplan_donor_pc22/calibration_v1'
v4=d['transfer'].parent/'cosine7b_pc'
cal2=load('cal2_pc',d['ROOT']/'cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/cal2_pc/cal2.py','12ff8a410d21ca13cd4a7df6aeee421044c397a6deb5a1020a17aa3b2ec99dfa')
three=load('same20',v3/'three.py','5ad9d9af9ff384f097a257e21afab06aa9a6d317e5a19a1aef0fa5d749316dc2')
daily3=load('daily3_pc',v3/'daily3.py','7d8e77e328fbe96e3f22b2dbaae98fb98b2e684c561b70132750e2e1c7330502')
tap=load('tap_pc',v4/'transfer_tap.py','dd7a59ce76cdf00ce89b42a033f90cdddd02808be5125a2cca496ec8bbd2cd33')
cosine=load('cosine_pc',v4/'cosine4.py','03ba72da94a8545517539392f3db5b4988be54769abcca4d0b844ecaafaf1a19')
means=load('private_means',D/'means.py','03a66fadbb18ebf9e183220c25fce364f57d0b51f786395308fe2aa58953d307')
flow=load('calflow',D/'flow.py','d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee')
post,u,pk=d['post'],d['u'],d['pk']
def check(refsup,fault):
    names=[]
    def deliver(z):
        assert not names
        names.append('commit')
        return d['commit'](z)
    def opening(n):
        assert names[0]=='commit'
        names.append(n)
        return (Path(t)/n).open('x+b')
    def destination(s,m):
        assert names[:5]==['commit',*d['ret'].NAMES]
        names.append((s,m))
        if fault and (s,m)==(20261007,'swap'):raise OSError('private injected file detail')
        return (Path(t)/f'{s}_{m}').open('x+b')
    cap=post.Capture(u['p7'])
    h=d['populate'](cap)
    old=three._calibrated
    calls=[0]
    def injected(*args):
        calls[0]+=1
        if calls[0]==1:raise ArithmeticError('injected arithmetic detail')
        return old(*args)
    if fault:three._calibrated=injected
    try:
        with tempfile.TemporaryDirectory(dir=D,prefix='PC_SYNTH_ONLY_') as t:
            original,sup=flow.complete(cap,h,prior=d['joint'],post=post,cal2=cal2,three=three,daily3=daily3,
                cosine=cosine,bands=bands,means=means,day_bytes=u['seal']['blob'],day_sha=u['seal']['pin'],
                key_sha=flow.keys(pk),open_means=destination,link=d['link'],sections=d['part'],six=d['arms'],
                ret=d['ret'],core=d['core'],transfer=tap,join=d['join'],sec=d['sec'],scale=None,open_new=opening,
                package_sha='a'*64,primary_sha=lambda x:x,adapter=u['host'].adapter,choice=d['choice'],
                commit=deliver,predictions=d['pr'],after_host=d['after'])
    finally:three._calibrated=old
    assert not cap.metrics and not cap.rows
    assert original[0][0]=='65d3c2c3c33b81608d55bca9661000ee76d0f1fa2c132839a8b5b80ba4ec3b3b'
    assert d['sha'](d['encode'](original))=='55aaf345465e5fa307c9d8359b8780bcd764102776e5251f63ce1f8337d9bc6f'
    print('legacy changes',[k for k in refsup if refsup[k]!=sup[k]])
    for k in ('cal2_terms','cal3_terms','cal4_terms','cal_draws'):
        print(k,sup[k])
    for k in ('means','cal2','cal3','cal4'):
        print(k,tuple(sup[k]),sup[k].get('reason'))
    assert all(refsup[k]==sup[k] for k in refsup)
    assert len(names)==14
    assert 'injected' not in str(sup)
    assert sup['cal_draws']['old']==len(refsup['draws'])
    assert all(v.get('restored') for a in sup['cal4']['methods'].values() for v in a['T'].values())
    assert len(sup['cal4']['methods'])==2
    assert all(len(a['T'])==3 for a in sup['cal4']['methods'].values())
    assert all(sup['cal2']['points'][s]['AM'] is not None for s in (*flow.SEEDS,'average'))
    for s in flow.SEEDS:
        assert bool(sup['cal3']['counts'][s]['fault'])==(fault and s==20261006)
        for m in means.MENUS:
            receipt=sup['means'][str(s)][m]
            if fault and (s,m)==(20261007,'swap'):
                assert receipt==dict(status='unavailable',phase='open',reason='OSError')
            else:
                assert receipt['status']=='readback' and receipt['rows']==101
    return sup
expected=d['exercise'](False)
good=check(expected,False)
bad=check(expected,True)
for k in ('cal2','cal4'):assert good[k]==bad[k]
print('PASS 3x101 synthetic, exact main/choice/legacy, 9 means, six restored T, isolating arithmetic and open failures')
