from base import *
def build(name):
    body=(E/'work'/(name+'.in')).read_text(encoding='utf-8-sig').strip()
    path,title,kind,body=body.split('\n',3)
    refs=[]
    def record(m):
        for k in m[1].split():
            if k not in refs:refs.append(k)
        return ''.join('[C%02d]'%(refs.index(k)+1) for k in m[1].split())
    title=('# CL1302 · '+title+' {G00}\nTier 3 - An incorrect decision could compromise the one permitted read. Hold execution and retain evidence.\nAction: none\n'+('Kind: '+kind+'\n' if kind!='-' else '')+
            '\n科研（10） · {{NOW}} 台北 · T5 / cl635_skills_release_active · v6 · research-core、research-analysis · 仅供审阅 {H91 H92}\n\n')
    body=re.sub(r'\{([A-Z]\d\d(?: [A-Z]\d\d)*)\}',record,title+body)
    notes=['## 来源与摘要','', '行号从 1 起，T5 是本机项目根。','']
    rows=[]; claims=[]
    for n,k in enumerate(refs,1):
        p=identify(k)
        cid='C%02d'%n
        rows.append((k,cid,str(p),sha(p)))
        claims.append(f"{cid} | sha | T5\\{p.relative_to(T)} | {sha(p)}")
    for q in ('X12','W14'):
        if q not in refs:continue
        for j,v in enumerate(doc(q)[1:],2):
            value=v.split('\t')[1]
            code='C'+('80' if q=='X12' else '90')+str(j)
            body=re.sub(r'(?<![0-9.])'+re.escape(value)+r'(?![0-9.])',lambda m:m[0]+'['+code+']',body)
            if '['+code+']' in body:
                claims.append(code+' | value | T5\\'+str(identify(q).relative_to(T))+f' | {j} | '+r'^[^\t]+\t([0-9.]+)\t'+' | '+value+' | exact | single')
    notes+=[' · '.join(k+' ['+c+']' for k,c,_,_ in rows),'',chr(96)*3+'claims',*claims,chr(96)*3,'']
    put(path,body+'\n\n'+'\n'.join(notes))
    table('work/'+name+'.refs',[('key','claim','path','sha256')]+rows)
    print(path,sha(E/path),len(refs))
for arg in sys.argv[1:]:build(arg)
