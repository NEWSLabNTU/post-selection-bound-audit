# -*- coding: utf-8 -*-
"""pp.py KEY:a-b[:maxchars] ... : print line ranges of saved originals, for checking cards."""
import io,os,re,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
for a in sys.argv[1:]:
    p=a.split(':'); k=p[0]; s,e=map(int,p[1].split('-')); m=int(p[2]) if len(p)>2 else 1400
    t=io.open(os.path.join(R,'fulltext',k,'text.txt'),encoding='utf-8',errors='replace').read().replace('\0','').split('\n')
    pg=[x for x in t[:s] if x.startswith('[[PAGE')]
    print('--',k,s,e,pg[-1] if pg else ''); print(re.sub(r'\s+',' ',' '.join(t[s-1:e]))[:m])
