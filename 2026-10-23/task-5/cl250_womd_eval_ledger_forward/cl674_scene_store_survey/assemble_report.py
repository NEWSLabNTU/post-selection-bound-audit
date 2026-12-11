"""CL674: assemble the report from report_body_cl674.md by pasting saved files unchanged into its placeholders.
  __V1TABLE__ <- V1 per-shard table md; __QUOTES__ <- quotes section md; __QCASES__ <- quote-case summary (EXPECT lines, fenced);
  __SCAN__ <- scan section md. A placeholder file given as '-' is replaced by a pending note (pre-report for the quote cases).
usage: python -I -B assemble_report.py <body> <v1 table> <quotes section> <qcases txt|-> <scan md|-> <new report>
"""
import pathlib
import sys

body, v1, quotes, qcases, scan, out = sys.argv[1:7]
out = pathlib.Path(out)
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
text = pathlib.Path(body).read_text(encoding='utf-8')


def read(path):
    return pathlib.Path(path).read_text(encoding='utf-8').rstrip('\n')


qtext = '（引文用例结果待填）' if qcases == '-' else '```text\n' + '\n'.join(
    s for s in read(qcases).splitlines() if s.startswith(('EXPECT', 'ALL', 'case'))) + '\n```'
parts = {'__V1TABLE__': read(v1), '__QUOTES__': read(quotes), '__QCASES__': qtext,
         '__SCAN__': '（扫描待填）' if scan == '-' else read(scan)}
for key, value in parts.items():
    assert text.count(key) == 1, key
    text = text.replace(key, value)
out.write_bytes(text.encode('utf-8'))
print('assembled %s (%d lines)' % (out, text.count('\n')))
