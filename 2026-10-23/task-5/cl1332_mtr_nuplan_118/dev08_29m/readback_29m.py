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
 "C5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "C5521": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt",
  "facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69"
 ],
 "C5525": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "C7126": [
  "cl1346_mtr_nuplan08_release_20261225/RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md",
  "eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616"
 ],
 "C7122": [
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/check_signed.py",
  "241fd8bd2b08ce1d443f0ebf0435f134417591f92f4ba5e349e8063d84c2fc28"
 ],
 "C7124": [
  "cl1332_mtr_nuplan_118/exec/dispositions/sign/fill_signatures.py",
  "4b7fa869250958343acc70f6176a6745ecea713a4752555b8eb7a6bd1e136327"
 ],
 "C7137": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/packing_gate.py",
  "9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"
 ],
 "C7138": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/order_gate.py",
  "1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"
 ],
 "C7154": [
  "cl1332_mtr_nuplan_118/dev08_29m/build_29m.py",
  "cde3ebb7a260c1ab98510ecb43516a455c444a7520c8cb0df5e9de44b609c39d"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/readback_29m.txt').open('x',encoding='utf-8') as out:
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
    from copy import deepcopy
    # Input is exclusively PC bytes. No site references in the documents are followed.
    raw('C7154')
    for k in ('C7122','C7124','C7137','C7138'):raw(k)
    src=raw('C5520').splitlines()
    auth=raw('C5525').decode('utf-8-sig').splitlines()
    eq('answer id',auth[0],'01a2c00b-51ca-7ee0-b2f2-34631334c63d')
    eq('answer target',auth[6],sha(raw('C5520')))
    eq('signed scope',auth[1:3],['MTR nuPlan 08 的两句处置我签，原文见下面这份的第三节。','签这两句不批读标签，08 的判定和评分仍各自报我。'])
    seed=int(re.search(r'08（种子 (\d+)）',lines('C7126')[0]).group(1))
    eq('seed',seed,20261008)
    section=src[30:47]
    eq('section header',section[0].decode(),'## 三　请负责人签的两句')
    quotes={i:z[2:] for i,z in enumerate(section,31) if z.startswith(b'> ')}
    eq('paragraphs',list(quotes),[37,41])
    def checked_bytes(name,h):
        b=(W/name).read_bytes()
        eq(name,sha(b),h)
        return b
    rb=checked_bytes('RECORD_DEV08_29M.txt',sys.argv[4])
    ob=checked_bytes('ORDER_08.in.json',sys.argv[5])
    pb=checked_bytes('PACKING_08.in.json',sys.argv[6])
    def ref(k):return {'sha256':pins[k][1],'path':pins[k][0]}
    basis={'words':ref('C5525'),'judgement':ref('C5520'),
           'record':{'sha256':sha(rb),'path':(W/'RECORD_DEV08_29M.txt').relative_to(T).as_posix()}}
    def no_shadow(pairs):
        if len(dict(pairs))!=len(pairs):raise ValueError('duplicate key')
        return dict(pairs)
    def frame_ok(b):
        try:
            a=json.loads(b,object_pairs_hook=no_shadow)
        except (ValueError,UnicodeError):
            return False
        return (json.dumps(a,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()==b
    def validate(record,pair):
        rows=record.splitlines()
        expected=['MTR nuPlan 开发 08 | 20261008 | 两句签字原文摘录 | 本机备审','原答 '+auth[0],auth[1],auth[2],
                  'words '+pins['C5525'][1],'judgement '+pins['C5520'][1],'第二份回执 '+pins['C5521'][1],
                  '| # | 判断件里的位置 | 签的话 | 出处 |','|---|---|---|---|']
        if len(rows)!=11 or rows[:9]!=[x.encode() for x in expected]:return 'record'
        if set(pair)!={'ORDER','PACKING'}:return 'pairs'
        for index,(label,k,j,topic) in enumerate((('句一','ORDER',37,'打乱次序超线'),('句二','PACKING',41,'装批差异')),9):
            row=rows[index].split(b'|')
            if len(row)!=6 or row[0] or row[-1] or row[1]!=(' '+label+' ').encode():return 'number'
            if row[2]!=(' 第三节，'+topic+'（08） ').encode() or row[4]!=(' C5520 L%d '%j).encode():return 'position'
            if row[3]!=b' '+quotes[j]+b' ':return 'verbatim'
            if not src[j-3].startswith(('**'+label+'，'+topic+'（08）**').encode()):return 'heading'
            q=pair[k]
            node=k+'_RULING'
            person=k+'_OWNER'
            if set(q)!={'state','seed','number','split','owner_message','sentence','section','line','receipt','authority',node,person}:return 'keys'
            if type(q['seed'])!=int or q['seed']!=seed or q['number']!='08' or q['split']!='dev':return 'seed'
            if q['owner_message']!=auth[0] or q['receipt']!=ref('C5521'):return 'answer'
            if type(q['section'])!=int or type(q['line'])!=int or (q['sentence'],q['section'],q['line'])!=(label,3,j):return 'which'
            if q['state']!='PC_ONLY_INCOMPLETE' or q['authority']!={'minimum_usability_gate':None,'scoring':None}:return 'permission'
            field='comparison' if k=='PACKING' else 'decision'
            parent='packing_sha256' if k=='PACKING' else 'b10_sha256'
            for key in (person,node):
                doc=q[key]
                if doc.get('signed')!=basis:return 'references'
                if doc.get('owner')!='负责人' or doc.get(field)!='include':return 'disposition'
                nulls={parent}
                if key==person:nulls.add('investigation_sha256')
                else:
                    nulls.update(['reviewer','owner_disposition','investigation'])
                    if k=='PACKING':nulls.update(['formal_sha256','certificate_sha256','differences_sha256'])
                if {a for a,v in doc.items() if v is None}!=nulls:return 'incomplete'
                fields={field,'owner','signed'}|nulls
                if key==node:
                    fields.update(['rationale','schema'])
                    if doc.get('schema')!=('cl788-packing-disposition-v1' if k=='PACKING' else 'cl1332-order-disposition-v1'):return 'schema'
                    if doc.get('rationale')!=quotes[j].decode('utf8'):return 'rationale'
                if set(doc)!=fields:return 'fields'
        if sha(record)!=basis['record']['sha256']:return 'record bytes'
        return 'verified'
    eq('canonical order bytes',frame_ok(ob),True)
    eq('canonical packing bytes',frame_ok(pb),True)
    real={'ORDER':json.loads(ob),'PACKING':json.loads(pb)}
    eq('positive full readback',validate(rb,real),'verified')
    for idx,(line,k) in enumerate([(37,'ORDER'),(41,'PACKING')],9):
        row=rb.splitlines()[idx].split(b'|')[3][1:-1]
        decoded=real[k][k+'_RULING']['rationale'].encode()
        eq('exact record body L%d'%line,row,quotes[line])
        eq('exact rationale L%d'%line,decoded,quotes[line])
        eq('body sha256 L%d'%line,sha(decoded),sha(quotes[line]))
    # Every negative starts afresh. Mutations are confined to memory.
    count=0
    def case(path,value,reason):
        q=deepcopy(real)
        t=q
        for f in path[:-1]:t=t[f]
        t[path[-1]]=value
        eq('negative '+'/'.join(path),validate(rb,q),reason)
    for kind in ('ORDER','PACKING'):
        a,b=kind+'_OWNER',kind+'_RULING'
        for path,value,reason in [
            (['seed'],20261006,'seed'),(['number'],'07','seed'),(['split'],'test','seed'),
            (['sentence'],'句三','which'),(['section'],4,'which'),(['line'],38,'which'),
            (['owner_message'],'test','answer'),(['receipt','sha256'],'f'*64,'answer'),
            (['authority','minimum_usability_gate'],True,'permission'),(['authority','scoring'],True,'permission'),
            (['state'],'issued','permission'),([a,'owner'],'trial','disposition'),
            ([a,'decision' if kind=='ORDER' else 'comparison'],'exclude','disposition'),
            ([b,'rationale'],real[kind][b]['rationale'].replace('悉','道',1),'rationale'),
            ([b,'schema'],'other','schema'),([b,'reviewer'],'trial','incomplete'),
            ([b,'owner_disposition'],{},'incomplete'),([a,'investigation_sha256'],'0'*64,'incomplete'),
            ([a,'signed','record','sha256'],'0'*64,'references'),([b,'signed','words','path'],'other','references'),
            ([b,'signed','judgement','sha256'],'1'*64,'references'),([b,'constructed'],True,'fields')]:
            case([kind]+path,value,reason)
            count+=1
    for line in (37,41):
        altered=rb.replace(quotes[line],quotes[line].replace('悉'.encode(),'道'.encode(),1),1)
        eq('negative record character L%d'%line,validate(altered,real),'verbatim')
        count+=1
    eq('negative table number',validate(rb.replace('| 句一 |'.encode(),'| 句二 |'.encode(),1),real),'number')
    eq('negative shadow key',frame_ok(ob[:1]+b'"seed":20261008,'+ob[1:]),False)
    eq('negative count',count+2,48)
    for name,h in zip(['RECORD_DEV08_29M.txt','ORDER_08.in.json','PACKING_08.in.json'],sys.argv[4:7]):checked_bytes(name,h)
    for k in ('C5520','C5521','C5525','C7154'):raw(k)
    me()
    log('RESULT: PASS')
print('Verbatim readback, bindings and 48 negative cases. No gate or scoring invoked.')
