"""Local rehearsal of the CL v0.72 read-only preflight (no network, no server).

The real v0.72 template is localized (its server prefix rewritten to a temp root); every file the payload lists is
created locally and its expected SHA set to the local bytes; the production ledger is the real cross_stage_ledger.py
LedgerScheduler on a temp SQLite, served read-only over TCP ('status' only); isolation ledgers are temp SQLite files
(one budget ledger with ACTIVE/HELD rows, one other schema, one under a 'scenarios' dir that the rule skips).
1. remote_preflight.py is run exactly as on the server (python -B -I -S -, payload prepended): it must parse and run
   in isolated mode (this host has no /proc, so isolation ledgers are reported NOT_OPENED there).
2. main() is then run in-process with proc_refs answering [] (as on Linux with no reference), and analyze_preflight
   must pass every check except nvidia-smi (no GPU tooling here); it must flag a planted existing product dir, a
   missing file_list, a dev SHA mismatch, a non-COMMITTED token and an isolation total different from the configured one."""
import base64
import contextlib
import copy
import hashlib
import io
import json
import shutil
import socketserver
import sqlite3
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
L72 = HERE.parent
ROOT = L72.parent
PRE = L72 / 'evidence/preflight'
S0_CODE = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code')
C_DIR = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\C')
SERVER_P = '/mnt/disk1/thsxw/unitraj_av2_v1'
sys.path[:0] = [str(PRE), str(ROOT), str(ROOT / 'config'), str(S0_CODE), str(C_DIR)]
import run_preflight as RP  # noqa: E402
import analyze_preflight as AP  # noqa: E402
import cross_stage_ledger as C  # noqa: E402
import d_parent as D  # noqa: E402
import serial_driver as S  # noqa: E402
import shared_budget  # noqa: E402


def sha(b): return hashlib.sha256(b).hexdigest()


def localize(node, root):
    if isinstance(node, dict):
        return {k: localize(v, root) for k, v in node.items()}
    if isinstance(node, list):
        return [localize(v, root) for v in node]
    if isinstance(node, str) and node.startswith(SERVER_P):
        return root + node[len(SERVER_P):]
    return node


def setup(tmp):
    root = (tmp / 'P').as_posix()
    template = localize(json.loads((L72 / 'SERIAL_CONFIG_TEMPLATE_v0_72.json').read_bytes()), root)
    template['project_root'] = root
    dev_rows = []
    for k in range(4):
        p = tmp / ('P/data/scenarionet/dev/scenarios/s%d.pkl' % k)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b'dev%d' % k)
        dev_rows.append({'path': p.as_posix(), 'sha256': sha(b'dev%d' % k)})
    payload = RP.build_payload(template, dev_rows, root + '/configs/ledger.json', root + '/isolation')
    payload['dev_files'] = dev_rows
    for f in payload['files']:  # create every bound file; the expected SHA becomes the local bytes' SHA
        p = Path(f['path'])
        p.parent.mkdir(parents=True, exist_ok=True)
        data = ('fake:' + f['label']).encode()
        p.write_bytes(data)
        if f['sha256'] is not None:
            f['sha256'] = sha(data)
    # production ledger: real scheduler code on a temp SQLite, read-only status over TCP
    budgets = {n: C.Budget(n, cap, 4294967296) for n, cap in
               (('scenes', 900_000_000_000), ('wayformer_h5', 2_250_000_000_000), ('autobot_h5', 1_100_000_000_000))}
    lroot = tmp / 'P'
    lcfg = C.LedgerConfig(lroot, lroot / 'ledger.sqlite3', 4_000_000_000_000, budgets, (), {'kind': 'tcp', 'port': 1}, 4096, 65536)
    ledger = C.LedgerScheduler(lcfg, disk_free=lambda p: 8_000_000_000_000, process_refs=lambda r, i: [], sleeper=lambda s: None)
    ins = lambda tok, task, stage, out, state, res=4096, act=4096: ledger.db.execute(
        'INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)', (tok, task, stage, 'c', out, res, act, state, 1, 1))
    for e in template['sequence']:
        ct = e['commit_tokens']
        for tok in ct['recordings'] + ct['index']:
            want = (ct.get('expected_ledger') or {}).get(tok, {})
            ins(tok, want.get('task_id', 'task-' + tok), want.get('stage', 'scenes'), want.get('output_root', root + '/r/' + tok), 'COMMITTED')
    ins(AP.OLD_HELD, 'old-held', 'autobot_h5', root + '/old', 'HELD', 1073741824, 0)
    ins(AP.CL62, 'cl62', 'autobot_h5', root + '/cl62', 'CLOSED_RESIDUAL', 36118081536, 28520488960)
    ins(AP.R2, 'r2', 'autobot_h5', root + '/r2', 'COMMITTED', 36118081536, 28520534016)

    snapshot = {'status': None}  # refreshed in the main thread before each run (sqlite objects are thread-bound)

    class Handler(socketserver.StreamRequestHandler):
        def handle(self):
            req = json.loads(self.rfile.readline())
            assert req == {'op': 'status'}, req  # the preflight may only ask for status
            self.wfile.write((json.dumps({'ok': True, 'result': snapshot['status']}) + '\n').encode())
    ledger.snapshot = snapshot
    server = socketserver.TCPServer(('127.0.0.1', 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    (tmp / 'P/configs').mkdir(parents=True, exist_ok=True)
    (tmp / 'P/configs/ledger.json').write_text(json.dumps({'endpoint': {'kind': 'tcp', 'port': server.server_address[1]}}))
    # isolation ledgers
    iso = tmp / 'P/isolation'
    (iso / 'a').mkdir(parents=True)
    (iso / 'b').mkdir()
    (iso / 'c/scenarios').mkdir(parents=True)
    con = sqlite3.connect(str(iso / 'a/test.sqlite3'))
    con.execute('CREATE TABLE reservations(token, task_id, stage, component, output_root, reserved_bytes, '
                'actual_written_bytes, state, created_unix_ns, updated_unix_ns)')
    configured = template['external_inflight_bytes']
    con.executemany('INSERT INTO reservations VALUES(?,?,?,?,?,?,?,?,?,?)',
                    [('i1', 't1', 'autobot_h5', 'c', '/x', configured - 1000, 0, 'HELD', 1, 1),
                     ('i2', 't2', 'scenes', 'c', '/y', 1000, 10, 'ACTIVE', 1, 1),
                     ('i3', 't3', 'scenes', 'c', '/z', 5, 5, 'COMMITTED', 1, 1)])
    con.commit()
    con.close()
    con = sqlite3.connect(str(iso / 'b/batch.sqlite3'))
    con.execute('CREATE TABLE other(x)')
    con.commit()
    con.close()
    shutil.copy(iso / 'a/test.sqlite3', iso / 'c/scenarios/skipped.sqlite3')
    return template, payload, server, ledger


def run_in_process(payload, refs=()):
    body = (PRE / 'remote_preflight.py').read_text(encoding='utf-8')
    ns = {'__name__': 'rehearsal', 'PAYLOAD_B64': base64.b64encode(json.dumps(payload).encode()).decode()}
    exec(compile(body, 'remote_preflight.py', 'exec'), ns)
    ns['proc_refs'] = lambda paths: list(refs)  # Linux answer when nothing references the ledgers
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns['main']()
    rows = [json.loads(l) for l in buf.getvalue().splitlines()]
    for r in rows:  # this host's disk is small; use the server's last observed free (r2 close) for the dry run
        if r['kind'] == 'free_bytes':
            r['f_bavail_x_f_frsize'] = 8_051_717_640_192
    return rows


def main():
    out = {}
    tmp = Path(tempfile.mkdtemp(prefix='cl72_pre_')).resolve()
    try:
        template, payload, server, ledger = setup(tmp)
        out['payload'] = {'files': len(payload['files']), 'must_not_exist': len(payload['must_not_exist']),
                          'file_lists': sum(f['label'].endswith('sample file_list') and f['sha256'] is None for f in payload['files'])}
        assert out['payload']['file_lists'] == 18 and out['payload']['must_not_exist'] == 22
        # 1. exactly as on the server: python -B -I -S - with the payload prepended
        ledger.snapshot['status'] = ledger.status()
        cp = subprocess.run([sys.executable, '-B', '-I', '-S', '-'], input=RP.script_for(payload).encode(),
                            capture_output=True, timeout=600)
        rows = [json.loads(l) for l in cp.stdout.decode().splitlines()]
        assert cp.returncode == 0 and rows[0]['kind'] == 'nvidia_smi' and rows[-1]['kind'] == 'done', cp.stderr[-2000:]
        assert {r['kind'] for r in rows} >= {'ledger_status', 'isolation_ledger_files', 'free_bytes', 'absent_check', 'file', 'dev_file'}
        out['isolated_mode_run'] = {'returncode': cp.returncode, 'lines': len(rows), 'stderr_bytes': len(cp.stderr),
                                    'isolation_opened_without_proc': sum(r.get('open') == 'mode=ro&immutable=1'
                                                                         for r in rows if r['kind'] == 'isolation_ledger')}
        assert out['isolated_mode_run']['isolation_opened_without_proc'] == 0  # no /proc here -> never opened
        # 2. in-process with a Linux-like empty reference scan
        ledger.snapshot["status"] = ledger.status()
        rows = run_in_process(payload)
        result, bindings = AP.analyze(rows, payload, template, D, S, shared_budget, expected_dev=4)
        assert set(result['stop_reasons']) <= {'nvidia_smi_first'}, result['stop_reasons']  # host may lack nvidia-smi
        iso = result['checks']['isolation_total_equals_configured']
        assert iso['fresh_active_held_reserved_total'] == template['external_inflight_bytes'] and iso['ledgers_with_reservations'] == 1
        assert iso['other_schema'] == 1 and result['checks']['isolation_all_opened_immutable']['files'] == 2  # scenarios/ skipped
        assert len(bindings['file_sha256']) == 18 and all(bindings['file_sha256'].values())
        assert result['four_gate_dry_run']['configured_external']['passed'] is True
        final = __import__('finalize_config').finalize(template, bindings)
        assert S.unbound(final) == []
        out['rehearsal_pass'] = {'stop_reasons': result['stop_reasons'], 'nvidia_smi_on_this_host':
                                 result['checks']['nvidia_smi_first']['ok'], 'isolation_total': iso['fresh_active_held_reserved_total'],
                                 'four_gates': result['four_gate_dry_run']['configured_external']['passed'],
                                 'file_lists_bound': 18, 'finalize_ok': True}
        # 3. planted faults are flagged
        faults = {}
        p = copy.deepcopy(payload)
        Path(template['sequence'][0]['output_root']).mkdir(parents=True)
        Path(p['dev_files'][1]['path']).write_bytes(b'changed')
        fl = next(f for f in p['files'] if f['label'].endswith('sample file_list') and f['sha256'] is None)
        Path(fl['path']).rename(fl['path'] + '.moved')  # test scratch file only
        tok = template['sequence'][3]['commit_tokens']['recordings'][0]
        ledger.db.execute("UPDATE reservations SET state='HELD' WHERE token=?", (tok,))
        con = sqlite3.connect(str(tmp / 'P/isolation/a/test.sqlite3'))
        con.execute("UPDATE reservations SET reserved_bytes=reserved_bytes+1 WHERE token='i2'")
        con.commit()
        con.close()
        ledger.snapshot['status'] = ledger.status()
        rows = run_in_process(p)
        result, _ = AP.analyze(rows, p, template, D, S, shared_budget, expected_dev=4)
        for name in ('paths_absent', 'dev_allowlist_files', 'bound_files_exist_and_match', 'sample_file_lists_found',
                     'commit_tokens_committed', 'non_terminal_only_old_held', 'isolation_total_equals_configured'):
            assert name in result['stop_reasons'], (name, result['stop_reasons'])
            faults[name] = 'flagged'
        out['planted_faults'] = faults
        server.shutdown()
        server.server_close()
        ledger.close()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    out['status'] = 'PASS'
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == '__main__':
    main()
