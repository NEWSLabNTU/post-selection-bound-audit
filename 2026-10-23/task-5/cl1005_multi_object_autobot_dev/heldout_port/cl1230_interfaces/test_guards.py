"""Exercise only selected pure functions and guarded rejection before traversal."""
import ast,io,os,re,json,zipfile
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import numpy as np
from test_q6 import Mock,plan,reject
from isolation import Ordinary,guard
from history import ordered_cache
import scene
ns=Ordinary(plan,Mock())
guard(ns,'/run/fake/root','/collector')
for v in ('/sealed/fake','/sealed','/sealed/fake/WINDOW_ERRORS_MAIN.npz','/run/fake/../sealed'):
    reject(lambda:guard(ns,v))
def extract(name,functions):
    tree=ast.parse(Path(name).read_text(encoding='utf8'))
    tree.body=[a for a in tree.body if isinstance(a,ast.FunctionDef) and a.name in functions]
    assert len(tree.body)==len(functions)
    out=dict(guard=guard,namespace=ns,os=os,re=re)
    exec(compile(tree,name,'exec'),out)
    return out
tokens={'date':[b'1988-01-01']}
for name in ['check_run.py','check_run_2.py']:
    x=extract(name,['walk','count']+(['found'] if '2' in name else []))
    with patch('os.walk',side_effect=AssertionError),patch('os.path.isfile',side_effect=AssertionError):
        reject(lambda:list(x['walk'](['/sealed/fake'])))
    with patch.dict(x,walk=lambda _:['fake'],open=lambda *args:io.BytesIO(b'1198801012')),patch('zipfile.is_zipfile',return_value=False):
        assert x['count']([],tokens)['date']==int('2' not in name)
    print('PASS',name,'refuses sealed path before IO, original date rule retained')
ev=extract('ho_evidence.py',['files','post','again','check','notstarted'])
with patch('os.walk',side_effect=AssertionError),patch('builtins.open',side_effect=AssertionError):
    for f,args in [('files',('/sealed/fake',)),('post',('/collector','/sealed/fake',0)),
                   ('again',('/collector','/sealed/fake')),('check',('/sealed/fake',)),
                   ('notstarted',('/sealed/fake','standin','a'*64,'/collector/file'))]:
        reject(lambda:ev[f](*args))
print('PASS evidence and scan roots rejected before traversal')
rows=[dict(window_id=k,meta_file='w/'+k,npz_file='w/'+k+'.npz') for k in ('b','a')]
pop=NS(keys=['a','b'])
cache=NS(load_window=lambda root,row:(row,{}))
assert [r['window_id'] for r,a in ordered_cache(pop,cache,'/invented',rows)]==pop.keys
reject(lambda:list(ordered_cache(pop,cache,'/invented',rows[:1])))
reject(lambda:list(ordered_cache(pop,cache,'/invented',[rows[0],dict(rows[1],meta_file='../bad')])))
print('PASS exact UTF-8 population join, missing and escaping index refused')
src=Path('ho_label.py').read_text(encoding='utf8')
compile(src,'ho_label.py','exec')
order=['provider.prepare','reader.read(pop.keys)',"R.at('check_registered')",'if bad or', "R.at('main_scores')","'RESULTS_MAIN.json'",'provider.retain','R.main_sealed = True',"R.at('descriptive_forwards')",'extension.summarize']
idx=[src.index(k) for k in order]
assert idx==sorted(idx) and src.count('reader.read(pop.keys)')==1
assert 'ALL_ACTION_ERRORS.npz' not in src and 'WINDOW_ERRORS_MAIN.npz' not in src
assert '!= 24' in src and '看过 WOMD 与留出单对象结果后提出' in src
assert all(scene.PURPOSE in Path('../cl1220_offline',p).read_text(encoding='utf8') for p in ('v2/ho_reader.py','launch/make_release.py','launch/ho_access_log.py'))
print('PASS static ordering, Q5 pre-main refusal, no retained path in reader, purpose and auxiliary note')
