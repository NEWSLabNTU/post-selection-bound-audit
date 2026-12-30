"""Bounded Codex tool-call scan for 29I. Reads only the captured manifest and local artifacts."""
import ast
import json
import re
import traceback
from hashlib import sha256
from pathlib import Path

D = Path(__file__).resolve().parent
R = D/'records'
BAD = re.compile(r'(?i)(?:^|[;&|{}\s(])((?:rm|ri|del|erase|remove-item|move-item|rename-item|'
                 r'copy-item|set-content|clear-content|rmdir|mv|rd|format-volume|diskpart|'
                 r'stop-process|taskkill|kill|start-process|invoke-expression|invoke-command|'
                 r'curl|wget|ssh|scp|sftp|sudo|git|wsl|ssh_log(?:\.py)?))(?=$|[\s;|}])')
PYBAD = set(('remove unlink rename replace rmtree rmdir truncate chmod chown kill terminate '
             'startfile popen system run Popen check_call check_output connect send sendall '
             'bind socket urlopen eval exec write_bytes write_text').split())


def check(key, actual, expected):
    print(key, 'observed', actual, 'expected', expected, file=out, flush=True)
    if actual != expected:
        raise AssertionError(key)


def main():
    raw = (R/'commands29i.json').read_bytes()
    check('tool manifest',sha256(raw).hexdigest(),
          '8ab3568a966c2e783dfd60b819aa4c3865c03c358b49d2ae4b985a469f31a328')
    obj = json.loads(raw)
    check('counts',tuple(len(obj[k]) for k in ('files','commands','add_only','remote')),
          (44,32,6,0))
    check('missing PC',obj['expected_pc_files_missing'],[])
    check('scope',len(set(f['path'] for f in obj['files'])),44)
    for row in obj['commands']:
        n = row['n']
        command = obj['prefix'][row['prefix']]+row['cmd']
        check('command '+str(n), (row['exit'],BAD.findall(command)),(0,[]))
    for name in obj['add_only']:
        check('add '+name, (D.parents[4]/name).resolve().is_relative_to(D),True)
    for row in obj['files']:
        if 'key' in row and int(row['key'][1:])>=1040:
            local = D.parents[4]/Path(row['path']).relative_to('T5')
            check('output '+row['key'], sha256(local.read_bytes()).hexdigest(),row['hash'])

    before = (R/'before29i.txt').read_text(encoding='utf-8-sig').splitlines()
    after = (R/'after29i.txt').read_text(encoding='utf-8-sig').splitlines()
    check('exit',after[0],'exit=0')
    check('unchanged', (len(before[1:]),before[1:]==after[2:]), (5,True))
    check('record', (R/'cases29i.txt').read_text(encoding='utf-8').splitlines()[-1],
          'RESULT: PASS')
    check('planned rows', len((D/'PLAN29I.tsv').read_text(encoding='utf-8').splitlines())-1,10)
    delta = []
    for name in ('locate29i.py','cases29i.py'):
        text = (D/name).read_text(encoding='utf-8')
        lines = text.splitlines()
        delta.extend(('--- /dev/null','+++ b/'+name,'@@ -0,0 +1,'+str(len(lines))+' @@'))
        delta.extend('+'+line for line in lines)
        tree = ast.parse(text)
        findings = []
        detail = []
        for node in ast.walk(tree):
            if isinstance(node,ast.Call):
                fn = node.func
                method = getattr(fn,'attr',getattr(fn,'id',None))
                if method in PYBAD:
                    findings.append((node.lineno,method))
                if method in ('exec_module','read_bytes','read_text','open'):
                    detail.append((node.lineno,method))
        check('call scan '+name,findings,[])
        print('manual review',name,sorted(detail),file=out)
    check('exact add-only diff',(D/'add29i.diff').read_text(encoding='utf-8').splitlines()==delta,True)
    print('RESULT: PASS',file=out)


if __name__ == '__main__':
    with (R/'audit29i.txt').open('x',encoding='utf-8') as out:
        try:
            main()
        except BaseException:
            traceback.print_exc(file=out)
            raise
