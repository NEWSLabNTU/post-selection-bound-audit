"""CL v0.98 note 5d0f2669... part one, local: the five approved entries from the bound T1 stdout, a new config, and an offline reclassification of the retrieved issues.  No network.  The original config, report and the server's rc 9 stay as they are.
Offline only: this is not a passed server T1; T2 opens with the same table on the server."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'rev7' / 'src'))
sys.dont_write_bytecode = True
import entry_env  # noqa: E402

FILES = HERE.parent / 'route_a' / 'evidence' / 't0t1_r2' / 'offline_judge_01' / 'files'
STDOUT_SHA = 'd25d693bcee342489b2b3aadcd0718066b72f43f338cb3d84a5a8a6f211371e0'
CONFIG_SHA = 'c37be1b446ab0e1ac03443e326cdd2945dc6283844ae4e5d68187b8b8d58728f'
# What the note states for each observation; the path itself comes from the stdout, as the note says.
NOTE = (('metadata_missing', 'lightning_fabric', '/site-packages/lightning_fabric/__init__.py', '548300ef35a4c4cfde13441afe22592a90caf89bee6030595bc299d267916835', '2.6.6', None),
        ('version_attribute_missing', 'metadrive', '/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py', 'ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524', None, '0.4.3'),
        ('outside_purelib', 'metadrive', '/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py', 'ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524', None, None),
        ('version_attribute_missing', 'scenarionet', '/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py', '9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228', None, '0.0.1'),
        ('outside_purelib', 'scenarionet', '/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py', '9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228', None, None))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def raw_issues(stdout):
    report = json.loads([l for l in stdout.decode('utf-8').splitlines() if l.startswith('{')][-1])
    return report['environment']['raw_issues']


def build_entries(issues):
    """One entry per note row, its path taken from the issue it names.  A row with no matching issue, or a value the note and the issue disagree on, stops this: nothing is filled in."""
    entries = []
    for kind, module, path_end, digest, attribute, metadata in NOTE:
        rows = [i for i in issues if i['kind'] == kind and i['module'] == module]
        if len(rows) != 1:
            raise ValueError('%s %s: %d issues' % (kind, module, len(rows)))
        issue = rows[0]
        if not issue['real_path'].endswith(path_end) or issue['sha256'] != digest:
            raise ValueError('%s %s: the note and the stdout differ' % (kind, module))
        entry = {'kind': kind, 'module': module, 'real_path': issue['real_path'], 'sha256': digest}
        if kind in entry_env.VERSION_KINDS:
            if (issue['version_attribute'], issue['metadata_version']) != (attribute, metadata):
                raise ValueError('%s %s: version fields differ' % (kind, module))
            entry.update(version_attribute=attribute, metadata_version=metadata)
        entries.append(entry)
    problem = entry_env.approved_entry_problem(entries)
    if problem:
        raise ValueError(problem)
    return entries


def reclassify(issues, entries):
    result = entry_env.evaluate_environment(issues, entries)
    return {'raw_issues': len(result['raw_issues']), 'matched': len(result['matched']), 'unmatched': result['unmatched'], 'unused_approved_entries': result['unused_approved_entries'],
            'matched_rows': [{k: r[k] for k in ('kind', 'module', 'real_path', 'sha256')} for r in result['matched']]}


def main():
    stdout, config = (FILES / 't1.stdout').read_bytes(), (FILES / 't1_config.json').read_bytes()
    if sha(stdout) != STDOUT_SHA or sha(config) != CONFIG_SHA:
        raise SystemExit('a bound input differs')
    issues = raw_issues(stdout)
    entries = build_entries(issues)
    result = reclassify(issues, entries)
    if result['matched'] != 5 or result['raw_issues'] != 5 or result['unmatched'] or result['unused_approved_entries']:
        raise SystemExit('the reclassification did not give five exact matches: %s' % result)
    table = (json.dumps(entries, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8')
    (HERE / 'APPROVED_ENVIRONMENT_EXCEPTIONS.json').write_bytes(table)
    doc = json.loads(config.decode('utf-8'))
    doc['fields']['approved_environment_exceptions']['value'] = entries
    doc['status'] = 'T1_CONFIG_WITH_APPROVED_ENTRIES_OFFLINE_ONLY'
    doc['notice'] = 'The T1R2 config with the five entries of note 5d0f2669...: for the offline reclassification.  It was never run; the server T1 stays rc 9.'
    new = (json.dumps(doc, sort_keys=True, ensure_ascii=False, indent=1) + '\n').encode('utf-8')
    (HERE / 't1_config_with_entries.json').write_bytes(new)
    out = dict(result, scope='offline, on the retrieved issues; not a server T1 and not a pass of one; the server result stays rc 9', input_stdout_sha256=STDOUT_SHA, input_config_sha256=CONFIG_SHA, table_sha256=sha(table), new_config_sha256=sha(new))
    (HERE / 'OFFLINE_RECLASSIFICATION.json').write_bytes((json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8'))
    print(json.dumps({k: out[k] for k in ('raw_issues', 'matched', 'unmatched', 'unused_approved_entries', 'table_sha256', 'new_config_sha256')}, indent=1))


if __name__ == '__main__':
    main()
