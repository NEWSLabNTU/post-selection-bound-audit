"""Synthetic-only comparison of the signed formulas, retention and failure scopes.
No network, real service, approved grant or experiment input.
"""
from pathlib import Path
import hashlib,types
base=Path(__file__).resolve().parent
prior=base/'all_pc.py'
raw=prior.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='976a50a3b27f5ae9ec72b4c3c75c6f87828dec0dfa78e9ca6a100d8aba529c83'
exec(compile(raw.split(b"cap=post.Capture")[0],str(prior),'exec'))
part=load('isolated',base/'sections.py','8285b66cfc8191fdb0687ae1b584941b5f0d7a176daac66260b11c481a355830')
joint=load('refined',base/'joint_sections.py','fdea65e024ab1483a1a8b2cd49f44511a0c9d90beb361e5c7efb436f70c2cce5')
def exercise(breaks):
    names=[]
    def fail_arm(*args):
        k=counter[0]
        counter[0]+=1
        if k==3:raise ArithmeticError('synthetic detail not to be written')
        return oldfn(*args)
    def deliver(z):
        assert not names
        names.append('commit')
        return commit(z)
    def opening(n):
        assert names and names[0]=='commit'
        names.append(n)
        if breaks and n==ret.NAMES[2]:raise OSError('synthetic private detail')
        return (Path(t)/n).open('x+b')
    counter=[0]
    cap=post.Capture(u['p7'])
    h=populate(cap)
    oldfn=part._arm
    if breaks:part._arm=fail_arm
    try:
        with tempfile.TemporaryDirectory(prefix='SYNTH_ONLY_') as t:
            original,sup=joint.run(cap,h,link=link,post=post,sections=part,six=arms,ret=ret,
                donor=donor,core=core,transfer=tr,join=join,sec=sec,scale=None,open_new=opening,
                package_sha='a'*64,primary_sha=lambda x:x,adapter=u['host'].adapter,choice=choice,
                commit=deliver,predictions=pr,after_host=after)
    finally:part._arm=oldfn
    assert names==['commit',*ret.NAMES] and not cap.metrics and not cap.rows
    assert original[0][0]=='65d3c2c3c33b81608d55bca9661000ee76d0f1fa2c132839a8b5b80ba4ec3b3b'
    assert sha(encode(original))=='55aaf345465e5fa307c9d8359b8780bcd764102776e5251f63ce1f8337d9bc6f'
    assert not sup['capture'] and 'synthetic private detail' not in str(sup) and 'synthetic detail' not in str(sup)
    assert len(sup['draws'])==1 and set(sup['draws'][0])=={'signature_sha256','index_sha256'}
    assert all(sup['donor_support'][s]['scored']==101 for s in pk)
    assert len(sup['transfer']['directions'])==6 and not sup['transfer']['missing_directions']
    assert len(sup['transfer']['self_checks'])==3 and len(sup['transfer']['T'])==3
    assert sup['transfer']['m_mm'] is None
    print('synthetic',breaks,'series',sup['secondary_terms'],sup['transfer_terms'],
          'T',[(v.get('point') is not None,v.get('day',{}).get('reasons')) for v in sup['transfer']['T'].values()])
    if not breaks:
        assert sup['secondary_terms']==52 and not sup['six']['issues']
        assert all(s['status']=='verified' for s in sup['retention'].values())
    else:
        assert counter[0]==303*6
        assert sup['retention'][ret.NAMES[2]]['stage']=='open'
        assert sup['retention'][ret.NAMES[3]]['unavailable_cells']==4
        assert sup['six']['issues']==[dict(stage='S',reason='ArithmeticError',count=1)]
        assert sup['secondary_terms']==46
    return sup
if __name__=='__main__':
    normal=exercise(False)
    failure=exercise(True)
    for k in ('draws','donor_support','transfer'):
        assert normal[k]==failure[k],k
    assert normal['secondary']['a']==failure['secondary']['a']
    for m in ('pw','min6','fde'):
        for k in ('H','N6-C-med'):
            assert normal['secondary']['b'][m][k]==failure['secondary']['b'][m][k]
        c=failure['secondary']['b'][m]['S-N6']
        assert c['20261006']['point'] is None and c['daily_mean']['point'] is None
        assert all(c[str(i)]['point'] is not None for i in [20261007,20261008])
    for n in ret.NAMES[:2]:assert normal['retention'][n]==failure['retention'][n]
    print('PASS same primary + choices and 4 sections. Simultaneous SSE file and one S arm errors isolated.')
