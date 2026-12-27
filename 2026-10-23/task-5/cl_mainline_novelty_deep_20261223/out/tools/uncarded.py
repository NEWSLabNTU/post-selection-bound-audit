"""Candidates of level A-D in merged data that have no card (match by key or by title)."""
import io,json,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
import cards
n=lambda s: re.sub(r'[^a-z0-9]','',(s or '').lower())[:50]
cs=cards.load(); ks={c['key'] for c in cs}; ts={n(c['id_'].get('title')) for c in cs}
m=json.load(io.open(os.path.join(cards.ROOT,'records','merged.json'),encoding='utf-8'))
for p in m['papers'].values():
    lv=sorted({c['level'] for c in p['cands']} or {o['level'] for o in p['opened_by']})
    if lv[0] in 'ABCD' and lv[0]!='none' and not (set(p['keys'])&ks) and n(p['title']) not in ts:
        o=(p['opened_by'] or [{}])[0]
        print(lv,p['keys'][0],'|',p['title'][:80],'|',o.get('year'),'| s',o.get('scope'),'|',(o.get('one_line') or '')[:150])
