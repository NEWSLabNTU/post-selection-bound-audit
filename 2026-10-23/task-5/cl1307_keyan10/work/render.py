from context7 import *
for stem in sys.argv[1:]:
    path,title,body=(R/'work'/(stem+'.in')).read_text('utf8').strip().split('\n',2)
    pre=('# CL1307 · '+title+' {ZX00}\nTier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.\nAction: none\n\n'
          '科研（10） · {{NOW}} 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 原端回执与执行准备 {H91 H92 ZX00}\n\n')
    used={}
    def rep(m):
        return ''.join('['+used.setdefault(k,'C%03d'%(len(used)+1))+']' for k in m[1].split())
    text=re.sub(r'\{([A-Z]{1,2}\d\d(?: [A-Z]{1,2}\d\d)*)\}',rep,pre+body)
    claim=[];src=[('code','claim','path','sha256')]
    for key,n in used.items():
        p=identify(key)
        src.append((key,n,str(p),sha(p)))
        claim.append(n+' | sha | T5'+'\\'+str(p.relative_to(T))+' | '+sha(p))
    out(path,text+'\n\n## 原件定位\n\n代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，授权范围与实际执行分别列示。\n\n'+'　'.join(k+' ['+n+']' for k,n in used.items())+'\n\n'+chr(96)*3+'claims\n'+'\n'.join(claim)+'\n'+chr(96)*3+'\n')
    tab('work/'+stem+'.refs',src)
    print(path,sha(R/path),len(used))