"""Reading only, on 241: what the new waiter of seed 08 and the installed one answer on the real log now. Starts nothing, writes nothing. usage: /usr/bin/python3 -I -B look_s08.py"""
import importlib.util, sys
R = "/home/thsxw/mtr_formal_241/cl1138_gpu1"
for n, p in (("INSTALLED", R + "/s08/pkg/wait_241_s08.py"), ("NEW", R + "/s08_wait_r2/wait_241_s08_r2.py")):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); print("LOOK", n, "|", *m.Wait().look(), flush=True)
