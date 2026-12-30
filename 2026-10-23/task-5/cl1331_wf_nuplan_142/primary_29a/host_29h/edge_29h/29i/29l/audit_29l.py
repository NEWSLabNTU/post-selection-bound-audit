"""Bounded audit of the recorded Codex calls and new Python files for P09 RESERVATION 29L item 2."""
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
PYBAD = set(('remove unlink rename rmtree rmdir truncate chmod chown kill terminate _exit '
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
    raw = (R/'commands_29l.json').read_bytes()
    check('command manifest',sha256(raw).hexdigest(),
          '59a41ff86330f55a454248edc8010743a944204f7f1894cae486673ac92f762f')
    obj = json.loads(raw)
    check('counts',tuple(len(obj[k]) for k in ('files','commands','add_only','remote')),
          (35,14,5,0))
    check('missing PC', obj['expected_pc_files_missing'], [])
    names={x['key']:x for x in obj['files']}
    capture=lines('records/step0_29l.txt')
    for idx in range(16):
        value=names['C'+str(1601+idx)]
        check('dispatch '+value['key'],capture[idx if idx<2 else idx+6],
              value['hash']+' '+value['path'])
    for first,last,doc in [(3,6,'C1602'),(25,27,'C1611')]:
        check('receipt '+doc,(capture[first],capture[last]),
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
    before,after = lines('records/before_29l.txt'),lines('records/after_29l.txt')
    check('script exit',after[0],'exit=0')
    check('pinned before and after',(len(before[1:]),before[1:]==after[2:]),(7,True))
    check('plan size',len(lines('PLAN_29L.tsv'))-1,8)
    seen=lines('records/first_29l.txt')
    check('plan script bindings',set(l.split('\t')[-1] for l in lines('PLAN_29L.tsv')[1:]),{before[1][:64]})
    check('receipt',seen[-1],'RESULT: PASS')
    check('checks',sum(' observed ' in x and ' expected ' in x for x in seen),32)
    for prefix in ('B binding ','B principal ','B contend ','B inside ','B spent ',
                   'A revoked ','A gap ','B crash '):
        check('result '+prefix,sum(l.startswith(prefix) for l in seen),1)
    check('status',(seen[29],seen[31],seen[32]),('A planned exit observed 23 expected 23',
          'B normal exit observed 0 expected 0','child stderr bytes observed 0 expected 0'))
    check('fixture scope',len(obj['created_dirs']),7)
    check('one entry file',sum('python -IBS' in c['cmd'] for c in obj['commands']),1)
    delta=[]
    for name in ('reservation29l.py','check_29l.py'):
        code=lines(name)
        if name=='reservation29l.py':
            delta.extend(('--- /dev/null','+++ b/29l/'+name,'@@ -0,0 +1,'+str(len(code))+' @@'))
            delta.extend('+'+l for l in code)
        tree=ast.parse((D/name).read_bytes())
        hits,detail=[],[]
        for node in ast.walk(tree):
            if isinstance(node,ast.Call):
                method=getattr(node.func,'attr',getattr(node.func,'id',None))
                if method in PYBAD:
                    hits.append((node.lineno,method))
                if method in DETAIL or method in ('acquire','install','take','run_once','push','close','start','join','read','reserve','_head','_convert','Thread','next','observe','once','stable','head','locking','wait','short'):
                    detail.append((node.lineno,method))
            elif isinstance(node,ast.Delete):
                detail.append((node.lineno,'delete local '+ast.dump(node.targets[0])))
        planned = sorted([(169,'_exit'),(231,'Popen')]+[(i,'send') for i in
                          (88,103,150,167,203,226)]) if name=='check_29l.py' else []
        check('calls '+name,sorted(hits),planned)
        if planned:
            check('send is pipe only',code[51:53],['def send(*parts):','    print(json.dumps(parts),flush=True)'])
            check('child invocation',code[231].strip(),
                  "[sys.executable,'-IBS','-X','utf8',str(Path(__file__).resolve()),'manual'],")
            check('planned exit',code[168].strip(),'os._exit(23)')
        print('review by line',name,sorted(detail),file=out)
    check('equivalent addition',lines('reservation29l.diff')==delta,True)
    print('RESULT: PASS',file=out)


if __name__=='__main__':
    with (R/'audit_29l.txt').open('x',encoding='utf-8') as out:
        try:
            main()
        except BaseException:
            traceback.print_exc(file=out)
            raise
