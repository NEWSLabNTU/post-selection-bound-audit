"""Load the reviewed public code in the original authenticated, isolated interpreter.
No executable main and no file lookup. The caller supplies the independently checked software bytes.
"""
import hashlib,io,sys,types,zipfile

def load(bundle,expected_sha256):
    if type(bundle) is not bytes or hashlib.sha256(bundle).hexdigest()!=expected_sha256:
        raise ValueError('software')
    if not sys.flags.isolated or not sys.dont_write_bytecode or sys.flags.optimize:
        raise ValueError('isolation')
    names=('step_30h_origin','step_30h_06','step_30j')
    if any(n.split('.')[0] in names for n in sys.modules):
        raise ValueError('occupied')
    with zipfile.ZipFile(io.BytesIO(bundle)) as z:
        if len(set(z.namelist()))!=len(z.namelist()):raise ValueError('duplicate')
        for n in names:
            m=types.ModuleType(n)
            m.__path__=[]
            m.__package__=n
            sys.modules[n]=m
        for p,f in ((0,'contract_h'),(0,'order_h'),(0,'request_h'),(1,'acceptance06'),
                    (2,'contract_h'),(2,'projection_j'),(2,'order_h'),(2,'holder_j'),(2,'admin_j')):
            n=names[p]
            k=n+'.'+f
            data=z.read(n+'/'+f+'.py')
            m=types.ModuleType(k)
            m.__package__=n
            sys.modules[k]=m
            setattr(sys.modules[n],f,m)
            exec(compile(data,k,'exec',dont_inherit=True),vars(m))
    return sys.modules['step_30j.holder_j'],sys.modules['step_30j.admin_j']
