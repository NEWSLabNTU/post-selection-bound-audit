"""PC-only substitutions. No live dispatcher, actual points, registration or ssh."""
import sys
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import gate
pc,_,_=gate.load_original()
sys.path.insert(0,str(gate.OLD))
import synthetic as s


def forbidden(*a,**kw):
    raise AssertionError('entry forbidden')


def main():
    order=dict(receipt=gate.RECEIPT,configuration=gate.CONFIG,request_sha256=gate.REQUEST,binding=gate.BINDING)
    gate.check_order(order)
    for k,v in order.items():
        for bad in (v[:8],v[:-1]+('1' if v[-1]=='0' else '0'),v.upper(),v+'0'):
            s.reject(gate.check_order,dict(order,**{k:bad}))
    s.reject(gate.check_order,dict(order,other=True))
    s.reject(gate.check_order,{})
    s.reject(gate.rendered,b'x'*gate.SIZE,gate.BINDING)
    with patch.object(gate,'REQUEST',gate.sha(s.SCRIPT)),patch.object(gate,'SIZE',len(s.SCRIPT)),patch.object(gate,'BINDING',s.BIND):
        gate.rendered(s.SCRIPT,s.BIND)
        s.reject(gate.rendered,s.SCRIPT[:-1]+b'X',s.BIND)
        s.reject(gate.rendered,s.SCRIPT,gate.CONFIG)
    with patch.object(s.pc,'receive_once',forbidden),patch.object(gate,'after_handoff',forbidden):
        s.checks()
        for case in ('ok','extra','mismatch','timeout','io','stderr','wrong_acl'):
            s.handoff(case)
    print('SYNTHETIC_ONLY original 6/6, administrative binding matched; negative checks:',s.REJECTS)
    print('Mock file, render, shape, restricted channel and duplicate handling PASS. No receive_once or after_handoff.')


if __name__=='__main__':
    main()
