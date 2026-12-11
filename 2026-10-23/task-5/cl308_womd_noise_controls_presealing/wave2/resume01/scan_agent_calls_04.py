# -*- coding: utf-8 -*-
"""Supersedes scan_agent_calls_03.py (kept unchanged) for the same two runs (note 02 r2 B; the reviewer may rule otherwise).

Why, written before this runs: AGENT_SCAN_SEALPREP_wf_bbcdb194-5fd_OUTPUT.txt flagged one call, 'SubagentHandback' by the
synthesis agent (agent-a7bb507fbc655364e): the harness's channel for an agent's final text, the same role StructuredOutput
plays for agents with a schema.  It reads no file and searches nothing; its argument is the agent's own answer.  Change,
applying once: SubagentHandback is treated like StructuredOutput.  Every Read and Grep is still held to the same list.
usage: as scan_agent_calls_03.py
"""
import difflib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent
old = (S / 'scan_agent_calls_03.py').read_text(encoding='utf-8')
a = "ok = name == 'StructuredOutput' or"
b = "ok = name in ('StructuredOutput', 'SubagentHandback') or"
if old.count(a) != 1:
    sys.exit('STOP: change does not apply exactly once')
new = old.replace(a, b)
sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), 'scan_agent_calls_03.py',
                                           'scan_agent_calls_03.py as amended by _04', n=0))
sys.stdout.flush()
exec(compile(new, 'scan_agent_calls_03.py (as amended by _04)', 'exec'),
     {'__name__': '__main__', '__file__': str(S / 'scan_agent_calls_03.py')})
