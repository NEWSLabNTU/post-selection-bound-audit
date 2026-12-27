from pathlib import Path
p = Path('cmp_none.py'); t = p.read_text('utf-8')
i, j = t.index("        except ValueError:\n"), t.index("        d = sorted(")
p.write_text(t[:i] + "        except ValueError:\n            print(s, arm, 'binary, differs,', len(x), len(y), 'bytes'); continue\n" + t[j:], 'utf-8')
