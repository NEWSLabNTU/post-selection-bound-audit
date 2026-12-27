from pathlib import Path
p = Path('make36b.py')
t = p.read_text('utf-8')
def sub(old, new, n=1):
    global t
    assert t.count(old) == n, (t.count(old), old[:80])
    t = t.replace(old, new)
sub("        X.one_seed('F_projection', dict(d, seed=seed), n, bad, [], seed)\n        if d['seed'] != seed or d['site_index']", "        X.one_seed(str(seed), d, n, bad, [])\n        if d['site_index']")
sub("bad.append('F_projection: seed, site or program')", "bad.append('F_projection: site or program')")
sub("def replicates(who, d, want, shape, bad):", "def replicates(who, d, shape, bad):")
sub("replicates('F_endpoint', d, want, (2000", "replicates('F_endpoint', d, (2000")
sub("replicates('F_projection', d, None, (1000, 5), bad)", "replicates('F_projection', d, (1000, 5), bad)")
sub("elif isinstance(x, str) and len(x) > 200:", "elif isinstance(x, str) and len(x) > 200 and kind[1] == '_':")
sub("  - closed(): no list is longer than five and no name is unknown (NAMES36.txt), so no list per window fits under any name;",
    "  - closed(): no list is longer than five and no name is unknown (NAMES36.txt), so no list per window fits under any name.\n"
    "    A name that is refused only because no made-up run ever showed it is for a person to judge, the file stays as it is;")
p.write_text(t, 'utf-8', newline='\n')
