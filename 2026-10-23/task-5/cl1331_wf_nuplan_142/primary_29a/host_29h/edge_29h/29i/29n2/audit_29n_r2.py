"""Bounded audit of the recorded Codex calls and new Python files for P09 29N, recovery, position observation and 29N2 initialization."""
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


W = D.parent/'29n'
T5 = D.parents[5]
DETAIL.update('fstat fsync write_bytes fdopen close valid emit _place install collect_software mkdir '
              'open read observe current bind run_once head push once acquire reserve'.split())


def content(p):
    return p.read_text(encoding='utf-8-sig').splitlines()


def scan(name,code):
    hits,details=[],[]
    for node in ast.walk(ast.parse(code)):
        if isinstance(node,ast.Call):
            method=getattr(node.func,'attr',getattr(node.func,'id',None))
            if method in PYBAD:
                hits.append((node.lineno,method))
            if method in DETAIL:
                details.append((node.lineno,method))
    check('destructive or external calls '+name,hits,[])
    print('review manual',name,sorted(details),file=out)


def main():
    raw=(R/'commands_29n.json').read_bytes()
    check('scope pin',sha256(raw).hexdigest(),'8ac141b412da7b86f748cb655b2f7b703068d5050cb4dc7773285a1ab3d1ae4c')
    obj=json.loads(raw)
    check('counts',tuple(len(obj[k]) for k in ('commands','files','add_only','fixture_writes','remote')),
          (55,99,29,133,1))
    check('missing prerequisites',obj['expected_pc_files_missing'],[])
    paths={x['key']:T5/x['path'] for x in obj['files']}
    refs={x['key']:x['hash'] for x in obj['files']}
    for v in obj['files']:
        if v['source'] in ('new','own-SSH'):
            check('bound '+v['key'],sha256(paths[v['key']].read_bytes()).hexdigest(),v['hash'])
    for group in ('add_only','fixture_writes'):
        items=[T5/(v if isinstance(v,str) else v['path']) for v in obj[group]]
        check('paths '+group,all((p.is_relative_to(D) or p.is_relative_to(W)) and p.is_file()
              and p.resolve()==p for p in items),True)
    own=[]
    for row in obj['commands']:
        n=row['n']
        cmd=obj['prefix'][row['prefix']]+row['cmd']
        check('command '+str(n),(row['exit'],BAD.findall(cmd)),(1 if n==16 else 0,[]))
        if re.search(r'python\s+-B\s+[^;\s]*ssh_log\.py\s+',cmd):
            own.append((n,cmd))
    check('only SSH',own,[(49,'python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/parent29n2.sh --timeout 90')])
    check('wrapper exit',obj['remote'][0]['transport']['exit_code'],0)
    check('C5882 first refusal',json.loads(paths['C1735'].read_bytes())['cmd'],obj['commands'][15]['cmd'])
    check('pending helper',content(paths['C1774'])[1],'Get-Content -LiteralPath \'D:/Codex/2026-10-23/task-5/cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/mutex29j.py\' -Encoding utf8 -First 100; Select-String -LiteralPath \'D:/Codex/2026-10-23/task-5/cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/reader_edge29h.py\' -Pattern \'^(import |from )\' -Encoding utf8|ForEach-Object {$_.Line}')
    check('restored script',BAD.findall(paths['C1774'].read_text(encoding='utf-8')),[])
    for c1,c2 in [(1701,1702),(1731,1732),(1733,1734),(1747,1748)]:
        c='C'+str(c1)
        report=content(paths[c])
        check('step zero '+c,(report[1],report[-1]),('draft sha256 after fill: '+refs['C'+str(c2)],'RESULT: PASS'))
    for base,tag,count,num,pin in [(W,'29n',18,20,'C1776'),(D,'29n2',10,10,'C1787')]:
        before=content(base/'records'/('before_'+tag+'.txt'))
        after=content(base/'records'/('after_'+tag+'.txt'))
        check('exit '+tag,after[0],'exit=0')
        check('same list '+tag,(len(before)-1,before[1:]==after[2:]),(count,True))
        table=content(base/('PLAN_'+tag.upper()+'.tsv'))[1:]
        check('pinned plan '+tag,(len(table),all(row.split('\t')[2]==refs[pin] for row in table)),(num,True))
        saved=content(base/'records'/('first_'+tag+'.txt'))
        check('observed expected '+tag,all(' observed ' in line and ' expected ' in line
              for line in saved[:-1]) and saved[-1].startswith('PASS '),True)
        print('comparisons',tag,len(saved)-1,'verified in original run',file=out)
    for plan,script,count in [('PLAN_LOCATIONS.tsv','C1782',1),('PLAN_OBSERVE.tsv','C1789',3)]:
        header,*table=lines(plan)
        column=header.split('\t').index('sha256')
        check(plan,(len(table),all(row.split('\t')[column]==refs[script] for row in table)),(count,True))
    for record in ('exit56','rc_before','rc_after'):
        check(record,lines('records/'+record+'.txt')[0],'exit=0')
    check('receipt',lines('records/observe_after.txt')[-1],'OBSERVED_ONLY')
    check('same sending bytes',paths['C1760'].read_bytes().replace(b'\r\n',b'\n')
          ==paths['C1752'].read_bytes(),True)
    meta=json.loads(paths['C1763'].read_bytes())
    check('remote reality',(meta['n'],meta['host'],meta['rc'],meta['request_sha256'],
          meta['stdout_sha256'],meta['stderr_sha256']),(12824,'10.4.42.241',0,
          refs['C1752'],refs['C1761'],refs['C1762']))
    reply=json.loads(paths['C1761'].read_bytes())
    shell=content(paths['C1752'])
    hist=content(paths['C1745'])
    check('same interpreter pin',reply['sha256'] in content(paths['C1759'])[147],True)
    check('same interpreter path',hist[9].split("'")[1]==shell[1].split()[1],True)
    check('same parent',str(Path(hist[4].split("'")[1]).parent.as_posix())
          ==next(x for x in shell if x.startswith('PARENT = ')).split("'")[1],True)
    check('same parent device',str(reply['parent'][0]) in hist[42],True)
    check('neutral result',(reply['state'],reply['absent'],reply['owned_wx']),('OBSERVED_ONLY',True,True))
    print('version, parent, start/end',reply['version'],reply['parent'],meta['start'],meta['end'],file=out)
    check('shell envelope',(shell[0],shell[-1]),('nvidia-smi --help >/dev/null 2>&1 || exit 70',
          'P09_PARENT_29N2'))
    scan('parent29n2.sh body','\n'.join(shell[2:-1]))
    for p,tag,diff,files in [
        (W,'29n','addition.diff',('entry29n.py','probe29n.py','render29n.py')),
        (D,'29n2','initialization.diff',('parent29n2.sh','init29n2.py','make56.py'))]:
        delta=[]
        for name in files:
            code=content(p/name)
            delta.extend(('--- /dev/null','+++ b/'+tag+'/'+name,'@@ -0,0 +1,'+str(len(code))+' @@'))
            delta.extend('+'+l for l in code)
            if name.endswith('.py'):
                scan(name,'\n'.join(code))
        check('diff '+diff,content(p/diff)==delta,True)
    for name in (W/'check_29n.py',D/'check_29n2.py',D/'check_observe.py'):
        scan(name.name,name.read_bytes())
    print('RESULT: PASS',file=out)


if __name__=='__main__':
    with (R/'audit_29n_r2.txt').open('x',encoding='utf-8') as out:
        try:
            main()
        except BaseException:
            traceback.print_exc(file=out)
            raise
