from context4 import *
for stem in sys.argv[1:]:
    path,title,body=(R/'work'/(stem+'.in')).read_text('utf8').strip().split('\n',2)
    pre=('# CL1304 · '+title+' {AA00}\nTier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.\nAction: none\n\n'
          '科研（10） · {{NOW}} 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 {H91 H92 AA05}\n\n')
    used={}
    if stem in ['plan','plan2']:pre=pre.replace('Action: none','Action: push push_cl1304.py {TT07}')
    if stem=='plan2':pre=pre.replace('push_cl1304.py {TT07}','push_cl1304_r2.py {TT16}')
    def rep(m):
        return ''.join('['+used.setdefault(k,'C%03d'%(len(used)+1))+']' for k in m[1].split())
    text=re.sub(r'\{([A-Z]{1,2}\d\d(?: [A-Z]{1,2}\d\d)*)\}',rep,pre+body)
    claim=[];src=[('code','claim','path','sha256')]
    for key,n in used.items():
        p=identify(key)
        src.append((key,n,str(p),sha(p)))
        claim.append(n+(' | exec | T5' if (stem,key) in [('plan','TT07'),('plan2','TT16')] else ' | sha | T5')+'\\'+str(p.relative_to(T))+' | '+sha(p))
    out(path,text+'\n\n## 原件定位\n\n代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。\n\n'+'　'.join(k+' ['+n+']' for k,n in used.items())+'\n\n'+chr(96)*3+'claims\n'+'\n'.join(claim)+'\n'+chr(96)*3+'\n')
    tab('work/'+stem+'.refs',src)
    print(path,sha(R/path),len(used))
