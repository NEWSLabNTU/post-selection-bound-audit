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
 "629": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\scan_q.py",
  "76dcbd8c79cddbb33fd0935b5477128ea0c8ee48f94a710c18d40e43486f7b37"
 ],
 "630": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\records\\calls_q.json",
  "7518ddd9df31d5b2cecc6849ca86a2b4ca940a57645485ae3f296ba6dbaddbf1"
 ],
 "632": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\records\\scan_q.txt",
  "1c961cf392a497ecbf9f360fc2ad9732666fb046d9da11ae252ca50b24d832ca"
 ],
 "633": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\records\\raw_scan_q.txt",
  "db74d5636359f8736bf5c810b3cf33b56c2fe37a72abc97d4fdb71baa7eef3da"
 ],
 "634": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\records\\repair_q\\reason.txt",
  "705d3ba8f115bf46baff8f273608a9d7f0aa6522c8231aa49010605312d7162b"
 ]
}
self_pin()
for n in (630,632,633,634):pin(n)
s=pin(629).decode('utf-8')
new=s.replace("r=L['references']","r=L['references'].copy()\nr['623']=L['here']+'\\\\'+L['events'][35]['add'][0]")
new=new.replace("D/'records/premises_q.tsv'","D/'records/repair_q/premises_q.tsv'")
diff=''.join(difflib.unified_diff(s.splitlines(True),new.splitlines(True),'scan_q.py','scan_fixed_q.py'))
print(diff)
for path,content in [('scan_fixed_q.py',new),('records/repair_q/scan.diff',diff)]:
    raw=content.encode('utf-8')
    with (D/path).open('xb') as f:f.write(raw)
    ck(path,sha((D/path).read_bytes()),sha(raw))
self_pin()
