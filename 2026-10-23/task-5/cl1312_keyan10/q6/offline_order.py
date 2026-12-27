"""PC only: existing CL1252 invented identities/SQLite service, CL1311 link, real reader constructor, synthetic bytes."""
import sys,os,json,hashlib,ast,tempfile
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
here=Path(__file__).resolve().parent
T=here.parents[1]
base=T/'cl1005_multi_object_autobot_dev/heldout_port'
sys.path[:0]=list(map(str,[here,base/'cl1252_q6_offline',base/'code/v2',T/'cl1311_hp_origin']))
if os.name=='nt':sys.modules['resource']=NS() # no resource limit operation on PC
import ho_label as entry,ho_reader as r,fixture as fx,counter,q6_link as link
from q6 import digest,Stop
assert Path(entry.__file__).parent==here
assert digest(Path(r.__file__).read_bytes())=='1c86cd8ef89e1339a6270cdb56910468db3ab55a8bf2268c280e699bb912d85f'
assert digest(Path(fx.q.__file__).read_bytes())=='c69e75623cf80f07a51e1acd3ce1264765e597d8b9924df75fa2db80b083c3a9'
tree=ast.parse(Path(entry.__file__).read_text('utf8'))
starts=[i for i in ast.walk(tree) if isinstance(i,ast.Call) and ast.unparse(i.func)=='R.accounting.start']
assert len(starts)==1 and starts[0] in list(ast.walk(next(f for f in ast.walk(tree) if isinstance(f,ast.FunctionDef) and f.name=='begin')))
def one(case,root):
    counter.DB=root/'invented.sqlite'
    c=fx.Service(fx.owner,fx.issuer.sign,create=True);c.case=case
    ident,s,provider=fx.candidate(c,case)
    events=[]
    start=c.start
    def desktop_start(*args):
        events.append('start')
        if case=='refuse':raise Stop('refused')
        start(*args)
        events.append('commit')
        if case=='lost':raise TimeoutError()
        if case=='uncertain':return False
    c.start=desktop_start
    accounting=link.Accounting(fx.q,ident,s.plan,c,fx.issuer)
    s.auth._accounting=accounting
    root=root.resolve()
    def put(n,data):
        f=root/n;f.write_bytes(data);return str(f)
    fake=b'invented bytes, no labels'
    h5=put('toy.bin',fake)
    ok=put('approval',b'toy')
    windows=put('WINDOWS.jsonl',b'toy')
    manifest=digest(b'invented')
    raw=('seal_manifest_sha256: '+manifest+'\nheldout_h5_sha256: '+digest(fake)+'\n').encode()
    rel=put('release',raw)
    tm='2026-12-16 00:00:00 +0800'
    line='- 第 2 条前半 | PC 时刻 %s | 241 时刻 %s | 放行单 %s | 读取器 %s | 封存清单 %s | 目的 %s'%(tm,tm,digest(raw),r.own_sha256(),manifest,r.PURPOSE_HELDOUT)
    put('release.start_line',line.encode())
    out=root/'ordinary';(out/'run').mkdir(parents=True)
    par=entry.Run(NS(root=str(out),mode='standin',release=rel,config_sha=digest(b'cfg'),shared_line=digest(line.encode())),{})
    par.session,par.site,par.accounting=s,NS(identity=ident),accounting
    par.event=lambda *a,**k:events.append(par.stage)
    binding=r.Binding(digest(b'toy'),manifest,digest(fake),h5,digest(fake),digest(b'toy'),root)
    cache=NS(cache_index=lambda _: (None,{'toy':{}}),load_window=lambda *a:({'window_id':'toy','h5_group':'invented'},{}))
    read=r.sha_file
    def traced(path,*args):
        if str(path)==h5:events.append('content')
        return read(path,*args)
    def construct():
        return r.LabelReader.heldout(h5,str(root),digest(b'toy'),['toy'],ok,digest(b'toy'),rel,digest(raw),entry.prepared_log(par,r),tm,binding)
    with patch.object(r,'_bound_modules',lambda:(None,cache)),patch.object(r,'sha_file',traced):
        try:construct()
        except (Stop,ValueError,TimeoutError):
            assert case!='success' and accounting.phase=='locked'
        else:
            assert case=='success' and par.opened
        try:construct()
        except entry.U.Refused:pass
        else:raise AssertionError('repeated registration')
    count=c.db.execute('select count(*) from evaluation').fetchone()[0]
    assert count==int(case!='refuse') and events.count('start')==1 and par.registration_attempted
    assert events.count('content')==int(case=='success')
    if case=='success':
        assert events==['start','commit','start_line_written','labels_opening','content']
        loss={system:{arm:fx.np.array([1.25]) for arm in fx.scene.ARMS} for system in fx.scene.SYSTEMS}
        result=provider.retain(loss,1,lambda e:None)
        assert not result['readback'] and s.phase=='done' and accounting.phase=='closed'
    else:assert not par.opened and not par.reserved
    ops=c.db.execute('select op from issued order by seq').fetchall()
    assert ops==([('mkdir',),('exclusive',)] if case=='success' else [])
    print(case,events,'durable starts',count,'operations',ops,'second begin blocked')
    c.db.close()
if __name__=='__main__':
    for case in ('refuse','lost','uncertain','success'):
        with tempfile.TemporaryDirectory(dir=here) as tmp:one(case,Path(tmp))
    print('PASS ordering only. Invented stand-in, mock output syscalls, toy cache. No real H5, desktop, deployment or evaluation.')
