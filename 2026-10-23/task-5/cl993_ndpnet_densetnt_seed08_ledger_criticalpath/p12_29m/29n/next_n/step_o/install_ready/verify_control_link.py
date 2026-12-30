"""New PC edge only. No private path, real journal, real grant or program invocation."""
import sys,ast
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path[:0]=[str(D),str(D.parent)]
import handoff_control_o as m
import journal_o as j
from fixture_o import ck,rejected
from verify_control_o import sample,t
def change(raw,k,v):
    obj=j.json.loads(raw)
    obj[k]=v
    return j.wire(obj)
def main():
    # Arbitrary imaginary timestamps and devices, all credentials nonoperative in memory.
    receipt=j.wire(dict(state='SOFTWARE_READ_BACK',manifest='739bc5174f019ff98cec82db701df716cb0fc18f7b8794310046a7271d745231',
        parent=[98,1],root=[98,2],t5=[98,3],files=56,directories=65,bytes=418877))+b'\n'
    key=dict(cell='DenseTNT',purpose='software',attempt='P12_DT_INSTALL_29O01',
             domain='P12_DT_29O_AUDIT01',sequence=1)
    ticket=j.wire(dict(key=key,wrapper=j.BASE,request=j.PIN,release=m.ORDER,timeout=180))
    reg=j.wire(dict(key=key,order=m.ORDER,claims=m.PROOF,wrapper=j.BASE,request=j.PIN,
                    entry=m.ENTRY,host=j.HOST,timeout=180))
    fields={'request.txt':j.sha(b'fiction request'),'meta.json':j.sha(b'fiction meta'),
            'stdout.txt':j.sha(receipt),'stderr.txt':j.sha(b'')}
    row=dict(number=1,exit=0,start='2020-01-01T00:00:00+08:00',end='2020-01-01T00:00:03+08:00',fields=fields)
    keep=j.wire(dict(issued=j.sha(ticket),outer=0,evidence=[row]))
    prior=dict(issued=ticket,registration=reg,wait=b'{"outer":0}',retained=keep,receipt=receipt)
    ck('receipt from retained independent field',m.installation(**prior)==fields['stdout.txt'],True)
    for name,k,b,why in (
        ('wrong first registration','registration',change(reg,'claims','9'*64),'registered'),
        ('wrong software attempt','issued',change(ticket,'key',{**key,'sequence':2}),'issue'),
        ('nonzero wait','wait',b'{"outer":1}','wait'),
        ('wrong retained link','retained',change(keep,'issued','9'*64),'retained'),
        ('second history row','retained',change(keep,'evidence',[row,row]),'single'),
        ('nonzero inner','retained',change(keep,'evidence',[{**row,'exit':1}]),'successful'),
        ('bool exit','retained',change(keep,'evidence',[{**row,'exit':False}]),'successful'),
        ('nonempty errors','retained',change(keep,'evidence',[{**row,'fields':{**fields,'stderr.txt':j.sha(b'x')}}]),'audit'),
        ('different placement','receipt',receipt.replace(b'[98,3]',b'[98,4]'),'receipt-origin')):
        rejected(name,lambda:m.installation(**{**prior,k:b}),why)
    o=sample()
    control=j.wire(o)
    attrs=dict(control=control,control_pin=j.sha(control),python_pin=o['interpreter'],
               grant=o['grant'],generation=o['generation'],
               confirmed_row=('DenseTNT',86400,34359738368,t-100,t+500),now_ns=t)
    cmd=m.prepare(**prior,**attrs)
    body=cmd.split(b"\nPACKAGE=(\n",1)[1].split(b"\nraise SystemExit(control_main(PACKAGE))",1)[0]
    table,rc,data,meta=(bytes.fromhex(x) for x in ast.literal_eval('('+body.decode()))
    ck('same bytes software receipt and control',(rc==receipt,data==control),(True,True))
    r=j.json.loads(meta)
    ck('same independently linked chain',r==dict(install_pin=j.PIN,receipt_pin=fields['stdout.txt'],
       control_pin=j.sha(control),python_pin=o['interpreter'],grant=o['grant'],generation=o['generation'],
       row=list(attrs['confirmed_row'])),True)
    ck('one original supervisor on same control',cmd.count(b' --supervise '+j.sha(control).encode()+b'\n'),1)
    rejected('other generation at handoff',lambda:m.prepare(**prior,**{**attrs,'generation':'8'*64}),'same-generation')
    print('PC RETAINED TO CONTROL LINK PASS. Fiction only. Nothing transmitted.')
if __name__=='__main__':main()
