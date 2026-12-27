"""Test only. Copies the 08B package into ROOT/pc/b08 with the counted table of that synthetic host. Usage: pack08b.py ROOT"""
import sys,json
from common import *
root=Path(sys.argv[1]);z=json.loads((root/'subst.json').read_bytes())
numbers=dict((int(a),b) for a,b in z['numbers'])
B08=TAIL/'b08_r3';out=root/'pc/b08'
src=B08/'wire08b.py'
sys.path.insert(0,str(B08));import wire08b
sub=Sub(root,z['digests'],numbers)
for n in wire08b.OWN+('receive08b.py',):write(out/n,sub(n,(B08/n).read_bytes()),False)
orig=root/'pc/original'
lines=z['lines']
osub=Sub(root,z['digests'],numbers,lines)
for n,(folder,h) in wire08b.ORIGINAL.items():
    b=(folder/n).read_bytes();assert sha(b)==h
    b=osub(n,b);write(orig/n,b,False);z['digests'][h]=sha(b)
# The sender: shell text gets the shell spelling of the root, the three tools that this PC lacks are taken from ROOT/bin.
wire=src.read_bytes().decode()
wsub=Sub(root,z['digests'],numbers)
t=wsub('wire08b.py',wire.encode(),True).decode()
sh=posix(root)
for a,b,k in (("(E/'cl1311_mtr139_r2',","(D.parent/'original',",7),("(L/'overlay',","(D.parent/'original',",2),("(M/'receive08',","(D.parent/'original',",1)):
    assert t.count(a)==k,(a,t.count(a));t=t.replace(a,b);wsub.log.append(('wire08b.py',{'line '+a:k}))
write(out/'wire08b.py',t.encode(),False)
tools=dict(
  # The real program with a server of its own whose socket lies in this synthetic host. It ends with its last job.
  tmux=f'exec /usr/bin/tmux -S {root}/t -f /dev/null "$@"')
for n,b in tools.items():write(root/'bin'/n,('#!/bin/bash\n'+b+'\n').encode(),False)
write(W/'records'/(root.name+'_substitutions_08b.txt'),'\n'.join(n+'\t'+json.dumps(d) for s in (sub,osub,wsub) for n,d in s.log).encode(),False)
z['digests']={k:v for k,v in z['digests'].items()}
(root/'subst2.json').write_text(json.dumps(z))
os.chmod(root/'bin/tmux',0o700);outside=foreign(root);assert not outside,outside[:4]
sys.modules.pop('wire08b');sys.path.remove(str(B08));sys.path.insert(0,str(out));import wire08b as T
print(sha(T.listing()))
