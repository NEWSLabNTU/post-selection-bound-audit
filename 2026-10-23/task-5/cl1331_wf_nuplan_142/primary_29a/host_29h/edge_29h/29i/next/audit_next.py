"""Bounded audit of the recorded Codex calls and new Python files for NEXT 29I item 3."""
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
    raw = (R/'commands.json').read_bytes()
    check('command manifest',sha256(raw).hexdigest(),
          '123ab3344116afb1ec3065f91701e4e205ca75bf29f5cea37c5574afdd823e1e')
    obj = json.loads(raw)
    check('counts',tuple(len(obj[k]) for k in ('files','commands','add_only','remote','background','artificial')),
          (94,37,13,0,5,15))
    check('missing PC', obj['expected_pc_files_missing'], [])
    for row in obj['commands']:
        n = row['n']
        command = obj['prefix'][row['prefix']]+row['cmd']
        check('command '+str(n), (row['exit'],BAD.findall(command)),(1 if n==30 else 0,[]))
    for name in obj['add_only']:
        check('add '+name,(D.parents[5]/name).resolve().is_relative_to(D),True)
    for row in obj['files']:
        if 1150 <= int(row['key'][1:]) <= 1171:
            local = D.parents[5]/Path(row['path']).relative_to('T5')
            check('output '+row['key'],sha256(local.read_bytes()).hexdigest(),row['hash'])
    for a,b,e,n in (('before','after',1,8),('v2/start','v2/end',0,7)):
        before, after = (lines('records/'+path+'.txt') for path in (a,b))
        check(b+' exit', after[0],'exit='+str(e))
        check(b+' unchanged',(len(before[1:]),before[1:]==after[2:]),(n,True))
    check('deploy',lines('records/deploy_rc.txt')[0],'exit=0')
    check('first error',any('AttributeError' in t and 'Assignment' in t for t in lines('records/cases.txt')),True)
    check('record',lines('records/v2/checked.txt')[-1],'RESULT: PASS')
    check('cases',sum(t.startswith('CASE ') for t in lines('records/v2/checked.txt')),10)
    old,new = lines('cases_next.py'),lines('verify02.py')
    check('same length',len(new),len(old))
    check('edit locations',[n for n,v in enumerate(zip(old,new),1) if v[0]!=v[1]],[94,99,235])
    first,last = ([t.split('\t')[:5] for t in lines(name) if t.strip()] for name in ('PLAN.tsv','records/v2/plan.tsv'))
    check('same criteria',(len(first)-1,first==last),(14,True))
    for name in ('writer29i.py','check_deploy.py','cases_next.py','diagnose.py','verify02.py'):
        tree=ast.parse((D/name).read_bytes())
        hits, other = [], []
        for node in ast.walk(tree):
            if isinstance(node,ast.Call):
                method = getattr(node.func,'attr',getattr(node.func,'id',None))
                if method in PYBAD:
                    hits.append((node.lineno,method))
                if method in DETAIL:
                    other.append((node.lineno,method))
        check(name,hits,[])
        print('manual review',name,sorted(other),file=out)
    print('RESULT: PASS',file=out)


if __name__ == '__main__':
    with (R/'audit.txt').open('x',encoding='utf-8') as out:
        try:
            main()
        except BaseException:
            traceback.print_exc(file=out)
            raise
