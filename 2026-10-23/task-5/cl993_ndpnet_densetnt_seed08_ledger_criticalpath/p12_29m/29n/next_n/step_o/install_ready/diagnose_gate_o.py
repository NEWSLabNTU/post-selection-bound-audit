"""First rejection, fixed non-sensitive categories only. No call to gate or to the logging program."""
import sys,re
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import issue_o as u
p,x=u.p,u.x
user=p.s.owner()
with p.chain(user),p.held(u.section(user),user):
    def first(k):
        return x.read(u.section(user),user,k).decode('utf8','replace').splitlines()
    rows=first('gate.out')
    print('preserved-exit',first('gate.exit')[0]=='1')
    print('error-stream-length',len(first('gate.err')))
    print('gate-lines',len(rows))
    print('original',[(i+1,s) for i,s in enumerate(rows) if re.fullmatch(r'(SUMMARY entries=\d+ refusals=\d+|claims: \d+ \(deferred to executor: \d+\)|flags: \d+|RESULT: (PASS|REFUSE))',s)])
    for i,s in enumerate(rows):
        if re.match(r'(?:line \d+|claim C\d+|P\d+|action |tier |duplicate claim|missing |C\d+ (?:ERROR|REFUSE)|Traceback|[A-Z][a-zA-Z]+Error:)',s):
            tag=re.match(r'(?:line \d+|claim C\d+|P\d+|action |tier |duplicate claim|missing |C\d+ (?:ERROR|REFUSE)|Traceback|[A-Z][a-zA-Z]+Error:)',s).group()
            keys=['without claim','has no claim','typed time','digest','not bound','code assertion','expectation','line reference','status of another','failed','protected','outside T5','No such file','invalid','Permission denied','Access is denied','not defined','cannot import','No module named','not enough values','unpack','WinError','encoding','below minimum','missing','MISMATCH','UNKNOWN KIND','forbidden']
            print('original category',i+1,tag,[w for w in keys if w in s])
    print('match counts',sum(' | MATCH' in s for s in rows),sum(' | NO MATCH' in s for s in rows))
    print('local receipt present',(u.section(user)/u.RC).is_file())
