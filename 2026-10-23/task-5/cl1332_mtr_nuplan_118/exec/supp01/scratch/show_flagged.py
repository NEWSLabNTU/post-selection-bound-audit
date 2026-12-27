import re
from pathlib import Path
t = (Path(__file__).resolve().parents[1] / 'report/SCAN_SUPP01.txt').read_text(encoding='utf-8').split('\n')
for x in t[8:264]:
    m = re.match(r'(\d{3}) ', x)
    if m and re.search(r"cmd:(kill|mv|rm)'", x.split('::')[0]):
        body = x.split('::', 1)[1]
        print(m.group(1), [body[max(0, h.start() - 45):h.end() + 45] for h in re.finditer(r'\b(kill|mv|rm)\b', body)][:6])
for w in ('sed -i', 'rm -', 'Remove-Item', 'shutil.rmtree', 'os.remove', 'unlink', 'os.rename', 'TaskStop'):
    print(w, sum(w in x for x in t[8:264]))
