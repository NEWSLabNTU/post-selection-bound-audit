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
for a,b,k in (('/usr/bin/python3',sh+'/bin/python3',2),('/usr/bin/ionice',sh+'/bin/ionice',1),
              ("(E/'cl1311_mtr139_r2',","(D.parent/'original',",7),("(L/'overlay',","(D.parent/'original',",2),("(M/'receive08',","(D.parent/'original',",1)):
    assert t.count(a)==k,(a,t.count(a));t=t.replace(a,b);wsub.log.append(('wire08b.py',{'line '+a:k}))
write(out/'wire08b.py',t.encode(),False)
tools=dict(python3=f'exec "{posix(root)}/vt/thsxw_mtr_womd07_139_20261210/runtime/bin/python" "$@"',ionice='shift 2; exec "$@"',hostname='echo newslab-server139',
  id='case "$1" in -u) echo 1000090;; -un) echo thsxw;; *) exit 9;; esac',
  readlink='[ "$1" = -f ] || exit 9; case "$2" in */runtime/bin/python) echo "$2"3.10;; */s07) cd "$2" && dir=$(pwd -W) && first=${dir:0:1} && echo "/${first,,}${dir:2}";; *) exec /usr/bin/readlink "$@";; esac',
  tmux='case "$1" in has-session) exit 1;; new-session) [ -e "${0%/bin/tmux}/no_job" ] && exit 0; while [ $# -gt 0 ] && [ "$1" != -c ]; do shift; done; cd "$2"; shift 2; exec "$@" ;; esac',
  awk='exec /usr/bin/awk "$@"')
for n,b in tools.items():write(root/'bin'/n,('#!/bin/bash\n'+b+'\n').encode(),False)
write(W/'records'/(root.name+'_substitutions_08b.txt'),'\n'.join(n+'\t'+json.dumps(d) for s in (sub,osub,wsub) for n,d in s.log).encode(),False)
z['digests']={k:v for k,v in z['digests'].items()}
(root/'subst2.json').write_text(json.dumps(z))
sys.modules.pop('wire08b');sys.path.remove(str(B08));sys.path.insert(0,str(out));import wire08b as T
print(sha(T.listing()))
