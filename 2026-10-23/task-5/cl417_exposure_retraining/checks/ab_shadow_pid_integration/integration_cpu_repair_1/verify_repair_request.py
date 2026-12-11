"""Exercise actual mount, client emission and runner parsing before the only send."""

import ast
import base64
from contextlib import contextmanager, redirect_stderr, redirect_stdout
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import runpy
import sys
from types import SimpleNamespace


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
REMOTE = '/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-cpu-fix1'
BOOT = 'aaaaaaaa-bbbb-1234-1234-000000000001'
UID = 1000090
NS = {'pid': 'pid:[20]', 'mnt': 'mnt:[21]', 'net': 'net:[22]'}
CG = '0::/fixture.scope\n'
PEER = {'pid': 6321, 'ticks': 88, 'boot': BOOT, 'directory_uid': UID, 'uids': [UID] * 4, 'namespace': NS['pid'],
        'nspid': [6321, 2], 'sid': 6321, 'nssid': [6321, 2], 'cgroup': CG, 'attempt': REMOTE.rsplit('/', 1)[1]}
SCHEMA = {'live_namespaces': NS, 'host_pid_view': 'pid:[10]', 'private_pid_view': NS['pid'], 'cgroup_record': CG, 'boot_id': BOOT}
LOWER = '40 22 0:15 / /proc rw - proc proc rw'
ACTIVE = '41 40 0:16 / /proc rw - proc proc rw'
ROWS = LOWER + '\n' + ACTIVE + '\n'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def equal(item, observed, expected):
    print(json.dumps({'item': item, 'observed': observed, 'expected': expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise SystemExit(1)


def remote_request_cases():
    manifest = json.loads((HERE / 'FROZEN_CPU_REPAIR_1.json').read_bytes())
    request = (HERE / manifest['request']).read_bytes()
    original = (HERE.parent / 'integration_cpu_stage_r3/CL417_AB_CPU_STAGE_241.sh').read_bytes()
    head, sub = request.split(b"<<'CL417_CPU_STAGE_PY'\n", 1)
    old_head, old_sub = original.split(b"<<'CL417_CPU_STAGE_PY'\n", 1)
    src, trailer = sub.rsplit(b'CL417_CPU_STAGE_PY\n', 1)
    old_src = old_sub.rsplit(b'CL417_CPU_STAGE_PY\n', 1)[0]
    root, encoded, table_pin, prep_pin, runner_pin, _ = ast.literal_eval(ast.parse(src).body[0].value)
    _, old_encoded, *_ = ast.literal_eval(ast.parse(old_src).body[0].value)
    raw = {name: base64.b64decode(payload, validate=True) for name, payload in encoded.items()}
    old_raw = {name: base64.b64decode(payload, validate=True) for name, payload in old_encoded.items()}
    equal('request identity and unchanged GPU/account preamble',
          [sha(request), root, head == old_head, trailer.decode()], [manifest['request_sha256'], REMOTE, True, ''])
    equal('unchanged supervisor, RPC, exit and policy roles', sorted(k for k in raw if raw[k] == old_raw[k]),
          sorted(manifest['retained_original_roles']))
    equal('each invariant original role digest', {key: sha(raw[key]) for key in manifest['retained_original_roles']},
          manifest['retained_original_roles'])
    equal('CPU parent is guarded but never created', b'path.mkdir(' in src, False)
    equal('current table / preparation / runner pins', [table_pin, prep_pin, runner_pin], [sha(raw[key]) for key in
           ('control/cpu_stage_roles.json', 'control/prepare_scope.json', 'control/site_runner.py')])
    table = json.loads(raw['control/cpu_stage_roles.json'])
    equal('all role actual SHA and size', sorted((role['role'], len(raw[role['role']]), sha(raw[role['role']])) for role in table['roles']),
          sorted((role['role'], role['bytes'], role['sha256']) for role in table['roles']))
    equal('write cap computed from regular stage contents', [sum(map(len, raw.values())), table['maximum_regular_file_bytes']],
          [manifest['staged_regular_bytes'], manifest['maximum_regular_file_bytes']])
    wrapper = ROOT / 'cl131_post_seed2_tools/phase_b/ssh_log.py'
    rules = runpy.run_path(str(wrapper))
    equal('exact wrapper guards and limits', [sha(wrapper.read_bytes()), bool(rules['DENY'].search(request.decode())
          or rules['RM'].search(request.decode())), manifest['prepare_seconds'], manifest['remote_seconds'], manifest['ssh_seconds']],
          [manifest['wrapper_sha256'], False, 90, 150, 175])
    equal('one authorised wrapper command retained', manifest['argv'], ['python', 'cl131_post_seed2_tools/phase_b/ssh_log.py',
          '10.4.42.241', '--script', (HERE / manifest['request']).relative_to(ROOT).as_posix(), '--timeout', '175'])


def fixture_client(mountinfo, fdinfo):
    # Actual main() emits the exact streams. Linux-sourced observations and only those are substituted.
    module = runpy.run_path(str(HERE / 'cpu_client.py'))
    program = module['main']
    state = program.__globals__
    raw_paths = {'/proc/self/mountinfo': mountinfo, '/proc/self/fdinfo/8': fdinfo, '/proc/self/uid_map': '0 0 1\n'}

    class FakePath(PurePosixPath):
        def read_text(self):
            return raw_paths[str(self)]

        def read_bytes(self):
            return json.dumps(SCHEMA).encode()

        def stat(self):
            return SimpleNamespace(st_dev=2065, st_ino=357)

    def link(path):
        if path == '/proc/self':
            return '2'
        return NS[str(path).rsplit('/', 1)[1]]

    class Bridge:
        def __init__(self, root):
            self.cgroup = CG
            self.ask({'op': 'hello'})

        def ask(self, doc):
            if doc['op'] == 'rows':
                raise ValueError('empty or oversized host identity reply')
            return {'peer': PEER, 'witness': {'pid': 6311, 'boot': BOOT}}

    @contextmanager
    def gate(root):
        yield

    state.update(Path=FakePath, sys=SimpleNamespace(argv=['cpu_client.py', REMOTE], stderr=sys.stderr),
                 os=SimpleNamespace(getpid=lambda: 2, getuid=lambda: UID, readlink=link,
                                    open=lambda *_: 8, close=lambda _: None, path=SimpleNamespace(lexists=lambda _: False),
                                    O_RDONLY=0, O_DIRECTORY=0, O_CLOEXEC=0, O_NOFOLLOW=0),
                 runpy=SimpleNamespace(run_path=lambda path: {'Bridge': Bridge, 'launch_gate': gate}))
    out, err = io.StringIO(), io.StringIO()
    state['sys'].stderr = err
    with redirect_stdout(out), redirect_stderr(err):
        try:
            program()
            rc = 0
        except ValueError as exc:
            module['diagnostic']('CLIENT_FAILURE', {'status': 'UNKNOWN', 'reason': repr(exc)})
            rc = 2
    return rc, out.getvalue(), err.getvalue()


def main():
    client = runpy.run_path(str(HERE / 'cpu_client.py'))
    assess = client['mount_operands']
    for name, lines, fd, expected in (
            ('single visible proc', ACTIVE, 'mnt_id:\t41\n', (True, True, True)),
            ('stacked rows choose effective ID', ROWS, 'mnt_id:\t41\n', (True, False, True)),
            ('single field changed effective type', ROWS.replace('41 40 0:16 / /proc rw - proc', '41 40 0:16 / /proc rw - tmpfs'), 'mnt_id:\t41\n', (False, False, False)),
            ('single field missing effective ID', ROWS, 'pos:\t0\n', (False, False, False)),
            ('single invalid effective ID', ROWS, 'mnt_id:\t99\n', (False, False, False)),
            ('duplicate effective ID', ROWS + ACTIVE + '\n', 'mnt_id:\t41\n', (False, False, False)),
            ('effective ID resolves outside proc mountpoint', ROWS.replace('/ /proc rw - proc proc rw\n', '/ /else rw - proc proc rw\n', 1),
             'mnt_id:\t40\n', (False, True, True))):
        parsed = assess(lines, fd)
        equal(name, (parsed['pass'], parsed['legacy_row_count_is_one'], parsed['effective_fstype_is_proc']), expected)
    sys.modules.setdefault('resource', SimpleNamespace())
    runner = runpy.run_path(str(HERE / 'site_runner.py'))
    parse = runner['parse_client_transcript']
    result = parse(*fixture_client(ROWS, 'mnt_id:\t41\n'))
    equal('actual success stdout JSON and stderr parse in actual runner',
          [result['error'], result['data']['status'], result['identity']['pid'], result['data']['lock_device_inode']],
          [None, 'PASS', 6321, [2065, 357]])
    result = parse(*fixture_client(ROWS, 'mnt_id:\t999\n'))
    equal('actual failure captures mount operands, confirmed birth and dependency skip',
          [result['stdout'], bool(result['error']), result['identity']['pid'],
           len([e for e in result['diagnostics'] if e['event'] == 'NOT_RUN'])], ['', True, 6321, 3])
    timed = parse(None, b'', result['stderr'].encode(), timed_out=True)
    equal('format of actual captured bytes on timeout preserves bound identity and raw record',
          [timed['identity']['pid'], timed['error'], timed['stderr'] == result['stderr']],
          [6321, 'CPU client exceeded its bound', True])
    bindings = {}
    bound = runner['bind_observed_client'](timed['identity'], SCHEMA, bindings)
    equal('verified exit roster includes the observed client on failure', [bound, bindings['cpu_client']['pid']], [True, 6321])
    remote_request_cases()


if __name__ == '__main__':
    main()
