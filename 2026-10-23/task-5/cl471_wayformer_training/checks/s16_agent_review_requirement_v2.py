"""Supersedes s16_agent_review_requirement_v1.py.  Why: v1's list lacked CL471 supplements 01-04 (its docstring said 01-03: wrong, 04 was
missing too).  Their paths come from records/s16_supplement_paths.txt.  Change: those four files are added; same pattern, nothing removed.
v1's output is kept.  Prints lines to be read; decides nothing.  No search: named files only."""
import pathlib
import re

here = pathlib.Path(__file__).resolve().parent
src = (here / 's16_agent_review_requirement_v1.py').read_text(encoding='utf-8')
T = here.parent.parent
FILES = re.findall(r"'([a-z0-9_]+/[^']+\.md)'", src)
assert len(FILES) == 13
FILES += ['cl472_dispatches_2205/PROMPT_CL471_SUPPLEMENT_01.md',
          'cl476_vpn_reconnect/PROMPT_CL471_SUPPLEMENT_02_vpn_reconnect.md',
          'cl481_wayformer_ddp/PROMPT_CL471_SUPPLEMENT_03_ddp_test.md',
          'cl497_gates_1839/PROMPT_CL471_SUPPLEMENT_04_launch_preconditions.md']
pattern = re.compile(r'代理|审读|多代理|工作流|subagent|agent review|orchestration|workflow', re.I)
hits = 0
for rel in FILES:
    for n, line in enumerate((T / rel).read_text(encoding='utf-8').replace('\r', '').split('\n'), 1):
        if pattern.search(line):
            hits += 1
            print('%s:%d: %s' % (rel, n, line.strip()))
print('AGENT_LINES files=%d lines=%d' % (len(FILES), hits))
