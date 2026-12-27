"""One look at 08 C with the original hand-back command, at a set local time. The owner's ruling of 2026-12-22, item 7: the receipt of 08 C is ours.
look08.py HH:MM(YYYY-mm-ddTHH:MM) STEM   - waits, sends once, prints. No second try, nothing is taken or changed on the server."""
import sys,time,datetime,re,types,hashlib
from pathlib import Path
L=Path(__file__).resolve().parents[2]/'link08prod'
when,stem=sys.argv[1:];at=datetime.datetime.fromisoformat(when)
assert re.fullmatch('phaseC08_[a-z0-9]+',stem) and not (L/(stem+'.cmd')).exists()
def sha(b):return hashlib.sha256(b).hexdigest()
cmd=(L/'phaseC08.cmd').read_bytes();assert sha(cmd)=='7b00a069bbe6c57b555148b11d354ce9e0de8f238747f44a6073148e2662ef97'
src=(L/'contact08.py').read_bytes();assert sha(src)=='7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33'
m=types.ModuleType('contact08');m.__file__=str(L/'contact08.py');exec(compile(src,m.__file__,'exec'),m.__dict__)
while datetime.datetime.now()<at:time.sleep(20)
print('look at',datetime.datetime.now().isoformat(timespec='seconds'),flush=True)
try:m.deliver(stem,cmd.decode())
except SystemExit:
    # A stop mark makes the original command end with 1; its text is what matters then.
    print('ended with an error code; received text follows');print((L/(stem+'.out')).read_text());print((L/(stem+'.err')).read_text()[-800:])
