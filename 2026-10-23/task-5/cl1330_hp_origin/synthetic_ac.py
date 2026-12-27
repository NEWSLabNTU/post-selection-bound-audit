import sys,types,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
mod=sys.modules['test30']=types.ModuleType('test30')
mod.__file__=str(D/'test30.py')
exec((D/'test30.py').read_text('utf8').replace("str(D/'q6')","str(D/'ac')"),vars(mod))
import supply,site_bootstrap as P
assert Path(P.__file__).parent==D/'ac'
src=(D/'stages30.py').read_text('utf8').split("for branch in ('q6','q6_off'):")[0]
exec(src.replace("ns={**","ns={'supply':supply,**").replace("('A','C','OFF')","('A','C')").replace("OFF absent","AC only"))
raw=(D/'ac.tsv').read_bytes()
pins=P.manifest(raw,h(raw))
assert set(E.U.LABEL_FILES)<=set(pins) and P.ORDER==supply.ORDER
def deny(fn,*a):
 try:fn(*a)
 except (RuntimeError,ValueError):return
 raise AssertionError('unexpected acceptance')
deny(P.manifest,raw,h(b'wrong'))
L=R.AccessLog
tm='2026-12-20 00:00:00 +0800'
def first(i,purpose):
 return f'- 第 {i} 条前半 | PC 时刻 {tm} | 241 时刻 {tm} | 放行单 {h(b"toy")} | 读取器 {pins["ho_reader.py"]} | 封存清单 {config30.PRE} | 目的 {purpose}'
before=(L.HEAD+'\n'+first(1,R.PURPOSE_FIRST)+'\n- 第 1 条后半 | 读取窗数 4817 | 退出码 0 | 241 时刻 '+tm+'\n').encode()
start=first(2,R.PURPOSE_HELDOUT)
after=before+start.encode()+b'\n'
r=dict(release_sha256=h(b'toy'),shared_log_start_line_sha256=h(start.encode()))
P.desktop(before,after,start,r,pins)
deny(P.desktop,after,after,start,r,pins)
deny(P.desktop,before,after,start,dict(r,release_sha256=h(b'another')),pins)
r.update(run_dir=P.RUN,run_root=P.RUN+'/root',mode='real',parent_sha256=pins['ho_label.py'],config_sha256=h(b'cfg'),evidence_program_sha256=pins['ho_evidence.py'])
plan=Q.Plan(h(b'run'),r['release_sha256'],P.ORDER,'/invented/retained',r['run_root']+'/WRITE_RECEIPT.json',(r['run_root'],),S.EXTENDED)
t=NS(identity=h(b'id'),plan=plan,independent_run=plan.run,ev=P.RUN+'_launch/20261220T000000',bundle=h(raw),run_fields=r)
for t.branch in ('A','C'):
 assert P.binding(t,1,'toy').fingerprint()!=P.binding(t,2,'toy').fingerprint()
t.branch='OFF'
deny(P.binding,t,1,'toy')
print('PASS AC manifest, original entry transition, wrong release, duplicate, PID binding and OFF refusal')
q=supply
reject=deny
exec("keys=['invented-"+(H/'cl1330_q6/check.py').read_text('utf8').split("keys=['invented-")[1])
