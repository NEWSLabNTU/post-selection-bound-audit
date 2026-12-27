"""own1.py with folders that vanish or are in use while another test runs on D: named and passed over."""
import os
t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'own1.py'), encoding='utf-8').read()
a = """        with os.scandir(todo.pop()) as it:
            for e in it:
                s = e.stat(follow_symlinks=False)
"""
b = """        x = todo.pop()
        try: it = list(os.scandir(x))
        except OSError as e: print('passed over', x[4:], type(e).__name__); continue
        if 1:
            for e in it:
                try: s = e.stat(follow_symlinks=False)
                except OSError: continue
"""
assert t.count(a) == 1
t = t.replace(a, b)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'own3.py'), 'w', encoding='utf-8', newline='\n').write(t)
