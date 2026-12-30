"""Dev 08 29M item 2. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C7100": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_08_HELDOUT_29M.md",
  "7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff"
 ],
 "C7101": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt",
  "e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe"
 ],
 "C7102": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/step0_29m.py",
  "c97d1d7a10ac3c5751979911c39de8bff7b7b11456c2efd34cf6abdb1de9fd81"
 ],
 "C7103": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/step0_29m.txt",
  "14a4999d53fdde3670a0d18e97d826a161cf8f7b98b5e2fc459bf28574e9ad32"
 ],
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C4622": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "C5521": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt",
  "facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69"
 ],
 "C5523": [
  "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md",
  "2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7"
 ],
 "C5525": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "C7121": [
  "cl1332_mtr_nuplan_118/exec/site241/remote/d13_sign_real.sh",
  "0cd8cefedce1c9765436c7dbfdfae28fd2e1fb28e89b7d062bbd25c82eaab940"
 ],
 "C7122": [
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/check_signed.py",
  "241fd8bd2b08ce1d443f0ebf0435f134417591f92f4ba5e349e8063d84c2fc28"
 ],
 "C7123": [
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/ACCEPTANCE_PLAN_SIGN_REAL.md",
  "de13e464e68985d304cbbc7d63686baa1053e9065098ee9932094e0f49afeeb9"
 ],
 "C7134": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "C7136": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "C7137": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/packing_gate.py",
  "9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"
 ],
 "C7124": [
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/fill_signatures.py",
  "4b7fa869250958343acc70f6176a6745ecea713a4752555b8eb7a6bd1e136327"
 ],
 "C7125": [
  "cl_mainline_mtr_nuplan_sign_20261226/SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md",
  "3b88f802f785bb6cf7144222ccbca9efd1f50b5551a7c5f5f4372e3eb6650775"
 ],
 "C7126": [
  "cl1346_mtr_nuplan08_release_20261225/RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md",
  "eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616"
 ],
 "C7138": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/order_gate.py",
  "1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"
 ],
 "C7135": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "C5043": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "C7104": [
  "cl1332_mtr_nuplan_118/dev08_29m/basis_29m.py",
  "c369a4f0aecb5f2f7acee42945a4b96d1ab2d16686a389975bbb782c3e6490ce"
 ],
 "C7105": [
  "cl1332_mtr_nuplan_118/dev08_29m/records/FIRST_BASIS_29M.txt",
  "9a4263e4bf89ef7a0acb9e7fb25e18c148ca61203e2b630dabe324344f617b74"
 ],
 "C7106": [
  "cl1332_mtr_nuplan_118/dev08_29m/diag_29m_path.py",
  "a2e0edeee3b47d6765e2f9434debb2c7e6f1c78df01fdb06013100251da52853"
 ],
 "C7107": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/diag_29m_path.txt",
  "18cd4f94e9923ad52af9fa8b32853940227689056924769c88abe6881521449d"
 ],
 "C7108": [
  "cl1332_mtr_nuplan_118/dev08_29m/records/DIFF_BASIS_29M.txt",
  "65bf8ae4a0071976e9176a112e5dc8a0d408ccec3e7d967d590a15f07dc414ef"
 ],
 "C7109": [
  "cl1332_mtr_nuplan_118/dev08_29m/basis_29m_r2.py",
  "2d29e9534da701632a3663d2b7d73886acb301c04ad35b5928e8e9de1a9c922f"
 ],
 "C7110": [
  "cl1332_mtr_nuplan_118/dev08_29m/records/basis_29m_r2.txt",
  "16164871046430e71f3ce878dc37a09f479e1db6af9e6d20d392b03c752402a1"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/build_29m.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    for k,n,h in (('C7160','PLAN_29M.md',sys.argv[2]),('C7161','CLAIMS_PLAN_29M.txt',sys.argv[3])):
        pins[k]=[str((W/n).relative_to(T)),h]
    pair('C7160','C7161')
    pair('C7100','C7101')
    pair('C5520','C5521')
    # Static templates and administrative records only. Never resolve a data reference.
    for k in pins:
        if k not in ('C7100','C7101','C5520','C5521','C7160','C7161'):raw(k)
    word=lines('C5525')
    decision=lines('C5520')
    eq('original owner answer',word[:3],['01a2c00b-51ca-7ee0-b2f2-34631334c63d',
        'MTR nuPlan 08 的两句处置我签，原文见下面这份的第三节。','签这两句不批读标签，08 的判定和评分仍各自报我。'])
    eq('source path and sha',word[5:7],[str(T/pins['C5520'][0]),pins['C5520'][1]])
    eq('registered seed',lines('C7126')[0].split('（种子 ')[1].split('）')[0],'20261008')
    eq('section',decision[30],'## 三　请负责人签的两句')
    eq('quoted rows',[i for i,x in enumerate(decision,1) if x.startswith('> ')],[37,41])
    eq('record header',lines('C7125')[16:18],['| # | 判断件里的位置 | 签的话 | 出处 |','|---|---|---|---|'])
    eq('legacy words predicate in this answer','句一，句二我签' in '\n'.join(word),False)
    def put(name,b):
        with (W/name).open('xb') as target:target.write(b)
        eq('saved '+name,sha((W/name).read_bytes()),sha(b))
        return {'path':(W/name).relative_to(T).as_posix(),'sha256':sha(b)}
    def ref(k):
        return dict(zip(['path','sha256'],pins[k]))
    common={'words':ref('C5525'),'judgement':ref('C5520')}
    table=['MTR nuPlan 开发 08 | 20261008 | 两句签字原文摘录 | 本机备审',
           '原答 '+word[0],word[1],word[2],
           'words '+pins['C5525'][1],'judgement '+pins['C5520'][1],
           '第二份回执 '+pins['C5521'][1],*lines('C7125')[16:18]]
    entries=[]
    for name,kind,field,topic,num in [('句一','ORDER','decision','打乱次序超线',37),
                                      ('句二','PACKING','comparison','装批差异',41)]:
        eq('heading '+name,decision[num-3],'**'+name+'，'+topic+'（08）** [N01]：')
        text=decision[num-1][2:]
        eq('subject '+name,(text.startswith('MTR nuPlan 08 '),'|' in text),(True,False))
        table.append('| '+name+' | 第三节，'+topic+'（08） | '+text+' | C5520 L'+str(num)+' |')
        entries.append((name,kind,field,num,text))
    common['record']=put('RECORD_DEV08_29M.txt',('\n'.join(table)+'\n').encode())
    for name,kind,field,num,text in entries:
        basic={'owner':'负责人',field:'include','signed':common}
        parent={'b10_sha256':None} if kind=='ORDER' else {'packing_sha256':None}
        owner=dict(basic,**parent,investigation_sha256=None)
        ruling=dict(basic,**parent,reviewer=None,rationale=text,investigation=None,owner_disposition=None)
        if kind=='ORDER':
            ruling.update(schema='cl1332-order-disposition-v1')
        else:
            ruling.update(schema='cl788-packing-disposition-v1',formal_sha256=None,certificate_sha256=None,differences_sha256=None)
        envelope={'state':'PC_ONLY_INCOMPLETE','seed':20261008,'split':'dev','number':'08',
                  'owner_message':word[0],'sentence':name,'line':num,'section':3,
                  'receipt':ref('C5521'),'authority':{'minimum_usability_gate':None,'scoring':None},
                  kind+'_OWNER':owner,kind+'_RULING':ruling}
        put(kind+'_08.in.json',(json.dumps(envelope,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode())
        log('source',num,'body bytes',len(text.encode()),'sha256',sha(text.encode()))
    for k in ('C5520','C5521','C5525','C7126'):raw(k)
    me()
    log('RESULT: PASS')
print('PC binding record and two incomplete pairs only.')
