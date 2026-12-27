"""Read ONLY public administrative material, provided papers, original source code and authorized aggregate tables. No raw observations."""
from pathlib import Path
from hashlib import sha256
from statistics import mean
import math,re,sys
print('python',sys.version)
paths={}
for k,name,expected in [["isp","cl1329_keyan11/b2_1226/deliv3/B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],["i4b","cl1329_keyan11/b2_1226/b2_item4b_01.py","b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"],["i4tab","cl1329_keyan11/b2_1226/make_b3_tables_03.py","138ce74c24b07654bbb2feb049159c1806c0b08885b7cef5c6a1acb50ae30ef0"],["ico","cl_mainline_coord_resume_20261226/takeover/RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.md",""],["isr","cl1329_keyan11/b2_1226/look_item4b_02_done.txt",""],["irq","cl1329_keyan11/da29/r2/collect_01/fit29/cl244_core.py",""],["lg","cl1329_keyan11/da29/r2/collect_01/fit29/cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],["l259","cl1329_keyan11/da29/r2/collect_01/fit29/cl259_core.py","cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae"],["lr0","cl1329_keyan11/b2_1226/pc_handover_1226_01/STEP1_WOMD_R5_20261226.md","ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f"],["i3","cl_mainline_private_20261226/loss_split_20261226/LOSS_SPLIT_AND_OWN_MENU_REVIEW_20261226.md","7d7a5c3867867261b89b7425b67ddc3a010306f91015cb4f95cc930ec48f3d0e"],["B","cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"],["l3","cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["l4","cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md","a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"],["lmr","cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP02_DONOR_ROW.md","eecf4388106061f0e83c170106333822b23ad78bafbb2a77c74d810932cf4847"],["ln","cl_mainline_n6_method_check_20261223/OWNER_N6_1043_20261223.txt","a0320626c6ad7c8b0cec6c01ec7067de0d5e0aa2b9e5d5cc9f2c1cf3e2d0ff70"],["lc1","cl_mainline_owner_20261226/OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt","c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc"],["lo","cl_mainline_owner_20261226/OWNER_CLAIM_DENSETNT_ROW_AND_MTR_ROW_2142_20261226.txt","b487d69bb9f3bfb0375aff466fbc36ac4c3b4a1e9b37c94ae39bb5f28a6fd7b6"]]:
    p=Path(name)
    if k in ('isp','ico'):
        qs=[q for q in p.parent.glob("CLAIMS_"+p.stem+"*.txt") if re.fullmatch(r'(?:_\d+)?',q.stem[len('CLAIMS_'+p.stem):])]
        accepted=[]
        for q in qs:
            ll=q.read_text(encoding='utf-8-sig').splitlines()
            val=next((x.partition(': ')[2] for x in ll if 'draft sha256 after fill:' in x),'')
            print('RECEIPT',q.name,sha256(q.read_bytes()).hexdigest(),val,ll[-1])
            if ll[-1]=='RESULT: PASS' and (not expected or val==expected):accepted.append(val)
        print('Matching receipts observed',len(accepted),'expected 1')
        if len(accepted)!=1:raise SystemExit(2)
        expected=accepted[0]
    found=sha256(p.read_bytes()).hexdigest()
    print(k,'observed',found,'expected',expected or '(identified at read, no predefined digest)',name)
    if expected and expected!=found:raise SystemExit(2)
    paths[k]=p
def L(k,n):return paths[k].read_text(encoding='utf-8-sig').splitlines()[n-1]
def ck(title,got,want,eps=0):
    print(title,'observed',got,'expected',want,'tolerance',eps)
    if (abs(got-want)>eps if eps else got!=want): raise SystemExit(2)
def fl(x):
    return '%.3f'%(math.floor(1000*x)/1000)
def ce(x):
    return '%.3f'%(math.ceil(1000*x)/1000)
for name,i,n,t in [('NDPNet',324,163,29),('AutoBot',449,165,26),('Wayformer',577,169,27)]:
    line=L('isr',i)
    ck('source',line.split(' comb_minus_S')[0],'I4B_FALLBACK_PAIR '+name+' all corr=N6')
    rx=re.findall(r'(comb_minus_S|comb_minus_corr)=([^ ]+) A95=([^,]+),([^ ]+)',line)
    ck('two fields',[s[0] for s in rx],['comb_minus_S','comb_minus_corr'])
    d=[]
    for col,(key,x,a,b) in enumerate(rx):
        x,a,b=map(float,(x,a,b));d.append(x)
        print(name,key,x,a,b)
        ck('paired report',L('isp',n).split('|')[4+col].strip(),('%.3f [%s, %s]'%(x,fl(a),ce(b))))
    w=L('B',t).split('|')[4].strip().split()[0]
    print('all-window subtraction vs W2, no interval subtraction',name,d[1]-d[0])
    ck('W2 rounded',format(d[1]-d[0],'.3f'),w)
print('PASS 3 models, 6 paired intervals, 3 accounting identities. No inference on missing gate flags.')
