"""CL739 supplement 09 test stand-in (not part of the pipeline): r4's in-process time limit (threading.Timer calling
_thread.interrupt_main) around one C call that holds the GIL (catastrophic regular-expression backtracking).
Used by P33 as a must-fail case: launched like the real chain, it does not end at its 2 s limit."""
import _thread
import re
import sys
import threading

sys.stderr.write('[cl739] section 3 start (stand-in)\n')
sys.stderr.flush()
t = threading.Timer(2.0, _thread.interrupt_main)
t.daemon = True
t.start()
try:
    re.match(r'(a+)+$', 'a' * 64 + 'b')
except KeyboardInterrupt:
    sys.stderr.write('[cl739] stand-in interrupted\n')
    sys.exit(5)
