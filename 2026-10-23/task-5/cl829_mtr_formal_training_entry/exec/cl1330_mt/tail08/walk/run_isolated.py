"""Test only. PY -IB run_isolated.py SCRIPT|- ARGS. Loads the stand-in, then runs the program as __main__."""
import sys,os,runpy
here=os.path.dirname(os.path.abspath(__file__))
sys.path[:]=[p for p in sys.path if os.path.normcase(os.path.abspath(p or '.'))!=os.path.normcase(here)]
sys.path.insert(0,os.path.join(here,'site'))
import posix_on_pc
sys.path.pop(0)
script,*args=sys.argv[1:]
if script=='-':
    source=sys.stdin.buffer.read()
    sys.argv=['-',*args]
    exec(compile(source,'<stdin>','exec'),{'__name__':'__main__','__builtins__':__builtins__})
else:
    sys.argv=[script,*args]
    runpy.run_path(script,run_name='__main__')
