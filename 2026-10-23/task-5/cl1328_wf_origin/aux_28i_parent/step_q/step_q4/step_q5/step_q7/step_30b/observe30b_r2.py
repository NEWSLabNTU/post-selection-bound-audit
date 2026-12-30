"""Independent local observation. No arguments, no business call and no packet."""
from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from pathlib import Path
import sys, traceback

D=Path(__file__).absolute().parent
PROGRAM='254581b3b9235b51f2a4e45d1aeb57ab85f1ab06d6d972a29ce280f5cdfeb14d'


class Record:
    def __init__(self,stream):
        self.stream=stream
    def __call__(self,key,actual,expected):
        print(key,'expected',expected,'observed',actual,flush=True)
        if type(actual)!=type(expected) or actual!=expected:
            raise ValueError('binding')
    def observe(self,key,*facts):
        print(key,'observed',*facts,flush=True)


def get(out):
    path=D/'anchor30b_r2.py'
    b=path.read_bytes()
    out('adapter-sha256',sha256(b).hexdigest(),PROGRAM)
    g={'__name__':'bound_empty_anchor','__file__':str(path)}
    exec(compile(b,str(path),'exec',dont_inherit=True),g)
    return g


if __name__=='__main__':
    with (D/'records'/'observe30b_r2.txt').open('x',encoding='utf-8',newline='\n') as f:
        with redirect_stdout(f),redirect_stderr(f):
            out=Record(f)
            try:
                out('argv-count',len(sys.argv),1)
                g=get(out)
                g['prepare'](out)
                print('ADMIN_COMPLETE_LOCAL_EMPTY_ONLY',flush=True)
            except BaseException as exc:
                # Never render the path, metadata values, traceback text or environment.
                print('HOLD',type(exc).__name__,
                      [(Path(frame.filename).name,frame.lineno) for frame in traceback.extract_tb(exc.__traceback__)],
                      flush=True)
                if 'g' in globals() and type(exc) is g['Stop']:
                    print('bounded-stage',exc.args[0],flush=True)
                sys.exit(41)
