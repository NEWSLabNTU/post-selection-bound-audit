from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
import difflib
P={
 "748": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\software_5.py",
  "b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203"
 ],
 "749": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\verify_entry5.py",
  "8d3fdacd15c525824bf8bf1ad22c02763932f1a789a48fbdf1aa58895d237e54"
 ],
 "7726": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\software_4.py",
  "5461156c59b6ac73c4a34ddd2806826e3b8aa93d991e2002effee73457daa316"
 ],
 "7727": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\verify_entry4.py",
  "4550d4a9a432d1a020c47eda3e436d7b921db7001a100732de0be903ec170e79"
 ]
}
self_pin()
for old,new,label in [(7726,748,'software'),(7727,749,'verify')]:
    x,y=pin(old),pin(new)
    b=b''.join(difflib.diff_bytes(difflib.unified_diff,x.splitlines(True),y.splitlines(True),Path(P[str(old)][0]).name.encode(),Path(P[str(new)][0]).name.encode()))
    target=D/'records'/(label+'_4_5.diff')
    with target.open('xb') as f:f.write(b)
    ck('saved diff '+label,sha(target.read_bytes()),sha(b))
    print(b.decode('utf-8-sig'))
    if label=='software':
        start=y.index(b'def _context_snapshot(')
        end=y.index(b'class Entry4:')
        ck('unchanged except helper and two snapshot calls',
           (y[:start]+y[end:]).replace(b'_context_snapshot(self.keys)',b'canon(self.keys)')==x,True)
    else:
        def old_cases(src):
            return src[src.index(b'# Fixtures are only test data'):src.index(b"ck('program stable'")].split(b'# Delta only.')[0]
        ck('same original fixtures + tests',old_cases(x)==old_cases(y),True)
self_pin()
print('DIFF COMPLETE')
