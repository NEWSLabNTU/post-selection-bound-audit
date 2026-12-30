"""Run only original independently callable file primitives, once on fresh synthetic files."""
import os
import sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from verify29p import race,check,refuse,tag,m,s,A,entry,prefix,ctx


def scratch(name):
    p=here/'records'/name
    p.mkdir()
    st=p.stat()
    return s.Root(str(p),st.st_dev,st.st_ino)


def file_checks():
    root=scratch('race')
    go=ctx.Event()
    rivals=[ctx.Process(target=race,args=(root,go)) for _ in range(2)]
    for p in rivals:p.start()
    go.set()
    for p in rivals:p.join(30)
    check('one winner one refusal',sorted(p.exitcode for p in rivals),[0,24])
    winner=next(p.pid for p in rivals if p.exitcode==0)
    check('first claim intact',s._read(root,prefix+'receive')==s.wire(winner),True)
    for p in rivals:p.close()
    private,vault,archive=[scratch(k) for k in ('writer','custodian','archive')]
    name=prefix+'cg-dev'
    body=b'fictional transfer payload'
    m.exclusive(private,name,body)
    original=private.checked()/name
    identity=m._identity(original)
    refuse('changed identity',lambda:m.withdraw_first(private,vault,A,identity[:-1]+[0],entry),
           s.Hold,'generation')
    check('no pending on wrong object',(vault.checked()/(name+'.pending')).exists(),False)
    moved=m.withdraw_first(private,vault,A,identity,entry)
    check('original absent',os.path.lexists(original),False)
    check('same file',m._identity(vault.checked()/name)[:4]==identity[:4],True)
    check('move record readback',s.digest(s._read(vault,name+'.moved'))==moved,True)
    refuse('first move retained',lambda:m.exclusive(vault,name+'.pending',b'again'),FileExistsError)
    # Separate collision fixture. No permissions changed and no output removed.
    c,d=scratch('collision-a'),scratch('collision-b')
    m.exclusive(c,name,b'second')
    m.exclusive(d,name,b'first')
    saved=m._identity(d.checked()/name)
    refuse('destination occupied',lambda:m.withdraw_first(c,d,A,m._identity(c.checked()/name),entry),
           FileExistsError)
    check('collision preserved both',saved==m._identity(d.checked()/name) and
          (c.checked()/name).exists() and not (d.checked()/(name+'.moved')).exists(),True)
    receipt=dict(scope=dict(ticket=dict(seed=A)),pid=123,exit=0,fiction=True)
    refuse('archive mismatch',lambda:m.archive_once(archive,A,receipt,tag('foreign')),
           s.Hold,'account match')
    refuse('failed exit',lambda:m.archive_once(archive,A,dict(receipt,exit=1),tag(receipt)),
           s.Hold,'archive scope')
    check('archive verified',m.archive_once(archive,A,receipt,tag(receipt))==tag(receipt),True)
    refuse('archive exclusive',lambda:m.archive_once(archive,A,receipt,tag(receipt)),FileExistsError)
    check('archive independent read',s._read(archive,prefix+'account')==s.wire(receipt),True)
    print('FILE CASES ONLY: COMPLETED',flush=True)


if __name__=='__main__':
    file_checks()
