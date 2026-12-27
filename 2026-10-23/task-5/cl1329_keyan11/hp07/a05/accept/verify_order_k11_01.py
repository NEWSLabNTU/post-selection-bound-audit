"""PC only. Research 11. Runs verify_order29.py (research 10's PC simulation, bound to the a05 files by bind05.py)
on Windows Python, where the Unix-only modules that the 241 files import at load time do not exist.
The stand-ins hold names only; any call into them raises, so a path that would really use them fails loudly.
Run from T5:  python -I -B cl1329_keyan11/hp07/a05/accept/verify_order_k11_01.py
"""
import runpy, sys, types


class Absent(types.ModuleType):
    def __getattr__(self, name):
        if name.startswith('__'):
            raise AttributeError(name)
        if name.isupper():
            return 0

        def refuse(*a, **k):
            raise RuntimeError('stand-in for %s.%s was called' % (self.__name__, name))
        return refuse


for n in ('resource', 'fcntl', 'pwd', 'grp'):
    try:
        __import__(n)
    except ImportError:
        sys.modules[n] = Absent(n)
        print('stand-in module', n)
runpy.run_path('cl1329_keyan11/hp07/a05/accept/verify_order29.py', run_name='__main__')
