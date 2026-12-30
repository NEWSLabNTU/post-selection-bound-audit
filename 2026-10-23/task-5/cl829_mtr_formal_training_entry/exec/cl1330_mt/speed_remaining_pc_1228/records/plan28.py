from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)
def refs(k):
    v=(tc/(k+'.md')).read_text(encoding='utf-8-sig').splitlines()
    return {x.split(' | ')[0]:(root/x.split(' | ')[2][3:],x.split(' | ')[3]) for x in v if x.startswith('C') and ' | sha | T5' in x}
def admin(r,k):
    f,h=r[k];b=f.read_bytes();ck(k+' '+f.name,sha(b),h)
    return b.decode('utf-8-sig').splitlines()
def excerpts(tag,v,rx):
    say('ADMIN',tag)
    for i,l in enumerate(v,1):
        if l.startswith(chr(96)*3+'claims') or l.startswith(chr(96)*3+'access'):break
        if l and re.search(rx,l) and not re.search('private|sealed|^python |受限目录|^SUPERSEDED',l,re.I):say(tag,i,clean(l)[:670])
def clean(s):
    s=re.sub(r'(?i)[a-z0-9]{30,}', '[pin]',s)
    s=re.sub(r'(?i)(?:[a-z]:|T5)?[/\\][^ ，。；\]\)）\n]*?(?:private|restricted|sealed|custody_27|handoff02)[^ ，。；\]\)）\n]*','[protected]',s)
    s=re.sub(r'(?<!\w)[+-]?\d+\.\d+(?:[eE][-+]?\d+)?','[fraction]',s)
    return s
r=refs('DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228')
old=mt/'speed_custody_pc_1227'
p=refs('DISPATCH_MTR_SPEED_CUSTODIAN_20261227')

newname='DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228'
q=dict(p);q.update(r)
q.update({'C2750':(tc/(newname+'.md'),'1f1f215757416fd93fe4fd218ad98f032422c539a7b30c359fd311af0ba702b3'),
          'C2751':(tc/('CLAIMS_'+newname+'.txt'),'41db74348612c11857a41fa1321281c76a0a0213e231360b01ddc71b8d5cf2eb'),
          'C216':(root/'cl1329_keyan11/b2_1226/pc_fallback_folds_1226/fallback.py','409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046'),
          'C2752':(rec/'initial28.txt','ea2e09ae0c6caf5da4c63fc09b084e8f7f0f54acbd6e2da2f335a6cfd55f036d'),
          'C2753':(rec/'coverage28.txt','5ad0a032201eb85da518cdc183f6b212ac3b78004eaef8d5f980551455a1170b'),
          'C2754':(rec/'WHY_REMAINING_28.txt','1ca2e9f5d1d232f8b6c2a4c6114743f3224780f1ca827acd0dea2bb574f18ce7'),
          'C2755':(rec/'compose28.py','46273e40f4bf725855f18d4f187b228a07d68394460a1be0618548019b7b7b46'),
          'C2756':(rec/'compose28.txt','0c7093a5569e5bbd2f9253ebeda741262cad3b3e0dfd071a77d402db523cf0e6'),
          'C2757':(rec/'changes28.diff',sha((rec/'changes28.diff').read_bytes())),
          'C2758':(rec/'document28.py','42be6fd97cae783dac21841f0528b6b9afcced8f1e3f6c86bd257be0b1affa42'),
          'C2759':(mt/'pc_status_1228/records/receive_add28.txt','7a4fc1b462a5fb1a9f2030443c16dba8cb69d7f127e41ef020e2057be21ff405')})
names=['admin27.py','planted_admin.request','records/exit27.py','reduce_remaining28.py','route28.py','custody28.py','peer28.py','office28.py','records/lab28.py','records/worker28.py','records/verify_remaining28.py']
made=json.loads((rec/'build28.json').read_bytes())
ck('manifest',list(made),names)
ck('main test',made[names[-1]],'5ae8a7167d2df9b7beba70fe8b8a76af87be30a345b1487372fe28c519cc1ae3')
for i,n in enumerate(names):q['C'+str(2760+i)]=(home/n,made[n])

def write_doc(name,txt):
    lines=[]
    keys=sorted(set(re.findall(r'\[(C\d+)\]',txt)),key=lambda s:int(s[1:]))
    for k in keys:
        f,h=q[k];ck(k+' '+f.name,sha(f.read_bytes()),h)
        lines.append(' | '.join((k,'sha','T5\\'+str(f.relative_to(root)),h)))
    tag=chr(96)*3
    body=(txt.strip()+'\n\n'+tag+'claims\n'+'\n'.join(lines)+'\n'+tag+'\n').encode()
    doc=home/(name+'.md')
    with doc.open('xb') as g:g.write(body)
    ck('saved',sha(doc.read_bytes()),sha(body))
    ck('after',sha(src.read_bytes()),sys.argv[1])
    say('DRAFT',name,len(keys),sha(body))
write_doc('PLAN_REMAINING_28',"# MTR WOMD 余项接入独立本机验收计划 [C2750][C2751]\n\nTier 1 - 误认拒绝原因会使错批漏检。重复直接差会占用已耗用途。只验新本机候选，失败保留首证并停下 [C2750][C2709][C2703]。\nAction: none\n研究规范第 07 版。本机新目录，不使用原造数、真实票号、主表、标签或站端。旧目录、失败定稿及原证不动。正文及相邻回执通过后方可首跑本计划。文证工具沿原入口，运行记录在 records [C27][C2750][C2758]。\n\n## 第零步与差异 [C2759][C2752][C2753]\n新令与旁证、原单及其凭据和本单所列原件逐一核回。旧例的错误位置在管理端路径核验，尚未触发缺位置校验。本轮保留旧案失败。直接差在原趟已收，单颗两批只取速度所需列，正式补位仍用真供体门和选择列。未见与派发理由相抵的原证 [C2701][C2702][C2703][C2704][C2709][C2710][C2741][C2743][C2744][C2752][C2753]。\n先记原因，再由 compose28.py 从旧件另名生成，原行政请求和路径守卫逐字复用。完整差异在 changes28.diff。只核合成受托接口，既有算法的无变化项不复跑 [C2754][C2755][C2756][C2757][C2722][C2723][C2724][C2725][C2726][C2727][C2728][C2729][C2730][C706][C808]。\n\n## 三项性质及单改反例 [C2738][C2739][C2750]\n1. 受理身份、位置与原序，records/verify_remaining28.py SHA-256 5ae8a7167d2df9b7beba70fe8b8a76af87be30a345b1487372fe28c519cc1ae3。沿原单第十五行和原计划第一项。新造五颗五十窗按三个批次接入，两个交接目录独立核到每个末版。只删植入批产品位置应拒 missing-position，只把该位置改为另一已交目录应拒 ownership，各只取九件管理件，不取记录和来源。先核请求首命令、内嵌、换行、语法与摘要，不发出。独立接口例只改共用阶段名中的分隔符，规范单斜线应为 single-scope，双斜线应拒 stage，不抵前两项 [C2701][C2750][C2738][C2760][C2761][C2764][C2765][C2768][C2769][C2770]。\n2. 原批计算、去重与独立确认，records/verify_remaining28.py SHA-256 5ae8a7167d2df9b7beba70fe8b8a76af87be30a345b1487372fe28c519cc1ae3。沿原单第九至十六行、原计划第二项与新单第八行。父进程仍用原手算核两分组、两段及正式四差、同窗与逐折四项，旧直接差两支持以孤立手算另对。子进程观察直接差函数无调用、汇总无该行、单颗不选供体、正式按补位核原列。正例核主表原位，三次确认，取一清单、五十成员和十五末版，管理件三十三。仅换空白确认摘要应在 blank 的 confirmation 停，管理件十八，来源与记录五十七，正式身份和记录均未请求。逐件顺序、唯一性及绑定照旧 [C2750][C2701][C2738][C216][C505][C630][C640][C706][C2763][C2764][C2765][C2766][C2767][C2768][C2769][C2770]。\n3. 独占、撤回、资源与真实退出，records/verify_remaining28.py SHA-256 5ae8a7167d2df9b7beba70fe8b8a76af87be30a345b1487372fe28c519cc1ae3。沿原单第十七行和原计划第三项。新号只占一次，逐次核当前许可和扣承诺后的资源，正例须三次确认、真实退出为零且两流及元信息一致才收。重复占用应拒 already-claimed。只撤回许可应拒 revoked 且取件前停止。各预设业务拒例工作进程真退九。相同汇总与错误流只改真实返回为十一须拒 exit，原流与元信息保留且无采纳件。先缺位置、再错目录、空白错认、完整链与独占及非零、撤回，另核接口及手例。首次外层核验脚本应正常退出，失败即停报 [C2701][C2738][C2750][C2762][C2765][C2766][C2767][C2769][C2770]。\n\n## 前提与记录 [C2752][C2753][C2757]\n各行绑定所指管辖原文和本机程序。正式首份输出写入 records/verify_remaining28.txt。前后摘要、首次工作进程的证据、按本会话生成的命令及前提清单随交班。脚本内加载限定在原程序与本机造例。没有站端命令 [C2750][C2770][C2769][C2768][C2758]。")
