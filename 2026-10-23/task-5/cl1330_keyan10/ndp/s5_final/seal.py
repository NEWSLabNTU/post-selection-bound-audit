"""Freeze the reviewed local files only. No site command or credentials."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import assemble as a
SITE={
    'site_entry.py':'49759465dd84893996c6fff62bd18cbf3928ed90bd8c2438d4443fba2d485489',
    'site_resources.py':'3282ee2df6e2b48477d802a318a80c18715296df3a3b8d706301b1cbd9a6301d',
    'site_custody.py':'93907e518680a82106396fa7458c5369ee71fca65149562218e80ebc109e7979',
}
def full():
    b=a.base()
    a.need(len(b)==95 and a.sha(a.canon({k:a.sha(v) for k,v in b.items()}))==
           '46961f257acc60a31a5c768e518060cd2ae05c216897e05a52b317b07afbe789')
    b.update({k:a.get(a.S/'site_final_pc'/k,h) for k,h in SITE.items()})
    a.need(len(b)==98)
    return b
def check(root,b):
    all_files={}
    for p in root.rglob('*'):
        a.need(not p.is_symlink() and p.resolve()==p)
        if p.is_dir():continue
        a.need(p.is_file() and p.stat().st_nlink==1)
        all_files[p.relative_to(root).as_posix()]=a.sha(p.read_bytes())
    manifest=all_files.pop("FILES.json")
    a.need(all_files=={k:a.sha(v) for k,v in b.items()})
    a.need((root/'FILES.json').read_bytes()==a.canon(all_files))
    print("PC READBACK",len(all_files),manifest,'pins',*a.pins(b))
if __name__=='__main__':
    a.need(sys.argv[1:]==['seal'])
    root=a.HERE/'code'
    b=full()
    m=a.freeze(root,b)
    with (root/'FILES.json').open('xb') as f:f.write(a.canon(m))
    check(root,b)
