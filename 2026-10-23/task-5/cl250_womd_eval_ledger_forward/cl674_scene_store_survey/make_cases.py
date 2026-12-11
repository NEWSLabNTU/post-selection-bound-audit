"""CL674 must-fail cases (dispatch section 3, last column): local copies, each with exactly one change.

  v   m_v1_expected.json  first training row: expected converted_v2 name, last character changed          (V1 must fail on that row)
      m_v2_expected.json  first eval expected shard name, last character changed                            (V2 must fail)
      m_v5_server.txt     server output with the df data line (the line after the df header) deleted        (V5 must fail: line count)
  q   m_quote_report.md   report with the last character of quote q04's commit hash changed                 (quote check must flag q04)
usage: python -I -B make_cases.py v <server output> <expected json> <new folder>
       python -I -B make_cases.py q <report md> <quotes manifest> <new folder>
"""
import json
import pathlib
import sys

mode, first, second, folder = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]), pathlib.Path(sys.argv[4])
folder.mkdir(parents=False, exist_ok=False)
notes = {}


def bump(text):
    return text[:-1] + ('1' if text[-1] != '1' else '2')


if mode == 'v':
    expected = json.loads(second.read_text(encoding='utf-8'))
    shard = sorted(expected['training']['rows'])[0]
    old = expected['training']['rows'][shard]['expected_converted_v2_name']
    m1 = json.loads(json.dumps(expected))
    m1['training']['rows'][shard]['expected_converted_v2_name'] = bump(old)
    (folder/'m_v1_expected.json').write_text(json.dumps(m1, indent=1, sort_keys=True) + '\n', encoding='utf-8')
    notes['m_v1'] = dict(shard=shard, change='%s -> %s' % (old, bump(old)))
    old = expected['eval']['expected_converted_names'][0]
    m2 = json.loads(json.dumps(expected))
    m2['eval']['expected_converted_names'][0] = bump(old)
    (folder/'m_v2_expected.json').write_text(json.dumps(m2, indent=1, sort_keys=True) + '\n', encoding='utf-8')
    notes['m_v2'] = dict(change='%s -> %s' % (old, bump(old)))
    raw = first.read_text(encoding='utf-8').replace('\r', '').split('\n')
    header = next(i for i, s in enumerate(raw) if s.startswith('Filesystem'))
    (folder/'m_v5_server.txt').write_text('\n'.join(raw[:header + 1] + raw[header + 2:]), encoding='utf-8')
    notes['m_v5'] = dict(deleted_line=header + 2, text=raw[header + 1][:80])
elif mode == 'q':
    q04 = next(q for q in json.loads(second.read_text(encoding='utf-8')) if q['id'] == 'q04')
    report = first.read_text(encoding='utf-8')
    assert report.count(q04['text']) >= 1
    changed = q04['text'].replace('d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170', 'd4acdb5f5a844744fc85cb2dc3880d7d4a6eb171')
    assert changed != q04['text']
    (folder/'m_quote_report.md').write_text(report.replace(q04['text'], changed), encoding='utf-8')
    notes['m_quote'] = dict(quote='q04', change='commit hash last character 0 -> 1', occurrences=report.count(q04['text']))
(folder/'CASES.json').write_text(json.dumps(notes, indent=1, sort_keys=True, ensure_ascii=False) + '\n', encoding='utf-8')
print(json.dumps(notes, indent=1, ensure_ascii=False))
