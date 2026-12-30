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
        if l and re.search(rx,l) and not re.search('private|sealed|^python |\u53d7\u9650\u76ee\u5f55|^SUPERSEDED',l,re.I):say(tag,i,clean(l)[:670])
def clean(s):
    s=re.sub(r'(?i)[a-z0-9]{30,}', '[pin]',s)
    s=re.sub('(?i)(?:[a-z]:|T5)?[/\\\\][^ \uff0c\u3002\uff1b\\]\\)\uff09\\n]*?(?:private|restricted|sealed|custody_27|handoff02)[^ \uff0c\u3002\uff1b\\]\\)\uff09\\n]*','[protected]',s)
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
write_doc('PLAN_REMAINING_28',
    '# MTR WOMD \u4f59\u9879\u63a5\u5165\u72ec\u7acb\u672c\u673a\u9a8c\u6536\u8ba1\u5212 [C2750][C2751]\n\nTier 1 - \u8bef\u8ba4\u62d2\u7edd\u539f\u56e0'
    '\u4f1a\u4f7f\u9519\u6279\u6f0f\u68c0\u3002\u91cd\u590d\u76f4\u63a5\u5dee\u4f1a\u5360\u7528\u5df2\u8017\u7528\u9014\u3002\u53ea\u9a8c\u65b0\u672c\u673a\u5019\u9009\uff0c\u5931\u8d25\u4fdd\u7559\u9996\u8bc1\u5e76\u505c\u4e0b [C2750][C2709][C2'
    '703]\u3002\nAction: none\n\u7814\u7a76\u89c4\u8303\u7b2c 07 \u7248\u3002\u672c\u673a\u65b0\u76ee\u5f55\uff0c\u4e0d\u4f7f\u7528\u539f\u9020\u6570\u3001\u771f\u5b9e\u7968\u53f7\u3001\u4e3b\u8868\u3001\u6807\u7b7e\u6216\u7ad9'
    '\u7aef\u3002\u65e7\u76ee\u5f55\u3001\u5931\u8d25\u5b9a\u7a3f\u53ca\u539f\u8bc1\u4e0d\u52a8\u3002\u6b63\u6587\u53ca\u76f8\u90bb\u56de\u6267\u901a\u8fc7\u540e\u65b9\u53ef\u9996\u8dd1\u672c\u8ba1\u5212\u3002\u6587\u8bc1\u5de5\u5177\u6cbf\u539f\u5165\u53e3\uff0c\u8fd0\u884c\u8bb0\u5f55\u5728 record'
    's [C27][C2750][C2758]\u3002\n\n## \u7b2c\u96f6\u6b65\u4e0e\u5dee\u5f02 [C2759][C2752][C2753]'
    '\n\u65b0\u4ee4\u4e0e\u65c1\u8bc1\u3001\u539f\u5355\u53ca\u5176\u51ed\u636e\u548c\u672c\u5355\u6240\u5217\u539f\u4ef6\u9010\u4e00\u6838\u56de\u3002\u65e7\u4f8b\u7684\u9519\u8bef\u4f4d\u7f6e\u5728\u7ba1\u7406\u7aef\u8def\u5f84\u6838\u9a8c\uff0c\u5c1a\u672a\u89e6\u53d1\u7f3a\u4f4d\u7f6e\u6821\u9a8c\u3002\u672c\u8f6e\u4fdd\u7559'
    '\u65e7\u6848\u5931\u8d25\u3002\u76f4\u63a5\u5dee\u5728\u539f\u8d9f\u5df2\u6536\uff0c\u5355\u9897\u4e24\u6279\u53ea\u53d6\u901f\u5ea6\u6240\u9700\u5217\uff0c\u6b63\u5f0f\u8865\u4f4d\u4ecd\u7528\u771f\u4f9b\u4f53\u95e8\u548c\u9009\u62e9\u5217\u3002\u672a\u89c1\u4e0e\u6d3e\u53d1\u7406\u7531\u76f8\u62b5\u7684\u539f\u8bc1 ['
    'C2701][C2702][C2703][C2704][C2709][C2710][C2741][C2743]'
    '[C2744][C2752][C2753]\u3002\n\u5148\u8bb0\u539f\u56e0\uff0c\u518d\u7531 compose28.py \u4ece\u65e7\u4ef6\u53e6\u540d\u751f\u6210\uff0c\u539f\u884c\u653f'
    '\u8bf7\u6c42\u548c\u8def\u5f84\u5b88\u536b\u9010\u5b57\u590d\u7528\u3002\u5b8c\u6574\u5dee\u5f02\u5728 changes28.diff\u3002\u53ea\u6838\u5408\u6210\u53d7\u6258\u63a5\u53e3\uff0c\u65e2\u6709\u7b97\u6cd5\u7684\u65e0\u53d8\u5316\u9879\u4e0d\u590d\u8dd1 '
    '[C2754][C2755][C2756][C2757][C2722][C2723][C2724][C2725'
    '][C2726][C2727][C2728][C2729][C2730][C706][C808]\u3002\n\n## \u4e09'
    '\u9879\u6027\u8d28\u53ca\u5355\u6539\u53cd\u4f8b [C2738][C2739][C2750]\n1. \u53d7\u7406\u8eab\u4efd\u3001\u4f4d\u7f6e\u4e0e\u539f\u5e8f\uff0crecords/ve'
    'rify_remaining28.py SHA-256 5ae8a7167d2df9b7beba70fe8b8'
    'a76af87be30a345b1487372fe28c519cc1ae3\u3002\u6cbf\u539f\u5355\u7b2c\u5341\u4e94\u884c\u548c\u539f\u8ba1\u5212\u7b2c\u4e00\u9879\u3002\u65b0\u9020'
    '\u4e94\u9897\u4e94\u5341\u7a97\u6309\u4e09\u4e2a\u6279\u6b21\u63a5\u5165\uff0c\u4e24\u4e2a\u4ea4\u63a5\u76ee\u5f55\u72ec\u7acb\u6838\u5230\u6bcf\u4e2a\u672b\u7248\u3002\u53ea\u5220\u690d\u5165\u6279\u4ea7\u54c1\u4f4d\u7f6e\u5e94\u62d2 missing-positio'
    'n\uff0c\u53ea\u628a\u8be5\u4f4d\u7f6e\u6539\u4e3a\u53e6\u4e00\u5df2\u4ea4\u76ee\u5f55\u5e94\u62d2 ownership\uff0c\u5404\u53ea\u53d6\u4e5d\u4ef6\u7ba1\u7406\u4ef6\uff0c\u4e0d\u53d6\u8bb0\u5f55\u548c\u6765\u6e90\u3002\u5148\u6838\u8bf7\u6c42\u9996\u547d\u4ee4\u3001\u5185\u5d4c'
    '\u3001\u6362\u884c\u3001\u8bed\u6cd5\u4e0e\u6458\u8981\uff0c\u4e0d\u53d1\u51fa\u3002\u72ec\u7acb\u63a5\u53e3\u4f8b\u53ea\u6539\u5171\u7528\u9636\u6bb5\u540d\u4e2d\u7684\u5206\u9694\u7b26\uff0c\u89c4\u8303\u5355\u659c\u7ebf\u5e94\u4e3a single-scope\uff0c\u53cc\u659c'
    '\u7ebf\u5e94\u62d2 stage\uff0c\u4e0d\u62b5\u524d\u4e24\u9879 [C2701][C2750][C2738][C2760][C2761][C27'
    '64][C2765][C2768][C2769][C2770]\u3002\n2. \u539f\u6279\u8ba1\u7b97\u3001\u53bb\u91cd\u4e0e\u72ec\u7acb\u786e\u8ba4\uff0crecord'
    's/verify_remaining28.py SHA-256 5ae8a7167d2df9b7beba70f'
    'e8b8a76af87be30a345b1487372fe28c519cc1ae3\u3002\u6cbf\u539f\u5355\u7b2c\u4e5d\u81f3\u5341\u516d\u884c\u3001\u539f\u8ba1\u5212'
    '\u7b2c\u4e8c\u9879\u4e0e\u65b0\u5355\u7b2c\u516b\u884c\u3002\u7236\u8fdb\u7a0b\u4ecd\u7528\u539f\u624b\u7b97\u6838\u4e24\u5206\u7ec4\u3001\u4e24\u6bb5\u53ca\u6b63\u5f0f\u56db\u5dee\u3001\u540c\u7a97\u4e0e\u9010\u6298\u56db\u9879\uff0c\u65e7\u76f4\u63a5\u5dee\u4e24\u652f\u6301\u4ee5\u5b64\u7acb\u624b\u7b97\u53e6\u5bf9\u3002\u5b50'
    '\u8fdb\u7a0b\u89c2\u5bdf\u76f4\u63a5\u5dee\u51fd\u6570\u65e0\u8c03\u7528\u3001\u6c47\u603b\u65e0\u8be5\u884c\u3001\u5355\u9897\u4e0d\u9009\u4f9b\u4f53\u3001\u6b63\u5f0f\u6309\u8865\u4f4d\u6838\u539f\u5217\u3002\u6b63\u4f8b\u6838\u4e3b\u8868\u539f\u4f4d\uff0c\u4e09\u6b21\u786e\u8ba4\uff0c\u53d6\u4e00\u6e05\u5355\u3001\u4e94\u5341'
    '\u6210\u5458\u548c\u5341\u4e94\u672b\u7248\uff0c\u7ba1\u7406\u4ef6\u4e09\u5341\u4e09\u3002\u4ec5\u6362\u7a7a\u767d\u786e\u8ba4\u6458\u8981\u5e94\u5728 blank \u7684 confirmation \u505c\uff0c\u7ba1\u7406\u4ef6\u5341\u516b\uff0c'
    '\u6765\u6e90\u4e0e\u8bb0\u5f55\u4e94\u5341\u4e03\uff0c\u6b63\u5f0f\u8eab\u4efd\u548c\u8bb0\u5f55\u5747\u672a\u8bf7\u6c42\u3002\u9010\u4ef6\u987a\u5e8f\u3001\u552f\u4e00\u6027\u53ca\u7ed1\u5b9a\u7167\u65e7 [C2750][C2701][C2738'
    '][C216][C505][C630][C640][C706][C2763][C2764][C2765][C2'
    '766][C2767][C2768][C2769][C2770]\u3002\n3. \u72ec\u5360\u3001\u64a4\u56de\u3001\u8d44\u6e90\u4e0e\u771f\u5b9e\u9000\u51fa\uff0creco'
    'rds/verify_remaining28.py SHA-256 5ae8a7167d2df9b7beba7'
    '0fe8b8a76af87be30a345b1487372fe28c519cc1ae3\u3002\u6cbf\u539f\u5355\u7b2c\u5341\u4e03\u884c\u548c\u539f\u8ba1\u5212'
    '\u7b2c\u4e09\u9879\u3002\u65b0\u53f7\u53ea\u5360\u4e00\u6b21\uff0c\u9010\u6b21\u6838\u5f53\u524d\u8bb8\u53ef\u548c\u6263\u627f\u8bfa\u540e\u7684\u8d44\u6e90\uff0c\u6b63\u4f8b\u987b\u4e09\u6b21\u786e\u8ba4\u3001\u771f\u5b9e\u9000\u51fa\u4e3a\u96f6\u4e14\u4e24\u6d41\u53ca\u5143\u4fe1\u606f\u4e00\u81f4\u624d\u6536\u3002\u91cd\u590d'
    '\u5360\u7528\u5e94\u62d2 already-claimed\u3002\u53ea\u64a4\u56de\u8bb8\u53ef\u5e94\u62d2 revoked \u4e14\u53d6\u4ef6\u524d\u505c\u6b62\u3002\u5404\u9884\u8bbe\u4e1a\u52a1\u62d2\u4f8b\u5de5\u4f5c\u8fdb\u7a0b'
    '\u771f\u9000\u4e5d\u3002\u76f8\u540c\u6c47\u603b\u4e0e\u9519\u8bef\u6d41\u53ea\u6539\u771f\u5b9e\u8fd4\u56de\u4e3a\u5341\u4e00\u987b\u62d2 exit\uff0c\u539f\u6d41\u4e0e\u5143\u4fe1\u606f\u4fdd\u7559\u4e14\u65e0\u91c7\u7eb3\u4ef6\u3002\u5148\u7f3a\u4f4d\u7f6e\u3001\u518d\u9519\u76ee\u5f55\u3001\u7a7a\u767d'
    '\u9519\u8ba4\u3001\u5b8c\u6574\u94fe\u4e0e\u72ec\u5360\u53ca\u975e\u96f6\u3001\u64a4\u56de\uff0c\u53e6\u6838\u63a5\u53e3\u53ca\u624b\u4f8b\u3002\u9996\u6b21\u5916\u5c42\u6838\u9a8c\u811a\u672c\u5e94\u6b63\u5e38\u9000\u51fa\uff0c\u5931\u8d25\u5373\u505c\u62a5 [C2701][C27'
    '38][C2750][C2762][C2765][C2766][C2767][C2769][C2770]\u3002\n\n'
    '## \u524d\u63d0\u4e0e\u8bb0\u5f55 [C2752][C2753][C2757]\n\u5404\u884c\u7ed1\u5b9a\u6240\u6307\u7ba1\u8f96\u539f\u6587\u548c\u672c\u673a\u7a0b\u5e8f\u3002\u6b63\u5f0f\u9996\u4efd\u8f93\u51fa\u5199\u5165'
    ' records/verify_remaining28.txt\u3002\u524d\u540e\u6458\u8981\u3001\u9996\u6b21\u5de5\u4f5c\u8fdb\u7a0b\u7684\u8bc1\u636e\u3001\u6309\u672c\u4f1a\u8bdd\u751f\u6210\u7684\u547d'
    '\u4ee4\u53ca\u524d\u63d0\u6e05\u5355\u968f\u4ea4\u73ed\u3002\u811a\u672c\u5185\u52a0\u8f7d\u9650\u5b9a\u5728\u539f\u7a0b\u5e8f\u4e0e\u672c\u673a\u9020\u4f8b\u3002\u6ca1\u6709\u7ad9\u7aef\u547d\u4ee4 [C2750][C2770][C2769]'
    '[C2768][C2758]\u3002'
)
