from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'PREP_CARDS_AND_NONLABEL_ID_20261227.md','7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2','c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22')
import re,json
pins={k:(T/path[3:],h) for k,_,path,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
def checked(k):
    path,h=pins[k]
    ck('present '+k,path.is_file(),True)
    data=path.read_bytes()
    ck(k+' identity',hashlib.sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig').splitlines()
old=["C1808 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_handover_1226_01\\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f","C1812 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\HANDOFF_CUSTODY_PC_20261227.md | c64b245ad5f1bc61af86e673df630cb70f268285e68d2ecd02305dd47a119769","C1814 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_ndp_first_binding_1227\\HANDOFF_NDP_FIRST_BINDING_PC_20261227.md | a3edc87c3987c263240ef1a98ee72253184fdb6ea88b756ebf00d1d543be3d5a","C1855 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_fields_four_1227\\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md | 23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358","C07 | sha | T5\\cl1329_keyan11\\b2_1226\\look_i5_02_call01.txt | 1efc978ff56f38cbfde540a729b81e9fadeda876702d0cf2cdd8bc8cbdbfc60e","C09 | sha | T5\\cl1329_keyan11\\b2_1226\\look_i5_01_call01.txt | 459bf594ff4af2253793379b8bfae3173306772bc50ccce8bc612473640c6f07","C1920 | sha | T5\\cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_WHAT_TO_CHECK_ON_241_20261227.md | 130114aba0bf143a6da3e96c45cea22293b49af8b0803968f5d522f8f6ed7445","C06 | sha | T5\\cl1329_keyan11\\b2_1226\\deliv3\\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt | ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3","C2102 | sha | T5\\cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\RECEIPT_W4ID241_1227_01_PC.md | a816884bfbc807ccb28a5b727016ff908c73870e28c064454f943c428b4b7a10"]
for row in old:
    k,_,name,h=row.split(' | ')
    pins[k]=(T/name[3:],h)
keys=['C1930','C1996','C2002']+[s.split()[0] for s in old]
base=T/'cl1329_keyan11/ndp_s5_port/nl04/code'
m=json.loads('\n'.join(read(base/'s5_source_pins.json','3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36')))
for k in keys:
    lines=checked(k)
    if k=='C07': span=[2,3,9,10,*range(18,31),*range(35,39)]
    elif k=='C09':span=[2,3,4,82,83,84,*range(112,146),*range(188,214)]
    elif k=='C1920':span=[*range(15,27),*range(32,37)]
    else: span=range(1,len(lines)+1)
    # Only literal provenance/identity references. Never print scientific text.
    scope={i:lines[i-1] for i in span if i<=len(lines) and not re.search(r'trace.cuts|\bMTR\b|private',lines[i-1],re.I)}
    names=[v['derived_name'] for v in m['provenance'].values()]+['s5_source_pins.json','3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36','predictions.sqlite','k31_a.jsonl','FEATURES_WOMD_HISTORY.csv','derived_241','womd_recv_v1/ndpnet','bindings/config.json']
    print(k,'literal lines in previous indices (may be empty)',{('PC pin' if len(term)==64 else term):[i for i,t in scope.items() if term in t] for term in names})
    for term in ('original_sha256','payload'):
        field='provenance' if term=='original_sha256' else 'ledgers'
        print(k,'old evidence exact digest occurrences for '+term, {seed:[i for i,t in scope.items() if r[term] in t] for seed,r in m[field].items()})
    if k=='C1920':
        for i in (15,16,17,18,19,20,21,22,23):
            if i in scope and not re.search('Dense|受限|MTR',scope[i],re.I):
                print(k,i,re.sub(r'[a-f0-9]{64}','<full>',scope[i][:440]))
print('Index text only. No judgement by absence of a string outside the stated material.')
