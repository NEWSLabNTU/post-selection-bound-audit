"""PC-only check. No loader authorization or site operations."""
from hashlib import sha256
from importlib.util import find_spec
from pathlib import Path
import ast
import json
import sys
import traceback

D=Path(__file__).resolve().parent
T=D.parents[5]
R=D/'records'


def expect(out, name, seen, reference):
    print(name, 'observed', seen, 'expected', reference, file=out, flush=True)
    if seen != reference:
        raise AssertionError(name)


def validate(out):
    def test(n,a,b):
        expect(out,n,a,b)
    rows = {}
    body = {}
    for line in (D/'pins.tsv').read_text(encoding='utf-8').splitlines():
        key, source, pin = line.split('\t')
        raw = (T/source).read_bytes()
        test(key,sha256(raw).hexdigest(),pin)
        rows[int(key[1:])] = source,pin
        body[int(key[1:])] = raw
    test('unique pinned inputs',len(rows),74)
    for n in (1101,1106,1108):
        lines = body[n+1].decode('utf-8-sig').splitlines()
        test('adjacent '+str(n),(lines[-1],'draft sha256 after fill: '+rows[n][1] in lines),
             ('RESULT: PASS',True))
    for line in body[1105].decode('utf-8-sig').splitlines()[:2]:
        name,digest=line.split()
        test(name,sha256((Path.home()/'.codex'/'skills'/name/'SKILL.md').read_bytes()).hexdigest(),digest)
    test('manifest anchor',rows[1150][1],'34d4aad6b6757ea15d1e44764febdcdd1092ad0c0e9c00bbf91454aef9df59d7')
    test('writer anchor',rows[1151][1],'a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e')
    plan, versions = json.loads(body[1150]), json.loads(body[1114])
    test('versions',(plan['versions']['source'],plan['versions']['sha256']),rows[1114])
    test('base count',len(versions),23)
    test('base manifest', {r['role']:(r['source'],r['sha256']) for r in plan['modules']
          if r['origin']=='VERSIONS.json'}, {k:(v['path'],v['sha256']) for k,v in versions.items()})
    by_source = {rows[n][0]:n for n in range(1201,1249)}
    test('all PC origins',sorted(r['source'] for r in plan['modules']),sorted(by_source))
    members={'VERSIONS.json':body[1114]}
    for row in plan['modules']:
        n=by_source[row['source']]
        test('deployment '+row['role'],(row['sha256'],row['member']),
             (rows[n][1],'modules/'+row['module'].replace('.','/')+'.py'))
        members[row['member']]=body[n]
    test('no aliases',tuple(len({r[k] for r in plan['modules']}) for k in ('role','member','module')),
         (48,48,48))
    test('member count',len(members),49)
    for name in ('writer29i.py','check_deploy.py','cases_next.py'):
        ast.parse((D/name).read_bytes(),filename=name,feature_version=(3,9))
    test('Python 3.9 grammar',3,3)
    meta={name:find_spec(name) is not None for name in ('numpy','scipy')}
    print('PC module specs only', meta, 'version',sys.version_info[:3],file=out)
    print('RESULT: PASS',file=out)


if __name__=='__main__':
    with (R/'deploy.txt').open('x',encoding='utf-8') as out:
        try:
            validate(out)
        except BaseException:
            traceback.print_exc(file=out)
            raise
