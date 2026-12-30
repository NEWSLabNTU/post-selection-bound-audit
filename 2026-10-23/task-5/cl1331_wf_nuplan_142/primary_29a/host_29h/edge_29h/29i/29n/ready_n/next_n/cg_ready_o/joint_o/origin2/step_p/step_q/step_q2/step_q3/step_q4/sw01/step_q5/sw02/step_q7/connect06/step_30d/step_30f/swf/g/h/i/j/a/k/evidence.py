"""30K clients item 2 PC-only. No lookup outside the named administrative and software files."""
from pathlib import Path
from hashlib import sha256
import json
import sys

here=Path(__file__).parent
def check(label,obs,exp):
    print(label,'observed',obs,'expected',exp)
    if obs!=exp:
        raise ValueError(label)
def sha(b):
    return sha256(b).hexdigest()
def main():
    check('start',sha(Path(__file__).read_bytes()),sys.argv[1])
    inp=(here/'evidence.json').read_bytes()
    check('list',sha(inp),sys.argv[2])
    spec=json.loads(inp)
    verified={}
    for n,p,h in spec['rows']:
        data=Path(p).read_bytes()
        check('C%d %s'%(n,Path(p).name),sha(data),h)
        verified[n]=data
    for n,c in spec['pairs']:
        lines=verified[c].decode('utf-8-sig').splitlines()
        check(str(c)+' filled',[l for l in lines if l.startswith('draft sha256 after fill: ')],
              ['draft sha256 after fill: '+sha(verified[n])])
        check(str(c)+' last',lines[-1],'RESULT: PASS')
    print('files',len(verified),'pairs',len(spec['pairs']))
    check('end',sha(Path(__file__).read_bytes()),sys.argv[1])
    print('PASS local sources only')
if __name__=='__main__':
    main()
