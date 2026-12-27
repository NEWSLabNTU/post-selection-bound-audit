"""Local-only receipt intake. One manual invocation per previously unseen interval."""
import hashlib, re, sys, traceback
from datetime import datetime, timedelta
from pathlib import Path
from contextlib import redirect_stdout, redirect_stderr

W = Path(__file__).resolve().parent
T = W.parents[1]
D = T / 'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'
LOOK = '990e1095b3395748accaea282134a53c386d444a7ab5fd72cb34a5fd268652ff'
PREFIX = 'score_gates_lookc_after08_w'
NAME = re.compile(PREFIX + r'(2[67][0-9]{6})[.]txt')
END = re.compile(r'\b(?:AFTER_END|CAUSE_END|CAUSE_EXIT|MERGE_EXIT|JUDGE_EXIT|AFTER_EXIT|RUN_EXIT|AFTER_STOP|CAUSE_STOP|FULL_EXIT|READBACK_EXIT|AFTER08_END|SSH_EXIT)\b')
MARK = re.compile(r'(?i)\b(?:part_\d\d|merge\w*|judge\w*|cause\w*|after\w*|failed|error|exit|stop|refused|wait\w*)\b')

def expect(k, x, y):
    print(k, 'observed', x, 'expected', y, flush=True)
    if x != y:
        raise ValueError(k)

def receipt(p, tag):
    expect('regular file, no link', p.is_file() and not p.is_symlink(), True)
    raw = p.read_bytes()
    print('NEW', tag, hashlib.sha256(raw).hexdigest(), p.relative_to(T), len(raw), 'bytes')
    lines = raw.decode('utf-8-sig').splitlines()
    print('line count', len(lines))
    for i, x in enumerate(lines, 1):
        if i <= 3 or x.startswith(('SSH_EXIT ', 'PC_END ')):
            print('L'+str(i), x)
    expect('same look', lines[2:3], ['SCRIPT_SHA256 '+LOOK])
    expect('observer only', [s.strip() for s in lines if s.startswith('SSH_EXIT ')], ['SSH_EXIT 0'])
    expect('observer end count', lines.count('AFTER08_END'), 1)
    print('station L7', lines[6], 'PC L'+str(len(lines)), lines[-1])
    section = ''
    after = run = False
    term = []
    for i, x in enumerate(lines, 1):
        y = x.strip()
        key = 'L'+str(i)
        if y.startswith('== '):
            section = y[3:].split(' ')[0].lower()
            if section in ('after','cause','readback'):
                print(key, section)
            continue
        if re.fullmatch(r'1636166\s+\d+\s+bash tools/after_prod_s08\.sh', y):
            print(key,'original after', y)
            after = True
        elif re.fullmatch(r'2217286\s+\d+\s+bash run\.sh', y):
            print(key,'original run', y)
            run = True
        elif re.match(r'^\d+\s+\d+\s+.*diag_full_s08\.py ', y) and 'prod_formal_s08.json' in y:
            print(key, 'own PID', y.split()[0], 'diag_full_s08.py prod_formal_s08.json')
        elif y.startswith(('-', 'd')) and section=='cause':
            name = y.split()[-1]
            if re.fullmatch(r'(?i)(?:DIAG64_PART_(?:08|09|10)[.]json|(?:MERGE|JUDGE|CAUSE|RUN|AFTER|DIAG64)[._A-Za-z0-9-]*)', name):
                print(key, 'name in receipt only', name)
        elif y and len(y)<400 and not any(c in y for c in '{}[]') and (
              END.search(y) or (section in ('after','cause') and MARK.search(y) and
              (re.match(r'^(?:20\d\d-\d\d-\d\d[T ]|[A-Z_]+(?:\s|$))', y) or y.lower().startswith(('merge ', 'judge ', 'cause ', 'after '))))):
            print(key, y)
            term.extend((i,k) for k in END.findall(y) if k not in ('AFTER08_END','SSH_EXIT','FULL_EXIT','READBACK_EXIT'))
    print('original after and run PIDs visible in receipt', after, run)
    print('actual terminal fields if present', term)
    if lines[-1].startswith('PC_END '):
        print('conditional +1200 s if observer still has iterations', (datetime.fromisoformat(lines[-1].split()[1])+timedelta(seconds=1200)).isoformat())
    print('A snapshot only. Disappearance is not an exit code.')

def main(cut):
    print('local intake', datetime.now().astimezone().isoformat())
    print('scope', D, NAME.pattern, 'top-level only, strictly after', cut)
    print('script', hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    new = sorted((m[1],p) for p in D.glob(PREFIX+'2???????.txt')
                 if (m:=NAME.fullmatch(p.name)) and m[1] > cut)
    print('new names', [s for s,_ in new])
    if not new:
        print('NO_NEW_RECEIPT. Stop local intake, no inference about original job or iteration count.')
    for tag,p in new:
        receipt(p, tag)
    print('local end', datetime.now().astimezone().isoformat())

if __name__=='__main__':
    cut=sys.argv[1]
    if not re.fullmatch(r'2[67][0-9]{6}',cut) or cut<'26201552':
        raise SystemExit('outside interval')
    with (W/'records'/('after_'+cut+'.txt')).open('x',encoding='utf-8') as f,redirect_stdout(f),redirect_stderr(f):
        try:
            main(cut)
        except Exception:
            traceback.print_exc()
            raise SystemExit(1)
