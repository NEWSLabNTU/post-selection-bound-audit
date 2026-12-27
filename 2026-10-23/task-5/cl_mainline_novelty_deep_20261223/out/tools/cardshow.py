import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
import cards
K={c['key']:c for c in cards.load()}
for k in sys.argv[1:]:
    c=K[k]; print('##',k,c['level'],c['sub'],c['id_']['title'],c['id_'].get('year'))
    for f in ('fz','i','o','s','p','r','d','D'):
        if c.get(f): print('  ',f+':',c[f])
