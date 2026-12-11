"""Diagnostic for the differing item of records/s19_rederive_agents_1.txt: the step table's lines that mention the tempfile fallback.
Raw lines only; judges nothing."""
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
for i, x in enumerate((H / 'records/s19_step_table_final.md').read_text(encoding='utf-8').splitlines(), 1):
    if any(k in x for k in ('K1', 'tempfile', 'START_R3', 'formal_tmp 写不进', '回退')):
        print('STEP %d: %s' % (i, x[:400]))
