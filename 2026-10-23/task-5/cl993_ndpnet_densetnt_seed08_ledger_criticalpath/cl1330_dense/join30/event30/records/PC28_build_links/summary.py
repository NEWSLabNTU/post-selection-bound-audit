from pathlib import Path
import hashlib,sys
t=Path("cl_mainline_coord_resume_20261226/takeover")
d=Path(__file__).resolve().parent
base=Path(__file__).stem
o=(d/'records'/(base+'.txt')).open('x',encoding='utf8')
def ck(k,a,b):
    print(k,'observed=',a,'expected=',b,file=o,flush=True)
    if a!=b: raise SystemExit(2)
def src(path,h):
    data=path.read_bytes()
    ck(path.name,hashlib.sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig')
import json
work=Path('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/evidence_link_pc_1228')
def only(name):return (d/'records'/name).read_text('utf8').splitlines()
for k in ['step0','scope','shape','grammar','types','join','staticmap']:
    actual=[hashlib.sha256((d/(k+'.'+s)).read_bytes()).hexdigest() for s in ['py','plan']]
    ck(k+' pinned',actual==only(k+'.pre'),True)
    ck(k+' return',only(k+'.post')[0],'script_plan_same=True rc=0')
a=only('join.txt')
b=only('staticmap.txt')
ck('admin count',len(a),103)
ck('writer count',len(b),64)
def literal(seq,n,k,v='True'):
    ck('line '+str(n),seq[n-1]==k+' observed= '+v+' expected= '+v,True)
for n,k in [(25,'PC release constants'),(42,'activation log'),(45,'worker activation'),(85,'reader prebound'),(89,'detach to genuine exit'),(99,'terminal set')]:literal(a,n,k)
rows=['ORIGINAL DESK. Status projection of comparisons, no authority, payload, private paths or reference digests.',
      'Scope: section 2; PC only. Seven local recorded steps pinned before use and unchanged after exit 0.',
      'The matched 8 historical administrative messages use prior independent custody references.',
      'The expected 241 manifest is rebuilt from the signed-out PC version. Matching the historical station image directly still needs the named PC packet.',
      'The two historic administrative returns are status only. The original receiving routes were not called.',
      'seed | original_ACK_and_activation | T1_close_identity | expected_writer_view | stream_SHA | image_raw | archived_member_map | actual_window_gates']
for i,k in enumerate(('20261006','20261007','20261008')):
    literal(a,62+4*i,k+' signed ACK link')
    literal(a,100+i,k+' complete')
    literal(b,40+8*i,k+' S','WRITER_PAIR_ONLY')
    for pos,name in enumerate(('N6','S_donor','CG')):literal(b,41+8*i+pos,k+' '+name,'NO_DIRECT_GATE_IN_VIEW')
    for pos,name in enumerate(('member','actual_gates','image','ledger')):literal(b,44+8*i+pos,k+' '+name,'UNVERIFIED')
    rows.append(k+' | MATCH | MATCH | S_PAIR_ONLY | UNVERIFIED | UNVERIFIED | UNVERIFIED | UNVERIFIED')
literal(b,64,'wrong version first','HOLD')
rows.append('Source locators retained by original custodian: administrative linkage checks 25-45, 62-70, 85-103; writer checks 8-29, 40-64.')
rows.append('Missing proof does not imply a missing or altered file. No actual gate or public release inferred.')
with (work/'records'/'CUSTODY_STATUS.txt').open('x',encoding='utf8',newline='\n') as report:
    report.write('\n'.join(rows)+'\n')
print('redacted administrative status only')
