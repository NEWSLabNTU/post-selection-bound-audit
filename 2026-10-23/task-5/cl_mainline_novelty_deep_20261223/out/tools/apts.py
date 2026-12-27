import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
import cards
for c in sorted([c for c in cards.load() if c['level']=='A'],key=lambda c:(str(c['id_'].get('year')),c['key'])):
    print('##',c['key'],'|',c['sub'],'\n  s',c['s'],'\n  p',c['p'])
