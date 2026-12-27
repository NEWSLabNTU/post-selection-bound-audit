# -*- coding: utf-8 -*-
"""For every card, look up each decimal number of the result field in the saved original; list the ones not found as typed."""
import io,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
import cards
R=cards.ROOT; tot=miss=0; L=[]
for c in cards.load():
    t=''
    for f in('text.txt','page.txt','html.txt'):
        p=os.path.join(R,'fulltext',c['key'],f)
        if os.path.exists(p): t+=io.open(p,encoding='utf-8',errors='replace').read().replace('\0','').replace('−','-').replace('·','.')
    t2=re.sub(r'\s+','',t); m=[]
    for x in dict.fromkeys(re.findall(r'(?<![\d.])\d*\.\d+(?![\d.])',c['r'])):
        tot+=1; y=x.lstrip('0')
        if not (x in t or x in t2 or y in t or y.replace('.',',') in t): m.append(x); miss+=1
    if m: L.append((c['level'],c['key'],m))
print('numbers',tot,'not found as typed',miss,'cards',len(L))
for l in sorted(L,key=lambda l:(l[0],-len(l[2]))): print(l[0],l[1],' '.join(l[2]))
