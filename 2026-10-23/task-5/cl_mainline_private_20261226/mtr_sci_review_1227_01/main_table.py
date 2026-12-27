"""Only the internal 4-row report and two-row withholding list. No experiment code execution."""
import csv,json,io,sys,hashlib
from pathlib import Path
from decimal import Decimal as D,ROUND_FLOOR,ROUND_CEILING,ROUND_HALF_UP,getcontext
getcontext().prec=42
files=json.loads(r'''[["cl_mainline_threeway_20261226/NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227.md","1fc648936793075863d942373b8b787b73132c29adf77d195dac03417ec750a6"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r6_MERGED_FINAL.md","7f35a79d8884a232ca1487323528b6bec21e67bab3f2084e5cdc51f3de1664a3"],["cl_mainline_private_20261226/cl_mtr_womd_1227/READING_MTR_WOMD_MAIN_AND_CODEX_REVIEW_20261227.md","7e5b2799d9b439439a65051784fecbbb15d2ca70be4f047c31d8e2f2cffb0bf1"],["cl_mainline_private_20261226/mtr_womd_main_held_1227/handoff02/MTR_F_MAIN_PRIVATE.tsv","c40f857ffad0db9efbd6a69c892c5db57cca52cb8bf70e8156d227a3d713573b"],["cl_mainline_private_20261226/mtr_womd_main_held_1227/handoff02/HELD.tsv","3f4ae5e817c2dfd6dce35459b530479a037af5843ca507335256ab65aa657aeb"],["cl_mainline_private_20261226/mtr_womd_main_held_1227/handoff02/proof.json","f60f115cb83bd4f6c0374fe104759a3d288b03ff2ddc6f61de1908e8dac06c2f"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/main_held_pc_1227/records/receipt_restore241.txt","0940bfa6c43a00576d6f33de71f32591e3a603ecc77ad0b141a8812ed8c9b3fe"],["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["cl_mainline_private_20261226/speed_response_20261227/SPEED_POLICY_REVIEW_20261227.md","250d582a9e43a3b77b90b86ace4cd1caced4107562e1b504e005982e8f01b293"],["cl_mainline_mtr_sign_20261226/SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.md","ae781e4ff3cb3ff966dcbb47d651f50db5c6be8050880b649727e60eb73f8ffd"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_owner_20261226/OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt","c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc"],["cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md",null],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/fit29/joint.py","88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/staged_r11.py","8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/kept43.py",null],["cl829_mtr_formal_training_entry/exec/cl1330_mt/postjoint_pc_1227/post27.py",null],["cl1329_keyan11/b2_1226/b2_item4_03.py","890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"],["cl1329_keyan11/da29/r2/collect_01/fit29/cl298_core.py",null],["cl_mainline_private_20261226/mtr_womd_board_1227/MTR_WOMD_MAIN_AND_HELD_20261227.md",null],["cl_mainline_private_20261226/mtr_womd_board_1227/REVIEW_BASE_S_20261227.md","ae4b125f489530de041905503e0e90ade23b84ead3719cb66eb9e37c3f2471c9"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/mtr_parent29.py",null],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/paper29.py",null],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/fields31.py",null],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/check_records42.py",null],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/fit29/main.py",null],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/fit29/dual.py","0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/fit29/cl298_core.py",null],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/fit29/native.py",null],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/fit29/fitted24.py",null],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/fit29/three_r3.py","2c4fe68a642d48f90eb33d36923db20a8570bb67cb66a217a8c5d50102da8d38"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/fit29/cl259_core.py",null],["cl1329_keyan11/b2_1226/deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md","c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/paper24.py",null],["cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/paper23.py",null],["cl_mainline_private_20261226/speed_response_20261227/records/comparisons.txt","79050170da5c0c38aba9f382f6d4275bbaab337ed17dcf3ad407a77d53d432cb"],["cl_mainline_consult_deepen_20261225/LEDGER_SNAPSHOT_20261225.txt",null],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md","e90bf999a9de1a74882c9bdebe1b6aa0ebb699685c1b512a9101d991a729089e"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md","338591f39bff233c72062533f2ab0645792b55e96cd248b08572e98e1c0784ce"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX02_BASE_VS_S.md","9aed0eab34f54019c21e11ff580967d7a3188144cbbe8fe274513b27a267fd6a"],["cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md","a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"],["cl_mainline_owner_mtr_womd_20261226/OWNER_RULING_MTR_WOMD_20261226_1421.md","c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3"],["cl_mainline_board_dense_20261222/MAINLINE_EIGHT_RECHECK_20261226.md","c5bed9f5744df776d1138cdca0df4857e7170bc4cc2cb892fc34360c72b9e1af"]]''')
def ck(key,v,expected):
    print(key,'observed',v,'expected',expected,flush=True)
    if v!=expected:raise SystemExit(2)
def path(i):return Path(files[i-1][0])
print('Python',sys.version.split()[0],'stdlib decimal no random numbers. Fixed internal summaries.')
for i,(name,sha) in enumerate(files,1):
    p=Path(name)
    now=hashlib.sha256(p.read_bytes()).hexdigest()
    if sha:ck('file%02d'%i,now,sha)
    else:print('recorded%02d'%i,now)
    if i in (20,21,33,42,43):
        hits=[]
        for a in p.parent.glob('CLAIMS_'+p.stem+'*.txt'):
            z=a.read_text('utf-8-sig').splitlines()
            if z and z[-1]=='RESULT: PASS' and 'draft sha256 after fill: '+now in z:
                hits.append((a.name,z[-1]))
        print('existing receipts',i,hits)
def rows(i):return list(csv.DictReader(io.StringIO(path(i).read_text('utf-8-sig')),delimiter='\t'))
a=rows(4)
ck('support and order',[(r['line'],r['member'],r['unit']) for r in a],[('MTR-F',k,'mm') for k in ('20261006','20261007','20261008','joint')])
fields=['B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3']
graded=['W4','W2','W1','W3']
ck('schema',list(a[0])==['line','member','unit']+[u+z+'_mm' for u in fields for z in ('','_lower','_upper')]+['state_'+x for x in graded]+['Delta_mm','m_mm'],True)
ck('held list only',[(z['field'],z['category']) for z in rows(5)],[('profile/12b/C','small_cell'),('profile/12b/F','small_cell')])
tolerance=D('1e-7')
def val(r,c):return D(r[c+'_mm'])
def rd(x,d=ROUND_HALF_UP):return x.quantize(D('.001'),rounding=d)
def band(r,f):return tuple(val(r,f+o) for o in ('','_lower','_upper'))
def show(r,f):
    mu,l,u=band(r,f)
    return '%s [%s,%s]'%(rd(mu),rd(l,ROUND_FLOOR),rd(u,ROUND_CEILING))
def equal(name,x,y):
    print(name,'observed',x,'expected',y,'absdiff',abs(x-y),'tolerance',tolerance)
    if abs(x-y)>tolerance:raise SystemExit(2)
for r in a:
    key=r['member']
    for c in fields:
        mu,l,u=band(r,c)
        ck(key+' '+c+' finite ordered band '+show(r,c),all(x.is_finite() for x in (mu,l,u)) and l<=mu<=u,True)
    if r!=a[-1]:ck(key+' no per-seed grades or delta',all(not r[c] for c in list(r)[-6:]),True)
    b,w3,w4,ns,w2,w1,ss,bmw=[val(r,c) for c in fields]
    for name,x,y in [('S-C',ss-b,w1),('N-C',ns-b,w4),('S-N',ss-ns,w2),('W1',w4+w2,w1),('B-W3',b-w3,bmw)]:
        equal(key+' '+name,x,y)
    print(key,'from training table: N6, S, no paired bands',ns-w3,ss-w3)
j=a[-1];delta=val(j,'Delta')
for c in fields:
    equal('mean '+c,sum(val(r,c) for r in a[:3])/3,val(j,c))
for c in graded:
    m,l,u=band(j,c)
    state=('A' if m>=delta else 'B' if u>=delta else 'C') if l>0 else ('D' if u<delta else 'E')
    ck('grade '+c,state,j['state_'+c])
raw=delta*100
w2,lo,hi=band(j,'W2')
print('implied avg native ADE from reported Delta; cannot independently recover Delta',raw,'m from member 07',val(j,'m'))
print('W2 as percent native, point and upper scaled by same observed native',w2/delta,hi/delta)
print('W2 interval span',hi-lo,'Δ minus W2 upper',delta-hi)
print('derivation only: pre-existing C(F0) 4.8 percent rule boundary mm',raw*D('.048'))
print('G_CG over C for tie S vs CG',val(j,'W1'),'G_CG over N6 for tie',w2)
print('range max-minus-min of three W2',max(val(z,'W2') for z in a[:3])-min(val(z,'W2') for z in a[:3]))
print('restate predicates only, not validating time or sealed forecasts',val(j,'W4')<2,hi<delta,w2>0)
for name in ['B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3']:
    print('update',name,' / '.join(show(r,name) for r in a))
print('earlier full support 95% W2 published spans, descriptive only')
for row in path(8).read_text('utf-8-sig').splitlines()[25:29]:
    parts=row.split('|')
    x=parts[4].replace('−','-')
    low,high=[D(v.strip()) for v in x.split('[')[1].split(']')[0].split(',')]
    print(parts[1].strip().split()[0],'width',high-low,'upper below per-system reference',high<D(parts[2].strip()),'low>0',low>0)
print('RESULT: PASS')
