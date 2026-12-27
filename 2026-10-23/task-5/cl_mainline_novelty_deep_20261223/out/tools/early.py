import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
import cards,collections
cs=cards.load()
for l in 'AB':
    x=sorted([c for c in cs if c['level']==l],key=lambda c:(str(c['id_'].get('year','')),c['key']))
    print(l,len(x))
    for c in x[:26 if l=='B' else 50]: print('  ',c['id_'].get('year'),c['key'],c['id_']['author'],'|',c['id_']['title'][:80],'|',c['sub'],'|',c['field'][:22])
print(collections.Counter((c['level'],c['sub']) for c in cs).most_common(40))
