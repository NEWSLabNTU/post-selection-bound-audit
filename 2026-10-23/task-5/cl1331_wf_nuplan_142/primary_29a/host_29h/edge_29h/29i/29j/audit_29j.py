"""P09 29J. Codex command snapshot scanner and same-byte repair audit."""
import ast
import json
import re
import traceback
from hashlib import sha256
from pathlib import Path

D = Path(__file__).resolve().parent
R = D/'records'
BAD = re.compile(r'(?im)(?:^|[;|&{(])\s*((?:rm|ri|del|erase|remove-item|move-item|rename-item|'
                 r'copy-item|set-content|clear-content|rmdir|mv|rd|format-volume|diskpart|'
                 r'stop-process|taskkill|kill|start-process|invoke-expression|invoke-command|'
                 r'curl|wget|ssh|scp|sftp|sudo|git|wsl|ssh_log(?:\.py)?))(?=$|[\s;|}])')
PYBAD = set(('remove unlink rename rmtree rmdir truncate chmod chown kill terminate '
             'startfile popen system Popen check_call check_output connect send sendall '
             'socket urlopen eval write_bytes write_text').split())
DETAIL = set(('exec exec_module open mkdir stat iterdir read_bytes read_text compile replace '
              'run load use lookup begin enter emit write release create').split())


def check(key, actual, expected):
    print(key, 'observed', actual, 'expected', expected, file=out, flush=True)
    if actual != expected:
        raise AssertionError(key)


def lines(file):
    return (D/file).read_text(encoding='utf-8-sig').splitlines()


def main():
    raw = (R/'commands_29j.json').read_bytes()
    check('command snapshot',sha256(raw).hexdigest(),'fc0c939ce3f8e7952ca2e15c56153c0244ca2559fec2eaa6cfaab793c875e818')
    obj = json.loads(raw)
    check('counts',tuple(len(obj[k]) for k in ('files','commands','add_only','remote')),
          (94,30,6,0))
    check('missing PC', obj['expected_pc_files_missing'], [])
    for row in obj['commands']:
        command = obj['prefix'][row['k']]+row['cmd']
        check('command '+str(row['n']),(row['exit'],BAD.findall(command)),(1 if row['n']==3 else 0,[]))
    for group in obj['add_only']:
        for name in group['files']:
            check('add '+name,(Path.cwd()/name).resolve().is_relative_to(D),True)
    for row in obj['files']:
        if row['operation'].startswith('new'):
            local = Path.cwd()/Path(row['path']).relative_to('T5')
            check('new '+local.name,sha256(local.read_bytes()).hexdigest(),row['sha256'])
    stop=json.loads((R/'first_stop_29j.json').read_bytes())
    old, = lines('records/source_lookup_v1.ps1')
    new, = lines('records/source_lookup_v2.ps1')
    check('original helper',old==stop['steps'][2]['cmd'],True)
    check('rename only',(old.count('$host'),new==old.replace('$host','$p09HostSource')),(2,True))
    check('retained diff',lines('records/lookup.diff')==['--- source_lookup_v1.ps1',
           '+++ source_lookup_v2.ps1','@@ -1 +1 @@','-'+old,'+'+new],True)
    check('helper command heads',BAD.findall(new),[])
    lookup=lines('records/lookup_v2.txt')
    approved={s['path']:s['sha256'] for s in obj['files']}
    for row in lookup[:29]:
        pin, path=row.split(' ',1)
        check(path,pin,approved[path.replace(chr(92),'/')])
    check('version lines',[r.split(' ',1)[0] for r in lookup[29:31]],['research-core','research-analysis'])
    check('skills',[r.split(' ',1)[1] for r in lookup[29:31]],[r[:64] for r in lookup[27:29]])
    check('prior witness',lookup[-2],'RESULT: PASS')
    records=lines('records/locations_29j.txt')
    check('static manifest and sources',sum(s.startswith('SOURCE ') for s in records),62)
    check('static location exit',lines('records/locations_rc.txt')[-1],'exit=0')
    before,after=lines('records/before_live.txt'),lines('records/after_live.txt')
    check('exit',after[0],'exit=0')
    check('pre/post',(len(before[1:]),before[1:]==after[2:]),(5,True))
    check('plan',len(lines('PLAN_29J.tsv'))-1,11)
    seen=lines('records/first_live.txt')
    check('cases',sum(s.startswith('CASE ') for s in seen),13)
    check('first outcome',seen[-1],'RESULT: PASS')
    for name in ('locations_29j.py','live29j.py','check_live29j.py'):
        tree=ast.parse((D/name).read_bytes())
        hits,detail=[],[]
        for node in ast.walk(tree):
            if isinstance(node,ast.Call):
                method=getattr(node.func,'attr',getattr(node.func,'id',None))
                if method in PYBAD:
                    hits.append((node.lineno,method))
                if method in DETAIL or method in ('deliver','convert'):
                    detail.append((node.lineno,method))
            if isinstance(node,ast.Delete):
                detail.append((node.lineno,ast.dump(node)))
        check('calls '+name,hits,[])
        print('review by line',name,sorted(detail),file=out)
    print('RESULT: PASS',file=out)


if __name__=='__main__':
    with (R/'audit_29j.txt').open('x',encoding='utf-8') as out:
        try:
            main()
        except BaseException:
            traceback.print_exc(file=out)
            raise
