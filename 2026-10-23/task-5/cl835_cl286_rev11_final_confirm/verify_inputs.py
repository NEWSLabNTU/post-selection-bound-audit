from pathlib import Path
import re, hashlib, difflib
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BASE = ROOT / 'cl286_noise_controls_execution'
REC = HERE / 'records'
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    b = p.read_bytes()
    return b.decode('utf-16' if b.startswith((b'\xff\xfe', b'\xfe\xff')) else 'utf-8-sig')
def check(label, got, want):
    print(label, 'observed=', got, 'expected=', want, flush=True)
    assert got == want, label
def numbered(name, p):
    (REC/name).write_text(''.join(f'{i:4} {s}\n' for i,s in enumerate(read(p).splitlines(),1)),encoding='utf-8')
def tree(n):
    return BASE/f'amendment04_revision{n}_candidate'/'amendment04'
def main():
    doc = HERE/'DISPATCH_CODEX_CONFIRM_REVIEW_REV11.md'
    receipt = read(HERE/('CLAIMS_'+doc.stem+'.txt')).splitlines()
    pin = '57708ec25fcd208710027a692f50fcff90bb964828a4a5ac20efe431ac98a33f'
    check('dispatch',sha(doc),pin)
    check('receipt',receipt[1], 'draft sha256 after fill: '+pin)
    check('gate',receipt[-1],'RESULT: PASS')
    paths={}
    for line in read(doc).splitlines():
        if not re.match(r'^C\d+ \| ',line):
            continue
        k,kind,p,*args = line.split(' | ')
        p=ROOT / p.removeprefix('T5\\')
        paths[k]=p
        if kind=='sha':
            check(k+' '+str(p),sha(p),args[0])
        else:
            check(k,args[1][10:-1] in read(p).splitlines()[int(args[0])-1],True)
    maps=[{p.relative_to(tree(n)).as_posix():sha(p) for p in tree(n).rglob('*') if p.is_file()} for n in (10,11)]
    old,new=maps
    for name in sorted(set(old)|set(new)):
        print('member',name,old.get(name),new.get(name))
    check('added',sorted(new.keys()-old.keys()),['tests/test_exit_evidence_revision11.py'])
    check('removed',sorted(old.keys()-new.keys()),[])
    check('changed',sorted(k for k in old.keys()&new.keys() if old[k]!=new[k]),['cl286_truth.py'])
    manifest={s.split(maxsplit=1)[1].strip().replace('\\','/'):s.split()[0].lower() for s in read(paths['C05']).splitlines() if s.strip()}
    check('manifest count',len(manifest),18)
    for name,h in new.items():
        check('manifest '+name,manifest[name],h)
    a,b=[read(tree(n)/'cl286_truth.py').splitlines(True) for n in (10,11)]
    diff=''.join(difflib.unified_diff(a,b,'10','11'))
    (REC/'independent.diff').write_text(diff,encoding='utf-8')
    print(diff)
    for k in ('C04','C07','C08','C09','C10','C11','C12','C13','C14','C15','C16','C17'):
        numbered(k+'.txt',paths[k])
    numbered('entry.txt',tree(11)/'cl286_truth.py')
    numbered('unit.txt',tree(11)/'tests/test_exit_evidence_revision11.py')
    (REC/'b3.diff').write_text(''.join(difflib.unified_diff(read(paths['C18']).splitlines(True),read(paths['C17']).splitlines(True),'r3','r4')),encoding='utf-8')
    print('RESULT: PASS')
if __name__ == '__main__':
    main()
