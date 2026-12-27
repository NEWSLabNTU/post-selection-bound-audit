"""Applies the wrapper's own two word rules to a script before it is sent, without connecting. Usage: precheck.py <script> [...]"""
import importlib.util
import sys
s = importlib.util.spec_from_file_location('w', 'D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py')
w = importlib.util.module_from_spec(s)
s.loader.exec_module(w)
for f in sys.argv[1:]:
    t = open(f, encoding='utf-8').read()
    print(f, 'denied words', w.DENY.findall(t), 'rm', w.RM.findall(t))
