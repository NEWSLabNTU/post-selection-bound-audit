"""For cards whose 'frozen' field has no location, print the sentences of the saved text that speak of freezing."""
import io,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
import cards,locate
PAT=[r'\bfrozen\b',r'\bfreez\w*',r'black-?box',r'parameters? (?:are|is|remain\w*|kept|stay\w*) (?:kept )?(?:fixed|unchanged)',r'(?:kept|keep\w*|held|remain\w*|hold\w*|is|are) (?:the \w+ |all \w+ )?fixed',r'without (?:any )?(?:re-?train|fine-?tun|training|updat|modify)\w*',r'(?:re-?train|trained|train|fine-?tun)\w* (?:from scratch|end-to-end|jointly|separately|on)',r'pre-?trained']
NEG=re.compile(r'references|et al\.,? 20\d\d\)$',re.I)
want=sys.argv[1:]
for c in cards.load():
    k=c['key']; x=locate.fix(c)
    if want and k not in want: continue
    if not want and (locate.HAS.search(x['fz']) or '原文未明说' in x['fz']): continue
    p=os.path.join(cards.ROOT,'fulltext',k,'text.txt')
    if not os.path.exists(p): p=os.path.join(cards.ROOT,'fulltext',k,'page.txt')
    if not os.path.exists(p): print('@@',k,'NO TEXT'); continue
    L=io.open(p,encoding='utf-8',errors='replace',newline='\n').read().split('\n')
    end=next((i for i,l in enumerate(L) if re.fullmatch(r'\s*(references|bibliography)\s*',l,re.I) and i>len(L)*0.3),len(L))
    hits=[]
    for r,pt in enumerate(PAT):
        for i,l in enumerate(L[:end]):
            if re.search(pt,l,re.I) and len(hits)<40: hits.append((r,i))
    hits.sort(); seen=[]; print('@@',k,'|',c['fz'][:60])
    for r,i in hits:
        if any(abs(i-j)<4 for j in seen): continue
        seen.append(i); w=' '.join(' '.join(L[max(0,i-1):i+2]).split())
        print('  %d p%s: %s'%(i+1,locate.page(k,i+1),w[:210]))
        if len(seen)>=2: break
