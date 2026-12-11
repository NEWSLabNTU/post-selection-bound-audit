"""Fills the generated sections of STAGE_B_REPORT.md from stage_b/evidence/stdout.jsonl (the one stage B SSH) and the
local files' SHA-256, so every SHA, check result and source text in the report is the one the server sent."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
V4 = HERE.parent
EV = HERE / 'evidence'
REPORT = V4 / 'STAGE_B_REPORT.md'
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
ROWS = [json.loads(l) for l in (EV / 'stdout.jsonl').read_text(encoding='utf-8').splitlines() if l.startswith('{')]
ROW = {r['kind']: r for r in ROWS}
DK = ROW['devkit_five_places']
SOURCE_OF = {'queries:': ('queries', ['<module>.get_ego_state_for_lidarpc_token_from_db']),
             'ego_state: waypoint': ('ego_state', ['EgoState.waypoint']),
             'ego_state: car_footprint': ('ego_state', ['EgoState.car_footprint']),
             'ego_state: build_from_rear_axle': ('ego_state', ['EgoState.build_from_rear_axle']),
             'waypoint: x': ('waypoint', ['Waypoint.x', 'Waypoint.center']),
             'waypoint: y': ('waypoint', ['Waypoint.y', 'Waypoint.center']),
             'car_footprint: CarFootprint is': ('car_footprint', ['CarFootprint.<class>']),
             'car_footprint: center': ('car_footprint', ['CarFootprint.build_from_rear_axle']),
             'vehicle_parameters:': ('vehicle_parameters', ['VehicleParameters.<class>']),
             'pacifica:': ('vehicle_parameters', ['<module>.get_pacifica_parameters'])}


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def short(path): return path.replace(P, 'P')


def deploy_table():
    lines = ['| 服务器路径 | 字节 | mode | SHA-256 |', '|---|---:|---|---|']
    for f in ROW['code_deployed']['files'] + [ROW['config_written']]:
        lines.append('| `%s` | %s | %s | `%s` |' % (short(f['path']), format(f['size'], ','), f['mode'], f['sha256']))
    return '\n'.join(lines)


def editable():
    out = []
    for e in DK['editable_install']:
        if e.get('mentions_devkit_src'):
            out += ['`%s`：' % short(e['path']), '```text', e['text'].rstrip('\n'), '```']
    return '\n'.join(out)


def devkit_files():
    lines = ['| 处 | 服务器路径 | SHA-256 | 字节 | 登记的定义（行号） |', '|---|---|---|---:|---|']
    for key in ('queries', 'ego_state', 'waypoint', 'car_footprint', 'vehicle_parameters', 'scenario_supplementary'):
        rec = DK['files'][key]
        defs = '；'.join('`%s` %s–%s' % (lab, *d['lines']) if d['source'] else '`%s` 未找到' % lab
                        for lab, d in rec['definitions'].items())
        lines.append('| %s | `%s` | `%s` | %s | %s |' % (key + ('（补充）' if key == 'scenario_supplementary' else ''),
                                                        short(rec['path']), rec['sha256'], format(rec['size'], ','), defs))
    return '\n'.join(lines)


def checks():
    lines = ['| 核对项 | 结果 | 依据的原文（附录 A） |', '|---|---|---|']
    for label, ok in DK['checks'].items():
        key, labs = next(v for k, v in SOURCE_OF.items() if label.startswith(k))
        lines.append('| %s | %s | %s |' % (label.replace('|', '\\|'), '成立' if ok else '**不成立**',
                                           '、'.join('`%s` %s' % (key, l) for l in labs)))
    return '\n'.join(lines)


def pacifica():
    lines = ['| 参数 | 原文字面值 |', '|---|---|']
    for k, v in DK['pacifica'].items():
        if k != 'rear_axle_to_center_computed':
            lines.append('| `%s` | `%s` |' % (k, v))
    lines.append('| （计算）`rear_axle_to_center` | `%s` |' % DK['pacifica']['rear_axle_to_center_computed'])
    return '\n'.join(lines)


def sources():
    out = []
    for key in ('queries', 'ego_state', 'waypoint', 'car_footprint', 'vehicle_parameters', 'scenario_supplementary'):
        rec = DK['files'][key]
        out += ['### %s — `%s`' % (key, short(rec['path'])), '', '文件 SHA-256 `%s`，%s 字节。' % (rec['sha256'], format(rec['size'], ',')), '']
        for lab, d in rec['definitions'].items():
            if d['source'] is None:
                out += ['**`%s`**：未找到（该类无此成员）' % lab, '']
                continue
            out += ['**`%s`**（第 %s–%s 行）' % (lab, *d['lines']), '', '```python', d['source'], '```', '']
    return '\n'.join(out).rstrip('\n')


def table_of(paths, base):
    lines = ['| 文件 | SHA-256 |', '|---|---|']
    for p in paths:
        lines.append('| `%s` | `%s` |' % (p.relative_to(base).as_posix().replace('/', '\\'), sha(p)))
    return '\n'.join(lines)


def main():
    text = REPORT.read_text(encoding='utf-8')
    local = [HERE / n for n in ('remote_stage_b.py', 'run_stage_b.py', 'SERIAL_CONFIG_v4_BOUND.json', 'rehearse_stage_b_wsl.py',
                                'rehearse_stage_b_wsl.out.json', 'test_devkit_checks.py', 'test_devkit_checks.out.json',
                                'fill_stage_b_report.py', 'prereq/stage_b_prereq.py', 'prereq/stage_b_prereq.out.json')]
    evidence = sorted(p for p in EV.iterdir() if p.is_file())
    fills = {'DEPLOY_TABLE': deploy_table(), 'EDITABLE': editable(), 'DEVKIT_FILES': devkit_files(), 'CHECKS': checks(),
             'PACIFICA': pacifica(), 'SOURCES': sources(), 'LOCAL_FILES': table_of(local, V4),
             'EVIDENCE': table_of(evidence, V4)}
    for k, v in fills.items():
        mark = '<!-- %s -->' % k
        assert text.count(mark) == 1, k
        text = text.replace(mark, v)
    REPORT.write_text(text, encoding='utf-8')
    print(json.dumps({'report': str(REPORT), 'sha256': sha(REPORT), 'bytes': REPORT.stat().st_size}))


if __name__ == '__main__':
    main()
