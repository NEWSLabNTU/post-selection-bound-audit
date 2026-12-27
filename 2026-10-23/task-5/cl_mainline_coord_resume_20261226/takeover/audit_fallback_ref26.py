"""Coordinator. Check locally committed, synthetic arithmetic and three already released references only.
No application import, real per-window file, restricted file, site or analysis execution.
"""
from pathlib import Path
from fractions import Fraction as Q
from decimal import Decimal, ROUND_HALF_UP, ROUND_CEILING, ROUND_FLOOR
from hashlib import sha256
import sys, json, re, ast

T=Path.cwd()
pins={
 "C01": [
  "cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md",
  "7891d3aec209916b00def29e4a2e852c43d615f6414afe2980601d755ddb6e1a"
 ],
 "C02": [
  "cl_mainline_threeway_20261226\\CLAIMS_NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_2.txt",
  "28089ff3b7e987a6b27d1f597a420015b5331d6d3b55b67eec0083e8f55c48fe"
 ],
 "C04": [
  "cl1329_keyan11\\b2_1226\\b2_item4_03.py",
  "890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"
 ],
 "C06": [
  "cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md",
  "bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"
 ],
 "C07": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_FALLBACK_TRANSFERRAL_20261226.txt",
  "9019e95e139e179ab586108609df829de18a584875ee5870ee4578ed842532e4"
 ],
 "C08": [
  "cl1329_keyan11\\b2_1226\\b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "C17": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_records42.py",
  "8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"
 ],
 "C18": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\staged_r11.py",
  "8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"
 ],
 "C19": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py",
  "afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"
 ],
 "C41": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\fallback.py",
  "f91673ba66f56722d6925bfe4befa9363fce33f4af6d5a5495039ac718c77a2b"
 ],
 "C42": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\columns.py",
  "044f6e2c8e8cc1d7e6107e4b8fc545f11ac63c8f970072b57fa84ca537f3659c"
 ],
 "C43": [
  "cl1329_keyan11\\deep_1225\\deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 "C44": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\run_fb.py",
  "e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579"
 ],
 "C45": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\source_map.py",
  "525e8a57b75e6fec4b8696b73c88e52f1f92eb287a9f76a13b54e8c128bb448a"
 ],
 "C46": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\scan_fb.py",
  "bdb586b14ec21b80b24fd6b5612fdeb8c12e59af962bdf648daa243270267a1f"
 ],
 "C47": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\v6_fb.py",
  "6471ea7729c5b80451c2499c4b10e3b95006103e27642958be7d21025aae3e7c"
 ],
 "C48": [
  "cl1329_keyan11\\b2_1226\\pc_handover_1226_01\\STEP1_WOMD_R5_20261226.md",
  "ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f"
 ],
 "C49": [
  "cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md",
  "c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"
 ],
 "C50": [
  "cl1329_keyan11\\b2_1226\\make_b2_tables_01.py",
  "502a84f4f0cb609fd9bd585e33925a2b422eec23de59389bd4815ad903157955"
 ],
 "C51": [
  "cl1329_keyan11\\b2_1226\\look_item4_03_done.txt",
  "99aba69998f8237f10df7fe2fa059f3ce5e57e204dba579ffd846605359b0715"
 ],
 "C52": [
  "cl1329_keyan11\\b2_1226\\look_fstat_keys_04_call01.txt",
  "c23f321e2b6c7aa2ad22bec5dc9db33775b1606eaa6549d6a8e7014481d28db6"
 ],
 "C53": [
  "cl1329_keyan11\\b2_1226\\fstat_keys_01.py",
  "0b7cb6d329ac832010af4f6abd1f1f63e74f53d0f564ad58db48993c80888ce2"
 ],
 "C54": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\paper_g.py",
  "75098c6681e20ef7ecea3a2e5461cde6ed4ac66d3f940983c7ae2036b911c8d7"
 ],
 "C55": [
  "cl1329_keyan11\\b2_1226\\deliv3\\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt",
  "ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3"
 ],
 "C56": [
  "cl1329_keyan11\\b2_1226\\look_item4b_02_done.txt",
  "ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b"
 ],
 "C57": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\synthetic.py",
  "55dcdad3affbae7d02cc8361f68dd16acbc0660bf781882df625454db7c6a203"
 ],
 "C58": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\records\\g_ref.json",
  "7c288695f5693850bf53eb707a2e4f9e517fcdf82b9984f679d5125013f2c8a2"
 ],
 "C59": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\records\\route_ok\\three.json",
  "852f4a3c5be3fd8e064d4b2ce4e1c8f9f6da57230d978fbb7c9fe51b08870ba7"
 ],
 "C63": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\PLAN_FALLBACK_PC_20261226_r2.md",
  "54c49f9eed892c6a112b18d29c9ab6849d741922ed2f69fd9a6518f8659c2481"
 ],
 "C64": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\CLAIMS_PLAN_FALLBACK_PC_20261226_r2.txt",
  "ce3bb7f59e55449fdd2a200128f5c96e1361cd07a2f25ae09c38f59ff0447ab2"
 ],
 "C65": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\records\\synthetic.txt",
  "f81d9871856492f3b950a8cdde0208c15bbeadb5e1ee7e6ec9a1fa155386e900"
 ],
 "C66": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\records\\paper_g.txt",
  "2c4c1d748967f8da28739ae850069dd78bc2d55431a949d421d8ae2b6e7b4386"
 ],
 "C67": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\inventory_fb.py",
  "96ec97db758ef2fad658a8038771a1591059fddf3bcefe4f84cbfedb8f9aef92"
 ],
 "C68": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\records\\inventory_fb.txt",
  "26b2996fcdb8f8da7e8cb607b99ff80fc1bd821e0b831a9822b23054fc1160c7"
 ],
 "C69": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\records\\header_fb.txt",
  "95edb88109bbd65b3814324733e7bade0ab809d59d5e12e4c6044e7764086d47"
 ],
 "C70": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\records\\plan_gate_r2.txt",
  "462578996e1e3a8ce89b61053a39d5d8aa54f0d48431caca7ca201a6346a45ef"
 ],
 "C71": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\records\\pre_scan.txt",
  "2910d73cb8293c4b6c1d6328f57da191ea110230a2ce4c6f5a378a4945e506f7"
 ],
 "C72": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\records\\source_map.txt",
  "3f1ace53a6f4108b241ff47f6be767224a3367191bacfef083290cb12cb63437"
 ],
 "C73": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\records\\zero_fb.txt",
  "0850740528b382a26fc21d8a7640d2d321bc1ac21e4329dbaa62c51d2bd423bf"
 ],
 "C74": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\records\\pins_fb.txt",
  "b300941142579d2db73098760b4e3ffd89f5df4db7feb79a4fcd75d85d5d299d"
 ],
 "C75": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\records\\zero_ruling_fb.txt",
  "5261bfd837166cee75edfbf8139da5eaf606678da87af6f451e82236d5d69951"
 ],
 "C76": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\header_fb.py",
  "f20f0191869d9b25d858586df9ddd7bf3d96bdc7c780a7d942a3c4d23a22310c"
 ],
 "C60": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\PLAN_FALLBACK_PC_20261226.md",
  "495da21123b9cc55d3c1c191f5a73aa34bdf03752d1a8fa9ca5928981ca63f77"
 ],
 "C61": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\records\\plan_gate.txt",
  "5a76a78bec47c10bbcc8de2ef08b89228c57ba2cfa8efc0cdea9df092ac2a365"
 ],
 "C62": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_1226\\CLAIMS_PLAN_FALLBACK_PC_20261226.txt",
  "1061a198438a62d68331b53efa52901f416deedb7ab5ee94d91f636de4f032e0"
 ]
}
def ck(k,val,exp):
    print(k,'observed',val,'expected',exp,flush=True)
    if val!=exp: raise SystemExit(1)
def lines(k):
    return (T/pins[k][0]).read_text(encoding='utf-8-sig').splitlines()
def bind(k):
    path,h=pins[k]
    ck(k+' '+path,sha256((T/path).read_bytes()).hexdigest(),h)

for k in pins: bind(k)
for k,b in [["C01","C02"],["C06","C55"],["C63","C64"]]:
    r=lines(b)
    ck(b+' last',next(x for x in r[::-1] if x.strip()),'RESULT: PASS')
    ck(b+' bound',r[1],'draft sha256 after fill: '+pins[k][1])

# Draw and signed-effect checks are independent of the candidate code.
# Reconstruct from the actual toy source and use exact scalar arithmetic, no matrix multiply.
def lit(k,name):
    tr=ast.parse('\n'.join(lines(k)))
    return ast.literal_eval(next(n.value for n in tr.body if isinstance(n,ast.Assign)
                    and isinstance(n.targets[0],ast.Name) and n.targets[0].id==name))

ck('only table header changed', [i+1 for i,(a,b) in enumerate(zip(lines('C60'),lines('C63'))) if a!=b],[16])
ck('only added citations', sha256((T/pins['C63'][0]).read_bytes().replace('必过及原预期 [C23][C39][N01]'.encode(),'必过及原预期'.encode())).hexdigest(),pins['C60'][1])
pub=('NDPNet','AutoBot','Wayformer')
arms=('CG|F0','S|F0','Sdonor|F0','N6|F0')
ck('public roster',lit('C41','PUBLIC'),pub)
ck('arm order',lit('C41','ARMS'),arms)
ck('seeds',lit('C41','SEEDS'),(20261006,20261007,20261008))
# Old source named key lines. A header records available columns of that source only.
header=lines('C51')[205].split(' ',2)[2].split(',')
for arm in arms:
    for field in ['_total_mm','_increment_mm']:
        col=arm.replace('|','_')+field
        ck('AutoBot first header '+col,header.count(col),1)
ck('S row',header.count('S_F0_action_row'),1)
ck('NDPNet names at first line',lines('C51')[109].split(' F0-36')[0].split('F0-29=')[1].split(','),['C_eval','N6','N6_abstain','N6_fit_mm','N6_projection','N6_threshold','S','S_abstain','S_action','S_eligible','S_fit_mm','W1','W2','W3','W4','other_totals'])
wf=('C|F0','CG|F0','S|F0','Sdonor|F0','M1','M2','N6-1se')+tuple('N%d|F0'%i for i in range(1,7))
ck('WF source order',lines('C43')[72],"WF_ARMS = ('C|F0', 'CG|F0', 'S|F0', 'Sdonor|F0', 'M1', 'M2', 'N6-1se') + tuple('N%d|F0' % i for i in range(1, 7))")
ck('WF offsets', [wf.index(x) for x in arms],[1,2,3,12])
# Cloned reference must be taken from the three authorized ordinary published rows.
ref=json.loads('\n'.join(lines('C58')))
ck('references',sorted(ref),sorted(pub))
for model,nkey,body,src in [('NDPNet','C150',163,324),('AutoBot','C152',165,449),('Wayformer','C156',169,577)]:
    old=lines('C56')[src-1]
    bodyrow=[s.strip() for s in lines('C06')[body-1].strip('|').split('|')]
    ck(model+' identity',bodyrow[:3]+[bodyrow[-1]],[model,'全部窗','N6','['+nkey+']'])
    ck(model+' raw evidence',next(s for s in lines('C06') if s.startswith(nkey+' | ')).split(' | contains ')[-1],json.dumps(old))
    ck(model+' original tag',old.split(' comb_minus_S=')[0],'I4B_FALLBACK_PAIR '+model+' all corr=N6')
    pt,pair=old.split(' comb_minus_corr=')[1].split(' A95=')
    vals=[pt]+pair.split(',')
    ck(model+' raw triple',ref[model]['raw'],vals)
    ck(model+' row',ref[model]['key'],'all/N6/comb_minus_corr')
    ck(model+' model',ref[model]['model'],model)
    r=[Decimal(v).quantize(Decimal('.001'),rounding=m) for v,m in zip(vals,(ROUND_HALF_UP,ROUND_FLOOR,ROUND_CEILING))]
    shown=f'{r[0]} [{r[1]}, {r[2]}]'
    ck(model+' display',[shown,ref[model]['shown']],[bodyrow[4]]*2)
# Manual fixture read from C57. Independent sum of each strategy using fractions.
toy=lines('C57')
for item in ['x=np.array([[(0,0,-3)[i],0,3,0],[6,-3,-1,0],[3,-4,0,0],[0,1,0,0]],float)',
             'on=np.array([[i!=1,0,1,0],[1,1,1,0],[1,1,0,0],[1,1,0,0]],bool)',
             'm=np.array([[0,0,0,3],[1,1,3,3],[0,1,2,3]]*2)']:
    ck('toy '+item,[s.strip() for s in toy].count(item),1)
def mean(v):return sum(v,Q(0))/len(v)
def value(w):
    vals=[]
    for g,act in [(0,True),(0,False),(-3,True)]:
        u=(act,False,True,False)[w]
        c,s,d,n=(g,0,3,0)[w],(6,-3,-1,0)[w],(3,-4,0,0)[w],(0,1,0,0)[w]
        vals.append((s if not u else 0,s-d if not u else 0,s-n if not u else 0,c-s if u else 0))
    return list(map(mean,zip(*vals)))
v=list(map(value,range(4)))
ck('hand fixture sums',list(map(sum,zip(*v))),[-1,2,-2,-1])
models=json.loads('\n'.join(lines('C59')))
ck('synthetic ordinary',tuple(x['model'] for x in models),pub)
keys=('minus_CG','minus_donor_fill','minus_N6_fill','minus_S')
for u,size in [('all',4),('own',3)]:
    draws=[[0,0,0,3],[1,1,3,3],[0,1,2,3]]*2
    for i,k in enumerate(keys):
        yy=sorted(mean([v[j][i] for j in dd if j<size]) for dd in draws)
        # Six observations, both extremes occur twice. Linear 2.5 and 97.5 percentiles equal extrema.
        ck(u+' equal extreme neighbors '+k,[yy[0],yy[-1]],[yy[1],yy[-2]])
        target=dict(n=size,point=float(mean([r[i] for r in v[:size]])),A95=[float(yy[0]),float(yy[-1])])
        for m in models:ck(m['model']+' '+u+' '+k,m[u][k],target)
    for m in models:
        cc=m['seeds']
        ck(m['model']+' '+u+' counts',[(cc[str(s)][u]['cg_closed'],cc[str(s)][u]['s_in_closed']) for s in [20261006,20261007,20261008]],[(size-2,1),(size-1,2),(size-2,1)])
print('Scope: old three all-window G rows plus synthetic three public routes only. No research output computed.')
