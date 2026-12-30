"""PC constructor, no grant, IO of control or transport. Caller provides independently authenticated evidence."""
import sys,hashlib,json
from pathlib import Path
D=Path(__file__).resolve().parent.parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def require(v,k):
    if not v:raise ValueError(k)
def bound(p,h):
    require(p.resolve()==p,'path')
    b=p.read_bytes()
    require(sha(b)==h,'software')
    return b
bound(D/'pack_o.py','a7b4eba7c2c8589fb92c0cd1a9393642ad3604c8f315db0146b2141a89233bdf')
bound(D/'variant'/'render_n.py','5f0508efab8edc7b0c0667dfa6de79bebf501561fc00072311659b7164342b12')
sys.path[:0]=[str(D),str(D/'variant')]
import pack_o, render_n as old
require(Path(pack_o.__file__)==D/'pack_o.py' and Path(old.__file__)==D/'variant'/'render_n.py','module')
END='DT30A1_CONTROL'
def render(*,receipt,receipt_pin,install_pin,control,control_pin,python_pin,grant,generation,confirmed_row,now_ns):
    # Only the coordinator's independently verified row and two independent receipt pins.
    # Structural equality is not authorization. No signature or allocator is implemented here.
    require(type(confirmed_row) is tuple,'confirmed-row')
    meta=dict(control_pin=control_pin,python_pin=python_pin,grant=grant,generation=generation,
              install_pin=install_pin,receipt_pin=receipt_pin,row=list(confirmed_row))
    code=pack_o.core()+b'\n'+bound(D/'install_ready'/'control_clean.py.in','ce7745304b3be37236fdbabdef948097849c0a5d521e09e288cf2f66a84804f6')
    q={'__name__':'pc_validation'}
    exec(compile(code,'<verified-definitions>','exec'),q)
    q['check_row'](meta,now_ns)
    q['proof'](receipt,receipt_pin)
    table=bound(D/'variant'/'SOFTWARE.tsv',q['TABLE'])
    q['spec'](table)
    entry=bound(D/'variant'/'launch_dense.py',q['LAUNCH'])
    q['confirm'](q['original'](entry),control,meta,now_ns)
    full=old.render(q['ROOT'],control,control_pin,python_pin,now_ns).decode('ascii')
    prefix=old.ENV+'\n'
    require(full.startswith(prefix) and old.PYTHON==q['PY'] and old.REL==q['REL'],'header')
    first,second,invoke=full[len(prefix):].splitlines(keepends=True)
    require(first.startswith('printf ') and python_pin in first and q['PY'] in first and
            second.startswith('printf ') and q['LAUNCH'] in second and
            invoke=='exec '+q['PY']+' -IB -X utf8 '+q['ROOT']+'/'+q['ENTRY']+' --supervise '+control_pin+'\n','entrypoint')
    body=code.decode('ascii')+'\nPACKAGE=(\n'
    for data in (table,receipt,control,q['wire'](meta)):
        text=data.hex()
        body+='(\n'+''.join(repr(text[i:i+128])+'\n' for i in range(0,len(text),128))+'),\n'
    body+=')\nraise SystemExit(control_main(PACKAGE))'
    command=pack_o.compile_command(prefix+first,body,END,False)+(second+invoke).encode('ascii')
    pack_o.wrapper_check(command)
    return command
