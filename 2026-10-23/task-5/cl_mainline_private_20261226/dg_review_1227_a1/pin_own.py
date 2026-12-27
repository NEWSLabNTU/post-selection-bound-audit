from pathlib import Path
from datetime import datetime
import hashlib,stat,sys
p=Path(__file__).with_name('PRIOR.md')
s='67d6f7fbeedde55255ecc8add48fed7378c90ae65f0fd23a03c3befbb8a37f0f'
def check():
 h=hashlib.sha256(p.read_bytes()).hexdigest()
 print('prior',h,'expected',s)
 assert h==s
print('local, prior independent science judgment, no external timestamp, no registration')
check()
p.chmod(stat.S_IREAD)
check()
assert p.stat().st_file_attributes&stat.FILE_ATTRIBUTE_READONLY
print('local readonly observed True expected True',datetime.now().astimezone().isoformat())
print('RESULT: PASS')