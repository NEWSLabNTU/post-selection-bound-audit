from pathlib import Path
root=Path(__file__).resolve().parents[1]
for name,terms in [('cl1315_wf_first/site_calls.py',('match_prenative_projection','t.seals','z[','t.order==')),('cl1315_wf_cursor/origin.py',('match_prenative_projection','b[')),('cl1315_wf_cursor/records/static.txt',('caller arity','ValueError:'))]:
    for i,s in enumerate((root/name).read_text(encoding='utf8').splitlines(),1):
        if any(x in s for x in terms):print(name,i,s)
