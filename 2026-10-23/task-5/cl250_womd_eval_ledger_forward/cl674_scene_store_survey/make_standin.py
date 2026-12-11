"""CL674 tool rehearsal only: a synthetic s01 output built from the expected JSON (fake listing, no server data), and a stand-in
report that is just the quotes section, so that both case runners can be exercised before the one read on 241.
usage: python -I -B make_standin.py <expected json> <quotes section md> <new server stand-in> <new report stand-in>
"""
import json
import pathlib
import sys

expected = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
section = pathlib.Path(sys.argv[2]).read_text(encoding='utf-8')
server, report = pathlib.Path(sys.argv[3]), pathlib.Path(sys.argv[4])
for p in (server, report):
    if p.exists():
        print('STOP: output exists')
        sys.exit(2)


def listing(path, names):
    return 'CL674_DIR ' + json.dumps(dict(dir=path, time='standin', count=len(names), entries=[dict(name=n, kind='dir') for n in sorted(names)]))


train = [r['expected_converted_v2_name'] for r in expected['training']['rows'].values()]
lines = ['FAKE NVIDIA-SMI', listing('/mnt/evo/thsxw/womd_train', ['cache_v2', 'converted_v2', 'raw']),
         'CL674_MISSING ' + json.dumps(dict(dir='/mnt/evo/thsxw/womd_train/converted_v1', time='standin')),
         listing('/mnt/evo/thsxw/womd_train/converted_v2', train + ['extra_standin']),
         listing('/mnt/evo/thsxw/womd_eval/formal_v1', ['converted', 'stage0']),
         listing('/mnt/evo/thsxw/womd_eval/formal_v1/converted', expected['eval']['expected_converted_names']),
         'CL674_DF_BEGIN standin',
         'Filesystem         1B-blocks          Used    Available Use% Mounted on',
         '/dev/standin 2000 1000 1000  50% /mnt/evo',
         'CL674_DF_END', '=== end', '', '[ssh_log] #0 host=standin rc=0']
server.write_text('\n'.join(lines) + '\n', encoding='utf-8')
report.write_text('# stand-in report\n\n' + section, encoding='utf-8')
print('stand-ins written')
