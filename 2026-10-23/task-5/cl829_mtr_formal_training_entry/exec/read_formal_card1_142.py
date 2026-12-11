"""Read the explicit physical GPU-1 identity for the unlaunchable nuPlan draft."""

import json

import pc_archive_one as transport


def main():
    records = transport.HERE / 'records/formal_card1_142'
    records.mkdir()
    wrapper = transport.wrapper_at(records)
    body = '''import json, subprocess
raw = subprocess.check_output(['nvidia-smi', '-i', '1', '--query-gpu=index,uuid,name,pci.bus_id,mig.mode.current', '--format=csv,noheader'], text=True)
rows = [[field.strip() for field in row.split(',')] for row in raw.splitlines() if row.strip()]
print('GPU1_BINDING_RAW', json.dumps(rows))
if len(rows) != 1 or len(rows[0]) != 5 or rows[0][0] != '1' or 'A100' not in rows[0][2] or rows[0][4] != 'Disabled':
    raise ValueError('The registered physical GPU 1 is not a whole A100')
print('GPU1_BINDING', json.dumps(dict(zip(('index', 'uuid', 'name', 'pci_bus_id', 'mig'), rows[0])), sort_keys=True))
'''
    result, _ = transport.rpc(wrapper, records, 'read_card1', body, 120)
    raw = (result / 'stdout.txt').read_text(encoding='utf-8')
    print(raw, end='')
    rows = [json.loads(row[len('GPU1_BINDING '):]) for row in raw.splitlines() if row.startswith('GPU1_BINDING ')]
    if len(rows) != 1:
        raise ValueError('The selected card identity is ambiguous')
    with (records / 'card.json').open('x', encoding='utf-8') as handle:
        json.dump(rows[0], handle, sort_keys=True, indent=2)
        handle.write('\n')


if __name__ == '__main__':
    main()
