import sys,os,re
sys.stdout.reconfigure(encoding="utf-8")
root=sys.argv[1]
for a in sys.argv[2:]:
    k,ls=a.split(':'); t=open(os.path.join(root,k,'text.txt'),encoding='utf-8',errors='replace').read().split('\n')
    out=[]
    for l in ls.split(','):
        n=int(l); p='?'
        for i in range(min(n,len(t))-1,-1,-1):
            m=re.match(r'\[\[PAGE (\d+)\]\]',t[i])
            if m: p=m.group(1); break
        out.append(f'{l}=p{p}<{t[n-1][:60]}>')
    print(k,' ; '.join(out))
