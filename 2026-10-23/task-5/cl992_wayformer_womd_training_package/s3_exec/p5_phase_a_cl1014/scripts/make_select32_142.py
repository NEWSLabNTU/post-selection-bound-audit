"""Build select32_142.sh from select32_142.template.sh: embeds fingerprint.py (as text, exec'd on 142) and the 472
shard-00008 identity rows from records/S2_IDENTITY00008_console.txt (RULE_P4_32_RECORDS.md step 1)."""
import json, pathlib
here = pathlib.Path(__file__).resolve().parent
ids = []
for line in (here.parent / 'records/S2_IDENTITY00008_console.txt').read_text(encoding='utf-8').splitlines():
    if line.startswith('ID '):
        r = json.loads(line[3:])
        if r['sdc_current_valid']:
            ids.append([r['scenario_id'], r['sdc_id']])
assert len(ids) == 472, len(ids)
fp = (here / 'fingerprint.py').read_text(encoding='utf-8')
assert '"""' in fp and 'r"""' not in fp
fp = fp.replace('"""', "'''")  # keep the embedded r\"\"\" string closed; digests are printed of the embedded text
tpl = (here / 'select32_142.template.sh').read_text(encoding='utf-8')
out = tpl.replace('__FP__', fp.rstrip('\n')).replace('__IDS__', json.dumps(ids))
with open(here / 'select32_142.sh', 'w', encoding='utf-8', newline='\n') as h:
    h.write(out)
print('written', len(out))
