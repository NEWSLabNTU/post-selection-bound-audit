"""Copy or verify only the exact flat Python software list. No imports from the bundle."""
import hashlib
import os
from pathlib import Path
import stat
import sys

LIST = """4686837e3d6e2ccb287c47debf01eb5392bfe6ed6b835e7603f3b871fbd3967b  junction_o.py
48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93  custody2.py
9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b  order2.py
3e716f2f3196689fe3bbf69330f983092a1f7746d1dfa6e2a940ecf756c5cd29  child_o.py
11d986dafe67467751b269399d5b97c3c1552a8f0fb0b4bede6773514e383a60  source_batch.py
af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019  transfer_o.py
05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5  joint_o.py
dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d  cg_supervisor_o.py
a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094  native_s0.py
a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a  holder_o.py
a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c  origin_ready.py
391a95bae8aeb1f44e6cd664db8fe697260d8298fc75eeec053f6d7a268f307e  launch_ready.py
504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571  reader_ready.py
fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49  projection_ready.py
04383d93aa2924f201d492951fe4c1d8b8b3abe8a3350a919044f05f04558d45  native_dev_p.py
98a08261b26be3489194770341597eec0aee7acf7d32562c3f0419714ebf58a1  native_dev_q.py
c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6  local29p.py
12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3  bounded_q.py
462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa  linux_q.py
b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632  live_q2.py
"""
PINS = {name:pin for pin,name in (row.split() for row in LIST.splitlines())}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def verified(name, raw):
    require(name in PINS and digest(raw)==PINS[name], 'module pin')
    return raw


def directory(path):
    require(path.is_absolute() and path.resolve(strict=True)==path and
            stat.S_ISDIR(path.lstat().st_mode), 'directory')
    return path


def read(root,name):
    path=root/name
    st=path.lstat()
    require(stat.S_ISREG(st.st_mode) and st.st_nlink==1, 'module type')
    fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC)
    with os.fdopen(fd,'rb') as f:
        require(os.path.samestat(st,os.fstat(fd)), 'module identity')
        return verified(name,f.read())


def sync(path):
    fd=os.open(path,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def main(argv):
    require(sys.platform=='linux' and sys.flags.isolated and sys.flags.dont_write_bytecode
            and sys.flags.no_site and not sys.flags.optimize, 'isolated installer')
    require((len(argv)==2 and argv[0]=='verify') or
            (len(argv)==3 and argv[0]=='install'), 'mode')
    src=directory(Path(argv[1]))
    modules={name:read(src,name) for name in PINS}
    if argv[0]=='install':
        dst=Path(argv[2])
        directory(dst.parent)
        require(dst.is_absolute() and dst.name not in ('','.','..') and
                src not in dst.parents and dst not in src.parents and dst!=src,'new location')
        dst.mkdir(exist_ok=False)
        directory(dst)
        for name,body in modules.items():
            with (dst/name).open('xb') as f:
                require(f.write(body)==len(body),'short write')
                f.flush()
                os.fsync(f.fileno())
            require(read(dst,name)==body,'readback')
        sync(dst)
        sync(dst.parent)
    for name,pin in PINS.items():
        print(pin,name)
    print('SOFTWARE ONLY',argv[0],len(modules))


if __name__=='__main__':
    main(sys.argv[1:])
