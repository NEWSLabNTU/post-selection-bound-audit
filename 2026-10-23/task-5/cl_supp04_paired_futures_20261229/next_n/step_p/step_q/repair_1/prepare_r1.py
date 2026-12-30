"""Prepare a new edition, leave frozen interface, test and logs in the parent untouched."""
import sys,difflib,json,datetime
from pathlib import Path
from itertools import islice
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from intake_q import rec,sha,sources,check,t5,original
parent=here.parent
print('time',datetime.datetime.now().astimezone().isoformat(),'preparation',sha(Path(__file__)))
source=Path(sys.argv[1])
check('session',source.name,original.session_name)
with source.open('rb') as f: event=json.loads(next(islice(f,2115,2116)))
body=event['payload']['output']
print(2116,event['timestamp'],body)
for token in ('<source_thread_id>01a278fd-4f4d-72d1-9018-7cd1f5bd5826</source_thread_id>',
              '按原单原范围授权本机另版修复 dict_keys.intersection 的类型问题','口径和既定预期不变'):
    check(token,body.count(token),1)
original.verify()
for name,h in [('records/freeze.txt','90100b56dfa7e42dc16d3a8b0ff3e84d7d25cb6251e6b1299efb5a09d5af7127'),
               ('records/checks.txt','987c1914d44d63e8da33ceda344a92fdc5b15b36ddc0397f63d569289521e93c')]:
    check(name,sha(parent/name),h)
for line in (parent/'records/freeze.txt').read_text('utf8').splitlines():
    k,h=line.split()
    check('retained '+k,sha(t5/k),h)
for i,line in enumerate((parent/'check_cell_q.py').read_text('utf8').splitlines(),1):
    if 475<=i<=483:print('old',i,line)
for line in (parent/'records/checks.txt').read_text('utf-8-sig').splitlines()[-14:]:print(line)
old=(parent/'check_cell_q.py').read_bytes()
a,b=b'fields.keys().intersection(',b'set(fields).intersection('
check('one receiver',old.count(a),1)
new=old.replace(a,b)
for name in ['verify_q.py','sample_q.py','cells_q.tsv','check_cell_q.py']:
    with (here/name).open('xb') as f:
        f.write(new if name=='check_cell_q.py' else (parent/name).read_bytes())
    if name!='check_cell_q.py':
        check(name,sha(here/name),sha(parent/name))
after=(here/'check_cell_q.py').read_bytes()
check('reversible exact bytes',after.replace(b,a)==old,True)
before_lines,after_lines=old.decode().splitlines(True),after.decode().splitlines(True)
check('length',len(after_lines),len(before_lines))
check('different lines',[n for n,(x,y) in enumerate(zip(before_lines,after_lines),1) if x!=y],[480])
diff=''.join(difflib.unified_diff(before_lines,after_lines,'step_q/check_cell_q.py','repair_1/check_cell_q.py'))
print(diff)
with (rec/'receiver.diff').open('x',encoding='utf8') as f: f.write(diff)
print('new edition',sha(here/'check_cell_q.py'))
print('RESULT: PASS')
