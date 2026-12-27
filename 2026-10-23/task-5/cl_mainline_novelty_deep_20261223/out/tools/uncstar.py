# -*- coding: utf-8 -*-
"""Print each uncarded paper that did report some comparison: ids, title and the finder's one line."""
import io,json,os,re,sys,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
import cards
R=cards.ROOT; m=json.load(io.open(os.path.join(R,'records','merged.json'),encoding='utf-8'))
o=subprocess.run([sys.executable,'-I',os.path.join(R,'tools','denoms.py'),'-l'],capture_output=True).stdout.decode('utf-8','replace')
ks=[l.split()[2] for l in o.splitlines() if l.startswith('C*')]
for k in ks:
    p=next((p for p in m['papers'].values() if k in p['keys']),None)
    if not p: print(k,'(extra)'); continue
    ol=[x.get('one_line') for x in p['opened_by']][:1]
    print('#',k,'|',p['ids'][:1],'|',p['title'][:110],'|',(p['opened_by'][0].get('first_author') or ''),p['opened_by'][0].get('year'),'|',ol)
