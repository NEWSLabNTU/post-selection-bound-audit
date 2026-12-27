from pathlib import Path
D=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive')
def ch(n,*pairs):
    p=D/n; t=p.read_text('utf-8')
    for a,b in pairs:
        assert t.count(a)==1,(n,t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n')
ch('template_delete.py',
("KEPT = r'@KEPT@'      # the folder with the copies on D: and its MANIFEST.tsv\nKEPT_SHA = '@KEPT_SHA@'\n","# the folders with the copies on D:, each with the SHA-256 of its MANIFEST.tsv\nKEPT = [\n@KEPT@\n]\n"),
('''    m = Path(KEPT) / 'MANIFEST.tsv'
    b = m.read_bytes()
    need(sha256(b).hexdigest() == KEPT_SHA, 'the manifest of the copies on D: is another one')
    n = 0
    for x in b.decode('utf-8').splitlines()[1:]:
        h, _, _, p, _, equal = x.split('\\t')
        with open(long(str(Path(KEPT) / p)), 'rb') as f:
            need(equal == 'yes' and sha256(f.read()).hexdigest() == h, 'a copy on D: is not what the manifest says: ' + p)
        n += 1
    return n
''','''    n = 0
    for folder, pin in KEPT:
        b = (Path(folder) / 'MANIFEST.tsv').read_bytes()
        need(sha256(b).hexdigest() == pin, 'the manifest of the copies on D: is another one: ' + folder)
        for x in b.decode('utf-8').splitlines()[1:]:
            h, _, _, p, _, equal = x.split('\\t')
            with open(long(str(Path(folder) / p)), 'rb') as f:
                need(equal == 'yes' and sha256(f.read()).hexdigest() == h, 'a copy on D: is not what the manifest says: ' + p)
            n += 1
    need(n, 'no copies on D:')
    return n
'''))
ch('try_delete.py',("    m.BASE, m.KEPT, m.KEPT_SHA, m.RECEIPT = str(base), str(kept), H((kept / 'MANIFEST.tsv').read_bytes()), str(w / 'RECEIPT.jsonl')","    m.BASE, m.KEPT, m.RECEIPT = str(base), [(str(kept), H((kept / 'MANIFEST.tsv').read_bytes()))], str(w / 'RECEIPT.jsonl')"))
ch('make_delete.py',("Usage: make_delete.py <list _ALL.tsv> <manifest folder on D:> <receipt path> <new script>","Usage: make_delete.py <list _ALL.tsv> <manifest folders on D:, with a comma between> <receipt path> <new script>"),
("'@KEPT@': KEPT.replace('/', '\\\\'), '@KEPT_SHA@': sha256((Path(KEPT) / 'MANIFEST.tsv').read_bytes()).hexdigest(),","'@KEPT@': '\\n'.join(\"    (r'%s', '%s'),\" % (k.replace('/', '\\\\'), sha256((Path(k) / 'MANIFEST.tsv').read_bytes()).hexdigest()) for k in KEPT.split(',')),"))
