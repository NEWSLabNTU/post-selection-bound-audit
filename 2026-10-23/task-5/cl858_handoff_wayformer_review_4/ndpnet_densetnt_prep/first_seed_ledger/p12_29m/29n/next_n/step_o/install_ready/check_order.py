from pathlib import Path
import sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import issuer_order as a
def eq(n,x,y):
    print(n,'observed',x,'expected',y)
    if x!=y:raise AssertionError(n)
def case(label,expected,at=12,badpin=False,echo=False,receipt=True,change=None):
    body='Action: run\nNDP_INSTALL_ONCE | ND29O-SW01 | ND29O-local | 1 | 241 | 180 | 10 | 20 | '+a.REQUEST+' | example'
    if change:body=body.replace(*change)
    if echo:body='ND29O-SW01'
    raw=body.encode()
    ack=('commit_gate v6 on synthetic\ndraft sha256 after fill: '+a.h(raw)+'\nRESULT: '+('PASS' if receipt else 'REFUSE')).encode()
    try:x=a.binder(raw,ack,'x' if badpin else a.h(raw),a.h(ack),'example',at)
    except ValueError as e:x=str(e)
    eq(label,x,expected)
case('synthetic-only',20)
case('before','window',9)
case('expired','window',20)
case('echo','action',echo=True)
case('wrong external pin','external-pins',badpin=True)
case('receipt','receipt',receipt=False)
case('wrong number','scope',change=(' | 1 |',' | 2 |'))
case('wrong program','scope',change=('example','different'))
case('wrong request','scope',change=(a.REQUEST,'different'))
case('not a launch','action',change=('Action: run','Action: none'))
print('RESULT: PASS')
