from pathlib import Path
def edit(name, pairs):
    p = Path(name); s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a[:80]); s = s.replace(a, b)
    p.write_bytes(s.encode('utf-8'))
edit('total_1225/make_fill.py', [("re.match(r'^host: .* free +(\\d+)G ', x)", "re.match(r'^.* free +(\\d+)G ', x)")])
edit('total_1225/build_scoring_r2.py', [("r'^host: .* free +%s '", "r'^.* free +%s '")])
edit('total_1225/DRAFT_WALK_r2.md', [('已用约 96% [N05]', '已用约 97% [N05]')])
H = Path('total_1225'); out = []
for p in sorted((H / 'watch_parts').glob('w*.txt')):
    out.append('# looks at 241 during the rehearsals, part ' + p.name); out += p.read_text(encoding='utf-8', errors='replace').splitlines()
(H / 'records/watch241.txt').write_bytes(('\n'.join(out) + '\n').encode('utf-8'))
print(len(out))
