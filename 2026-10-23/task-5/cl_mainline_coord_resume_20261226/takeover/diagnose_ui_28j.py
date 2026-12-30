from pathlib import Path
import sys,hashlib,re
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
print('diagnostic self',sha(Path(__file__)),'supplied',sys.argv[1])
base=Path(__file__).parent
for n in ["board_controls_28i.py","filters_28j.py","records/filters_28j.txt","AUX_40_DEPENDENCIES_28J.html","check_receipts_28j.py"]:
    p=base/n
    text=p.read_text(encoding='utf-8-sig')
    print(n,sha(p))
    for i,row in enumerate(text.splitlines(),1):
        if row.startswith(('board=','all observed','test(','eq(\'buttons','ui.reset.onclick','ui.query.value','for(let [','check(\'20+20','check(\'state counts')): print(i,row)
    if n.endswith('.html'):
        print(re.findall(r'<button[^>]*value="[^"]*">[^<]+</button>',text))
        print(re.findall(r'<tr id="([^"]+)" data-tag=',text))
print('end',sha(Path(__file__)))
