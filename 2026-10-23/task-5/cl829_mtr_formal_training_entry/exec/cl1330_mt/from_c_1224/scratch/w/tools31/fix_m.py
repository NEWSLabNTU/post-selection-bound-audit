from pathlib import Path
p = Path(__file__).with_name('body40.py')
t = p.read_text('utf-8')
a, b = t.index('def tagged(row):'), t.index("a, b = t.index('## 四、对登记页逐条核对')")
t = t[:a] + '''def tagged(row):
    """The digest of each file a row of section four names, at its end."""
    want = [c for name, c in (('projection39.py', 'C62'), ('endpoint40.py', 'C59'), ('staged_r10.py', 'C05'), ('mtr_sink40.py', 'C06'),
            ('projection_sign_joint.py', 'C99'), ('cl485_core.py', 'C100')) if name in row]
    return row[:-1] + ' ' + ''.join('[%s]' % c for c in want) + '|' if want else row
''' + t[b:]
p.write_text(t, 'utf-8', newline='\n')
