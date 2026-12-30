"""Import the exact API in the original isolated process without local path searching."""
import sys,hashlib,types,zipfile,io

def load(bundle,expected):
    if type(bundle) is not bytes or hashlib.sha256(bundle).hexdigest()!=expected:raise ValueError('bundle')
    if not sys.flags.isolated or not sys.dont_write_bytecode or sys.flags.optimize:raise ValueError('runtime')
    names=('anchor_k','contract_h','order_h','holder_k','admission_k')
    if any(n in sys.modules for n in names):raise ValueError('occupied')
    with zipfile.ZipFile(io.BytesIO(bundle)) as z:
        if len(z.namelist())!=len(set(z.namelist())):raise ValueError('duplicate')
        for n in names:
            m=types.ModuleType(n)
            sys.modules[n]=m
            exec(compile(z.read(n+'.py'),n,'exec',dont_inherit=True),vars(m))
    return sys.modules['admission_k']
