from pathlib import Path
p = Path(__file__).with_name('once_hooks.py'); t = p.read_text('utf-8')
t = t.replace("    return m.Generated(**a['generated'])\n", """    g = m.Generated(**a['generated'])
    disk, made, labels = ledger41.Files(), g.get, Path(doc['labels']['converted_root'])      # the label files through the reader of the real read
    g.get = lambda path, pin: disk.get(path, pin) if Path(path).is_relative_to(labels) else made(path, pin)
    return g
""")
p.write_text(t, 'utf-8')
