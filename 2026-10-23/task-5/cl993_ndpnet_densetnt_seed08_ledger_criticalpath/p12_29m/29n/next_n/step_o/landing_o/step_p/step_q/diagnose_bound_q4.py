"""Preserve the scope of the first pre-emission stop. No gate, log or control read."""
import hashlib,json,sys,re
from pathlib import Path
D=Path(__file__).resolve().parent
def sha(q):return hashlib.sha256(q.read_bytes()).hexdigest()
def main():
    assert sys.flags.isolated and sys.dont_write_bytecode and __debug__
    assert sha(Path(__file__))==sys.argv[1]
    O=D.parents[2]
    assert sha(O/'private_o.py')=='6a54723a86b539edd8006df663a2c6f34fee65114ab665de5411e02724296314'
    sys.path.insert(0,str(O))
    import private_o as p
    user=p.s.owner()
    root=p.private_root(user)
    support=root.with_name(root.name+'_support')
    safe=support/'control_r4'
    rec=safe/'records'
    with p.held(support,user),p.held(safe,user),p.held(rec,user):
        p.write(rec/'diagnose_bound.pre',p.jsonb(dict(script=sys.argv[1],input='driver.post and v6.exit',purpose='first failure category only')),user)
        with p.held(rec/'driver.post',user,False),p.held(rec/'v6.exit',user,False):
            outcome=json.loads((rec/'driver.post').read_bytes())
            gate=(rec/'v6.exit').read_bytes()
        trace=outcome['stderr']
        selected=[]
        for path,n,f in re.findall('File "([^"]+)", line ([0-9]+), in ([^\\n]+)',trace):
            path=Path(path).name
            if path in ('binding_q.py','active_duty_q4.py','port_p.py','annex_control_q4.py','private_o.py','custody_o.py','seal_o.py'):
                selected.append((path,int(n)))
        last=trace.splitlines()[-1]
        allowed={'ValueError: '+v for v in ('unique','code','slot-time','term','slot','purpose','papers','receipt','business','pins','self','slot-time','time','private-binding','target','access-role','order binding','separate-authority','path-identity','identity','changed')}
        category=last if last in allowed else last.split(':')[0] if last.split(':')[0] in ('OSError','PermissionError','ValueError','TypeError','AssertionError','AttributeError','KeyError','NameError','UnicodeEncodeError') else 'OTHER'
        result=dict(stage=outcome['stage'],gate=gate.decode('ascii'),trace=trace,selected=selected,
                    after=sha(Path(__file__)),driver=outcome['after'],state='no submission at BOUND')
        p.write(rec/'diagnose_bound.post',p.jsonb(result),user)
        assert outcome['stage']=='BOUND' and gate==b'0' and outcome['after']=='bd99dd121ea2d70014c5e6842030123824a7cb0e7aa0c42bc2b5c19a2fcab58f' and sha(Path(__file__))==sys.argv[1]
        print('V6_PASS PRE_ISSUE',category,' '.join('%s:%d'%v for v in selected))
if __name__=='__main__':
    try:main()
    except BaseException:print('STOP RECORD');sys.exit(1)
