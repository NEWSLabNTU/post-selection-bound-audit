"""Static join of administrative evidence. No decoding the embedded old payload or accessing original site records."""
import ast
import hashlib
import json
import re
import sys
from pathlib import Path

HOME = Path(__file__).resolve().parent
PINS = {
 "17": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "22": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py",
  "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
 ],
 "31": [
  "cl1332_mtr_nuplan_118\\exec\\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md",
  "32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4"
 ],
 "37": [
  "cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_I01_r2.md",
  "25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"
 ],
 "81": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_ADMIN.json",
  "48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3"
 ],
 "158": [
  "cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\executor_prep\\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
  "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
 ],
 "169": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\mtr_binding.py",
  "e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"
 ],
 "171": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "172": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\f3_inputs.py",
  "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
 ],
 "186": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\mtr_binding.py",
  "b247c9cab43f82cf9f32fa46cac8cec6c65f0a25280011fd16cb203fb20719dd"
 ],
 "194": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\DEV08_SOFTWARE_PC.zip",
  "ebd0c30200e1f627bf018c07ab2c788bc11ff478a1827edc29462ce59f748116"
 ],
 "195": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\SOFTWARE_08.json",
  "2a0d39219edf823ba9c6d0042a84881b1ada759f38c05568b1943aa53472a7d4"
 ],
 "199": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\boundary08.py",
  "7547714bda514aeec5b6dbb277b37490e1dd44648a5dbab1da017872ecebb902"
 ],
 "201": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\dev08_entry.py",
  "971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c"
 ],
 "202": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\f3_inputs.py",
  "efc0049c918068dd12a9adffbb21aa0fcb84c2b40244fcfa9cb7d9a3cfa27998"
 ],
 "203": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\joint08.py",
  "030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850"
 ],
 "204": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\mtr_binding.py",
  "af875d0eab5f22258b2bd0a464eaabccd47ca4a0cceda302dcd2d63ba3231447"
 ],
 "208": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\scoring_entries.py",
  "8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca"
 ],
 "228": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\HANDOFF_ASSEMBLE_O.md",
  "dbc51d172488886017af2d0b8a434dccb3b7ee8ab49c327a4d5538d757730154"
 ],
 "229": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\CLAIMS_HANDOFF_ASSEMBLE_O.txt",
  "b814533e1f2bba999643232ff148a340a69595da48a9e755f0f894d8dfc26097"
 ],
 "234": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "235": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "241": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\pack_contact.py",
  "eae2b2537aada0487c93bc46da951d7440662795d78bae199eeaa050cb89d034"
 ],
 "245": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\INSTALL_08_241.sh",
  "a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb"
 ],
 "247": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\INSTALL_CONTRACT_08.json",
  "6728e5f07c7a7708743b32359f22b4ba7d883af83e31835d3aa50dc0495a946c"
 ],
 "255": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\HANDOFF_INSTALL_CONTACT_08.md",
  "5ae507c954d9df5a593f7c656bfc7df71bfc06714ed604a747898857d74f423f"
 ],
 "256": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\CLAIMS_HANDOFF_INSTALL_CONTACT_08.txt",
  "287615d554000dca8331e73ab8a0b8e82d49ad2724b54b0ad3b8d8e6e2dcba16"
 ],
 "257": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "258": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "260": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\receive_MT08SW29O01.txt",
  "312925ab5986f00da9f3288d7de628b111cd2f403b6a9feab662036d4814c3a9"
 ],
 "262": [
  "cl_mainline_coord_resume_20261226\\takeover\\MTR_08_SW_INSTALL_29O_r2.md",
  "6f264310c162188880f66b9224e90aa9b292a3da05edc88e6c6623af631f1fdd"
 ],
 "263": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_08_SW_INSTALL_29O_r2.txt",
  "c3440c55e472c2abc7fb9414f4f3183bf76276ebf983583ec5bc5d703d7a543e"
 ],
 "266": [
  "cl_mainline_coord_resume_20261226\\takeover\\receive_MT08SW29O01.py",
  "9624a09e5e62a518011fa6fd3c4c519606d451db8d712bbd450d7ee62c607228"
 ],
 "275": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\current_o.py",
  "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
 ],
 "277": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\records\\ORIGIN_REQUEST_N.json",
  "4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"
 ],
 "279": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\r03_full.sh",
  "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
 ],
 "280": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\rehearse_mtr.py",
  "f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7"
 ],
 "281": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "284": [
  "cl783_mtr_design_r10\\SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md",
  "8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5"
 ],
 "285": [
  "cl783_mtr_design_r10\\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md",
  "e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a"
 ]
}
def sha(b):
    return hashlib.sha256(b).hexdigest()

def eq(what, value, expected):
    print(what, 'observed=', value, 'expected=', expected, flush=True)
    if value != expected:
        raise SystemExit(1)

def version(i):
    return PINS[str(i)][1]

def plain(i):
    return raw[i].decode('utf-8-sig').replace('\r\n','\n')

def literal(i, name):
    matches = [stmt.value for stmt in ast.parse(raw[i]).body if isinstance(stmt, ast.Assign)
               and any(isinstance(t, ast.Name) and t.id == name for t in stmt.targets)]
    eq(f'C{i} literal {name}',len(matches),1)
    return ast.literal_eval(matches[0])

def claim(i, label, dest):
    rows = [r.split('|') for r in plain(i).splitlines() if r.startswith(label+' | sha |')]
    eq(f'C{i} {label} count',len(rows),1)
    pair = [rows[0][2].strip().replace('/', '\\').removeprefix('T5\\'), rows[0][3].strip()]
    eq(f'C{i} {label} source',pair == PINS[str(dest)],True)

def checked(line, what, expected):
    eq('receipt '+what, line == what+' observed '+str(expected)+' expected '+str(expected),True)

def save(name,data):
    payload = (json.dumps(data,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode()
    with (HOME/name).open('xb') as f:
        eq(name+' bytes',f.write(payload),len(payload))
    eq(name+' digest',sha((HOME/name).read_bytes()),sha(payload))

def admin(i,j):
    lines=plain(j).splitlines()
    eq('C'+str(j)+' filled', [r for r in lines if r.startswith('draft sha256 after fill: ')],
       ['draft sha256 after fill: '+version(i)])
    eq('C'+str(j)+' end',lines[-1],'RESULT: PASS')

def receipt():
    # The previous verifier and report are inputs, never invoked here. The two log pins are references only.
    p=literal(266,'pins')
    eq('receipt keys',list(map(int,p)),[3895,6517,6518,6532,6533,6534,6535,6538,6539,6540,6541,6542,6543,6544,6545,6546,6547])
    for key,i in [(6517,245),(6518,247),(6533,255),(6534,256),(6535,241),(6538,262),(6539,263)]:
        path,v=p[str(key)]
        eq('C'+str(key)+' linked',(path.replace('/','\\'),v)==tuple(PINS[str(i)]),True)
    for key in ('6543','6544'):
        rel,v=p[key]
        owner=[row.split('|') for row in plain(257).splitlines() if row.startswith('C'+key+' | sha |')]
        eq('C'+key+' singleton',len(owner),1)
        eq('C'+key+' reference only',(owner[0][2].strip().removeprefix('T5\\').replace('\\','/'),owner[0][3].strip())==(rel.replace('\\','/'),v),True)
    r=plain(260).splitlines()
    eq('receipt lines',len(r),41)
    checked(r[0],'self',version(266))
    for n,k in enumerate(p,1):
        checked(r[n],'C'+k,p[k][1])
    for k,n in (('6538',18),('6533',20)):
        checked(r[n],'filled C'+k,'draft sha256 after fill: '+p[k][1])
        checked(r[n+1],'pass C'+k,'RESULT: PASS')
    for n,tag in enumerate(('outer rc','inner rc'),22):
        checked(r[n],tag,0)
    checked(r[24],'same job',('10.4.42.241',12846,12846,version(262),'MT08SW29O01'))
    for n,tag in enumerate(('times','exact raw request','PC receipt CRLF'),25):
        checked(r[n],tag,True)
    checked(r[28],'out pin',p['6544'][1])
    checked(r[29],'err pin',p['6545'][1])
    checked(r[30],'contract',True)
    manifest=json.loads(raw[195])
    c=json.loads(raw[247])
    eq('wire',(c['wire_sha256'],c['wire_bytes']),(version(245),len(raw[245])))
    eq('PC manifest',c['manifest'],version(195))
    eq('C1 archive',(manifest['archive'],c['archive_sha256']),(version(194),)*2)
    members={name:row['sha256'] for name,row in manifest['members'].items()}
    eq('size',(len(members),c['member_count']),(16,16))
    for i in (199,201,202,203,204,208):
        name=Path(PINS[str(i)][0]).name
        eq('assembly '+name,members[name],version(i))
    tree=sha(json.dumps(members,sort_keys=True,separators=(',',':')).encode('ascii'))
    eq('tree',tree,c['tree_sha256'])
    notice='SOFTWARE08 VERIFIED 16 '+version(194)+' '+tree+'\n'
    eq('contract line',c['only_stdout'],notice)
    eq('stdout identity',sha(notice.encode())==p['6544'][1],True)
    eq('stderr empty',c['only_stderr']=='' and sha(b'')==p['6545'][1],True)
    full=notice+'\n[ssh_log] #12846 host=10.4.42.241 rc=0\n'
    eq('receipt notice','\n'.join(r[31:38])=='notice observed '+full+' expected '+full,True)
    dates=['2026-12-29T14:32:51+08:00','2026-12-29T14:32:53+08:00']
    eq('installation',r[38],'INSTALLED SOURCE ONLY '+' '.join(dates)+' 16')
    checked(r[39],'self after',version(266))
    eq('receipt complete',r[40],'ACCEPTED_CHECK 17')
    eq('text version',manifest['registration_text'],version(158))
    for field in ('ROOT','REAL_H5','REAL_SHA','permission','signature_A','approved_deployment'):
        eq('not issued here '+field,manifest[field],None)
    return dict(receipt=version(260),verifier=version(266),job='MT08SW29O01',number=12846,
                at=dates,host=c['host'],destination=c['destination'],order=version(262),
                contract=version(247),request=version(245),archive=version(194),manifest=version(195),
                members=members,tree=tree,installation='source-only')

def registration():
    for src,ref,dst in [(158,'C01',285),(158,'C02',284),(284,'C01',285)]:
        claim(src,ref,dst)
    lines=plain(284).splitlines()
    eq('earlier signature scope at L9 and L15',all('8.6' in lines[k-1] and '另签' in lines[k-1] for k in (9,15)),True)
    s=plain(158).splitlines()
    eq('production page reference', "C49 | line | T5\\"+PINS['158'][0]+" | 75 |" in plain(31),True)
    eq('formal scope precision','2,915 ego windows' in s[32],True)
    for n,word in [(75,'epoch 40'),(81,'20261008'),(397,'Signature A'),(401,'unsigned'),
                   (411,'TO COMPLETE AT SIGNATURE'),(429,'completed declaration')]:
        eq('v2 line '+str(n),word in s[n-1],True)
    eq('candidate knowledge rows',[line.count('[TO COMPLETE]') for line in s[414:417]],[3,3,3])
    return dict(text=version(158),v2='unsigned-candidate',signature_A='not-located-in-scope',
                earlier_record=version(284),earlier_scope_excludes='8.6',
                declaration_rows=[x.split('|')[1].strip() for x in s[414:417]])

def formal():
    basis=json.loads(raw[81])
    tgt=literal(201,'TARGET')
    eq('administrative target',tgt==basis['expected'],True)
    complete=[line.split('COMPLETE ',1)[1] for line in plain(37).splitlines()
              if line.startswith('C2905 | line |') and 'COMPLETE ' in line]
    eq('I01 report literal',len(complete),1)
    j,_=json.JSONDecoder().raw_decode(complete[0])
    eq('I01 provenance',(j['stage'],j['seed'],j['rc']),('I01',tgt['seed'],0))
    eq('index/cache/checkpoint',(j['indices']['formal'],j['cache'],j['checkpoint_sha256'])==
       (tgt['formal_index'],tgt['cache_index'],tgt['checkpoint']),True)
    eq('formal support',j['n_windows'],tgt['formal_count'])
    for key,value in dict(SEED=tgt['seed'],CHECKPOINT=tgt['checkpoint'],FORMAL=tgt['formal_index'],PLAN_SHA=version(158)).items():
        eq('C1 '+key,literal(204,key)==value,True)
    eq('unissued live fields',all('"'+x+'"' in plain(204) for x in ('ROOT','REAL_H5','REAL_SHA')) and 'raise ImportError' in plain(204),True)
    code=literal(201,'ORIGINAL_CODE')
    roles={'ordinal_code':'cl807_forward.py','canonical_code':'storage.py','formal_reader':'ledger.py','index_builder':'index_mtr_ledger.py'}
    eq('C2 four versions',code=={k:basis['C2']['static_versions'][v] for k,v in roles.items()},True)
    eq('C2 independent normalized value in C81',basis['C2']['normalized_version_local'],None)
    eq('C5 registered count in C81',basis['C5']['registered_matches'],None)
    eq('five source interfaces',literal(201,'ROLES'),literal(203,'FN'))
    eq('identity chain',all(x in plain(201) for x in ("inputs['a1']","a1['identities_sha256']","req['identities_sha256']","asm['identities_sha256']")),True)
    eq('group join',all(x in plain(280) for x in ("groups[meta['window_id']]","key['recording_id']","key['anchor_us']","['scenario_id']","key['center_id']","r['center_objects_id']","r['group_name']")),True)
    return dict(target=tgt,code=code,total_source='C37/C2905 n_windows, formal index only',
                registered_count=None,ordinal_reference=None,active_release=None,authority=None)

def legacy():
    archive=plain(235).splitlines()
    gate=literal(275,'GATE')
    ext=json.loads(raw[277])['gate_release']
    eq('external installation',gate,ext['target'])
    marker=':'+gate.rsplit('/',1)[0]+':'
    for key in (279,281):
        eq('prior external path C'+str(key),any('export PYTHONPATH=' in r and marker in r for r in plain(key).splitlines()),True)
    links={}
    for seed,items in [('06',(17,22,169)),('07',(171,172,186))]:
        rows=[(m[2],m[1]) for x in archive if (m:=re.fullmatch(r'([0-9a-f]{64})  bundle_s'+seed+r'/candidate_01/(\S+)',x))]
        byname=dict(rows)
        eq('s'+seed+' manifest unique',len(byname),len(rows))
        eq('s'+seed+' standalone gate in manifest','cl149_gate.py' in byname,False)
        eq('s'+seed+' S03 input role','S03_INPUTS.json' in byname,True)
        for i in items:
            name=Path(PINS[str(i)][0]).name
            eq('s'+seed+' '+name,byname[name]==version(i),True)
        for i in items[:2]:
            eq('s'+seed+' gate import C'+str(i),'import cl149_gate as gate' in plain(i).splitlines(),True)
        eq('s'+seed+' registration reference',literal(items[2],'PLAN_SHA'),version(158))
        links[seed]=dict(members=len(rows),references=[version(i) for i in items],
                         gate_origin='external import, original release and exact deployment unverified')
    eq('old S03 administrative roles',all('795' in plain(234).splitlines()[n-1] for n in (27,29)),True)
    return dict(original_list=version(235),worker=version(281),reference=version(277),
                target=gate,seeds=links,verified_publisher=None,verified_installation=None)

if __name__=='__main__':
    _,own,plan,proof=sys.argv
    eq('self',sha(Path(__file__).read_bytes()),own)
    eq('plan',sha((HOME/'PLAN_LINKS.md').read_bytes()),plan)
    ticket=(HOME/'CLAIMS_PLAN_LINKS.txt').read_bytes()
    eq('ticket',sha(ticket),proof)
    eq('ticket binding','draft sha256 after fill: '+plan in ticket.decode('utf-8-sig').splitlines(),True)
    eq('ticket end',ticket.decode('utf-8-sig').splitlines()[-1],'RESULT: PASS')
    raw={}
    for k,(name,v) in PINS.items():
        raw[int(k)]=Path(name).read_bytes()
        eq('C'+k+' administrative pin',sha(raw[int(k)])==v,True)
    for i,j in ((257,258),(262,263),(255,256),(228,229)):
        admin(i,j)
    info=dict(deployment=receipt(),registration=registration(),development=formal())
    old=legacy()
    save('CONTACT_BINDING_08.json',info)
    save('GATE_SOURCE_0607.json',old)
    eq('self after',sha(Path(__file__).read_bytes()),own)
    print('STATIC CONTACT PASS')
