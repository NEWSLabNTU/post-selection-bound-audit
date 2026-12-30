"""Bounded audit of the recorded Codex calls and new Python files for P09 ORIGIN 29K item 2."""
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
    raw = (R/'commands_29k.json').read_bytes()
    check('command manifest',sha256(raw).hexdigest(),
          'ec2001df174f788b083e5f5e85b728b434757fe72202149556af30d8c5d38d14')
    obj = json.loads(raw)
    check('counts',tuple(len(obj[k]) for k in ('files','commands','add_only','remote')),
          (27,10,5,0))
    check('missing PC', obj['expected_pc_files_missing'], [])
    names={x['key']:x for x in obj['files']}
    capture=lines('records/step0_29k.txt')
    for idx in range(7):
        value=names['C'+str(1501+idx)]
        check('dispatch '+value['key'],capture[idx],value['hash']+' '+value['path'])
    for start,doc in [(7,'C1502'),(11,'C1504'),(15,'C1506')]:
        check('record '+doc,(capture[start+1],capture[start+3]),
              ('draft sha256 after fill: '+names[doc]['hash'],'RESULT: PASS'))
    for row in obj['commands']:
        command = obj['prefix'][row['prefix']]+row['cmd']
        check('command '+str(row['n']),(row['exit'],BAD.findall(command)),(0,[]))
    for name in obj['add_only']:
        check('add '+name,(Path.cwd()/name).resolve().is_relative_to(D),True)
    for row in obj['files']:
        if row['source']=='new':
            local = Path.cwd()/Path(row['path']).relative_to('T5')
            check('new '+row['key'],sha256(local.read_bytes()).hexdigest(),row['hash'])
    before,after = lines('records/before_29k.txt'),lines('records/after_29k.txt')
    check('script exit',after[0],'exit=0')
    check('pinned before and after',(len(before[1:]),before[1:]==after[2:]),(6,True))
    check('plan size',len(lines('PLAN_29K.tsv'))-1,13)
    seen=lines('records/first_29k.txt')
    check('plan script bindings',set(l.split('\t')[-1] for l in lines('PLAN_29K.tsv')[1:]),{before[1][:64]})
    for prefix in ('CASE ','state ','trace ','claim ','release ','stale ','no more callbacks '):
        check('raw '+prefix,sum(l.startswith(prefix) for l in seen),14)
    check('receipt',seen[-1],'RESULT: PASS')
    delta=[]
    for name in ('cursor29k.py','check_29k.py'):
        code=lines(name)
        if name=='cursor29k.py':
            delta.extend(('--- /dev/null','+++ b/29k/'+name,'@@ -0,0 +1,'+str(len(code))+' @@'))
            delta.extend('+'+l for l in code)
        tree=ast.parse((D/name).read_bytes())
        hits,detail=[],[]
        for node in ast.walk(tree):
            if isinstance(node,ast.Call):
                method=getattr(node.func,'attr',getattr(node.func,'id',None))
                if method in PYBAD:
                    hits.append((node.lineno,method))
                if method in DETAIL or method in ('acquire','install','take','run_once','push','close','start','join','read','reserve','_head','_convert','Thread','next'):
                    detail.append((node.lineno,method))
            elif isinstance(node,ast.Delete):
                detail.append((node.lineno,'delete local '+ast.dump(node.targets[0])))
        check('calls '+name,hits,[])
        print('review by line',name,sorted(detail),file=out)
    check('equivalent addition',lines('cursor29k.diff')==delta,True)
    print('RESULT: PASS',file=out)


if __name__=='__main__':
    with (R/'audit_29k.txt').open('x',encoding='utf-8') as out:
        try:
            main()
        except BaseException:
            traceback.print_exc(file=out)
            raise
