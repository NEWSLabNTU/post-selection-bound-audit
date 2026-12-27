# Next PC observation only, same checks as 02 for the subsequent, distinct 0003 operator wire.
"""Read a single already returned operator receipt. No server call, no scientific fields emitted."""
from pathlib import Path
import ast,hashlib,json,re
root=Path(__file__).resolve().parents[2]
operator=root/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc'
entry=operator/'records'/'wire_look540.sh_0003.txt'
def sha(b):return hashlib.sha256(b).hexdigest()
def test(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise ValueError(k)
raw=entry.read_bytes()
print('wire',sha(raw))
lines=raw.decode('utf-8').splitlines()
pin='cca534bc02ba327e586475541b387c9d857443c1be0666fc1ed5b073ace676bd'
test('watch',sha((operator/'look540.sh').read_bytes()),pin)
test('request in wrapper',pin in lines[0] and 'look540.sh' in lines[0],True)
prefix=str(root/'cl131_post_seed2_tools'/'phase_b'/'ssh_log')+'\\'
key,record=lines[-2].split(' {',1)
test('original administrative key',bool(re.fullmatch(re.escape(prefix)+r'[0-9]+_10\.4\.42\.241',key)),True)
p=Path(key)
body=(p/'meta.json').read_bytes()
m=json.loads(body)
test('operator metadata',ast.literal_eval('{'+record)==m,True)
test('same host',m['host'],'10.4.42.241')
test('same order',p.name,str(m['n'])+'_'+m['host'])
test('request',m['request_sha256'],pin)
print('admin',m['n'],m['start'],m['end'],'meta',sha(body),'exit',m['rc'])
test('only original success exit',m['rc'],0)
test('stderr',m['stderr_sha256'],sha(b''))
b=(p/'stdout.txt').read_bytes()
test('stdout identity',sha(b),m['stdout_sha256'])
rows=b.decode('utf-8').splitlines()
test('same first seed start',any(l.startswith('step 20261006_01 started 2026-12-26T20:30:27+0800') for l in rows),True)
test('same opening',any(l.startswith('seed 20261006: label opened 2026-12-26T20:32:27+0800;') for l in rows),True)
for line in rows:
    if line.startswith(('step 20261006_01 started ','seed 20261006: label opened ','seed 20261006: label files read;', 'the parent: ')):
        print(line)
print('Administrative view only. Gate, acceptance and process exit require their own receipts.')
