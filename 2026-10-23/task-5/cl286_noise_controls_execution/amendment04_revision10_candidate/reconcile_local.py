from pathlib import Path
import difflib,hashlib,json,sys
root=Path(__file__).resolve().parent
source=root.parent/'amendment04_revision09_candidate_r1/amendment04'
new=root/'amendment04'
def members(path):
    return {p.relative_to(path).as_posix():p for p in path.rglob('*') if p.is_file()}
a,b=members(source),members(new)
added=set(b)-set(a)
changed=[name for name in a if name in b and a[name].read_bytes()!=b[name].read_bytes()]
print('added expected/observed', ['tests/test_child_exit_revision10.py'], sorted(added))
print('changed expected/observed', ['cl286_truth.py'], changed)
assert not set(a)-set(b) and added=={'tests/test_child_exit_revision10.py'} and changed==['cl286_truth.py']
for n in [*changed,*sorted(added)]:
    old=a[n].read_bytes() if n in a else b''
    revised=b[n].read_bytes()
    if n in a:
        for content in [old,revised]:assert content.count(b'def child_role(')==1
        assert old.split(b'def child_role(')[0]==revised.split(b'def child_role(')[0]
        assert old.split(b'def freeze_time(')[1]==revised.split(b'def freeze_time(')[1]
    with (root/('diff_'+Path(n).name+'.txt')).open('wb') as out:
        out.writelines(difflib.diff_bytes(difflib.unified_diff,old.splitlines(True),revised.splitlines(True),('revision09/'+n).encode(),('revision10/'+n).encode()))
(root/'CANDIDATE_SHA256SUMS.txt').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+n+'\n' for n,p in sorted(b.items())),encoding='utf8')
table=root.parent/'amendment04_revision10_cl822_tables'
rows=[json.loads(l) for l in (table/'stdout.txt').read_text().splitlines() if l.strip()]
rows=[r for r in rows if 'check' in r]
assert len(rows)==33 and len({(r['seed'],r['check']) for r in rows})==33
for r in rows:print(r['seed'],r['check'],r['observed'],r['expected']);assert r['observed']==r['expected']
assert json.loads((table/'exit.json').read_bytes())['rc']==0 and not (table/'stderr.txt').read_bytes()
