"""CL536, note 02 B: builder s13_make_package_r2b.py from s13_make_package_r2.py.  Reason, written before r2b is built or run:

First output (kept):  records/s13_make_package_r2.txt, KeyError at the line that reads pins from records/s11_unpack_1.txt.
Diagnostic (kept):    records/s13_builder_diag.txt: that record has CRLF on all 63 lines (Python's stdout redirected on Windows); the
                      builder reads bytes, so "(\\S+)$" does not match before a carriage return.  r1's builder read in text mode.
It judged nothing: it is my own build tool and stopped before any script was generated.
Changes: (1) records are read with line endings normalized (source files keep their bytes);  (2) the two intermediate files that the first
run did write are required to be identical to what r2b computes and are not written again.  Every edit and every assertion is unchanged."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
old = (H / 'checks/s13_make_package_r2.py').read_bytes().decode('utf-8')
new = old
for a, b in (
    ("def get(rel):\n    return (H / rel).read_bytes().decode('utf-8')\n",
     "def get(rel):\n    text = (H / rel).read_bytes().decode('utf-8')\n"
     "    return text.replace('\\r\\n', '\\n') if rel.startswith('records/') else text\n"),
    ("    assert '\\r' not in text, rel\n    with open(",
     "    assert '\\r' not in text, rel\n"
     "    if rel in ('checks/s13_switch_common_v2.sh', 'checks/s13_release_v2.template.sh'):\n"
     "        assert get(rel) == text, rel\n"
     "        print('IDENTICAL %s %s' % (digest(text), rel))\n"
     "        return\n"
     "    with open("),
    ("text = text.replace('checks/s11_make_package_v1.py', 'checks/s13_make_package_r2.py')\n        text = text.replace('--script",
     "text = text.replace('checks/s11_make_package_v1.py', 'checks/s13_make_package_r2b.py')\n        text = text.replace('--script"),
    ("    text = text.replace('checks/s11_make_package_v1.py', 'checks/s13_make_package_r2.py')\n    text = once(",
     "    text = text.replace('checks/s11_make_package_v1.py', 'checks/s13_make_package_r2b.py')\n    text = once("),
):
    assert new.count(a) == 1, a
    new = new.replace(a, b)
with open(H / 'checks/s13_make_package_r2b.py', 'xb') as f:
    f.write(new.encode('utf-8'))
with open(H / 'records/s13_builder_r2_r2b.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(difflib.unified_diff(old.splitlines(), new.splitlines(), 's13_make_package_r2.py', 's13_make_package_r2b.py', lineterm='', n=0)) + '\n')
print('GENERATED %s checks/s13_make_package_r2b.py' % hashlib.sha256(new.encode('utf-8')).hexdigest())
