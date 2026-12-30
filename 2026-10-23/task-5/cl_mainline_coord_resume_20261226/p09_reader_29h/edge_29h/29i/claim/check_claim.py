"""Local incremental probes, no writer, no operational authority."""
from dataclasses import replace
from multiprocessing import get_context
from pathlib import Path
import os
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE / 'records'
sys.path[:0] = [str(HERE), str(HERE.parent / 'next_r2')]
import check_supply as toy
import claim29i as claim

toy.RECORDS = OUT / 'objects'
check, reject = toy.check, toy.reject
ctx = get_context('spawn')


def args(store, fixture):
    return dict(store=store, principal='toy-custodian', activation=fixture.anchor)


def history(store, fixture):
    return claim.status(**args(store, fixture))


def load(store, fixture, witness=None, source=None):
    return claim.load(**args(store, fixture), source=source or fixture.source,
                      confirmed=witness or fixture.witness,
                      receipt_type=toy.parent.Receipt, clock=lambda: 150)


def worker(store, fixture, conn):
    # Both workers block inside the first authority poll until both are ready.
    def source():
        if not fixture.calls:
            conn.send(('ready', os.getpid()))
            if not conn.poll(30) or conn.recv() != 'start':
                raise RuntimeError('barrier')
        return fixture.source()
    try:
        load(store, fixture, source=source)
    except toy.file29.Stop as exc:
        conn.send(str(exc))
        conn.close()
        return
    conn.send('claimed')
    conn.close()
    # End this interpreter after acquisition, without lookup or finish.
    raise SystemExit(23)


def receive(conn):
    if not conn.poll(45):
        raise RuntimeError('worker timeout')
    return conn.recv()


def race(store, fixture, count):
    procs = []
    for _ in range(count):
        host, peer = ctx.Pipe()
        proc = ctx.Process(target=worker, args=(store, fixture, peer))
        proc.start()
        peer.close()
        procs.append((proc, host))
    for proc, host in procs:
        check('arrival', receive(host), ('ready', proc.pid))
    check('distinct worker pids', len({p.pid for p, _ in procs} - {os.getpid()}), count)
    for _, host in procs:
        host.send('start')
    rows = []
    for proc, host in procs:
        outcome = receive(host)
        host.close()
        proc.join(30)
        print('worker', proc.pid, outcome, proc.exitcode, flush=True)
        rows.append((outcome, proc.exitcode))
    return sorted(rows)


def run():
    toy.RECORDS.mkdir()
    base = OUT / 'admin'
    base.mkdir()
    meta = base.stat()
    store = claim.Store(base, meta.st_dev, meta.st_ino)
    f = toy.Artificial('race')
    check('new', history(store, f), 'UNCLAIMED')
    check('concurrent same reference', race(store, f, 2), [('claimed', 23), ('occupied', 0)])
    check('interrupted', history(store, f), 'UNCONFIRMED')
    check('new interpreter after interruption', race(store, f, 1), [('occupied', 0)])
    check('still spent', history(store, f), 'UNCONFIRMED')

    for case in ('good', 'withdraw', 'bad'):
        f = toy.Artificial(case)
        prior = {p.name: p.read_bytes() for p in f.anchor.directory.iterdir()}
        check(case + ' existing writer attempt', 'attempt' in prior, True)
        if case == 'good':
            same = claim.Store(f.anchor.directory, f.anchor.device, f.anchor.inode)
            reject('same namespace', lambda: load(same, f), 'admin overlap')
            reject('changed admin inode', lambda: load(replace(store, inode=store.inode+1), f),
                   'admin identity')
            check('before valid claim', history(store, f), 'UNCLAIMED')
        withdrawn = False

        def source():
            return replace(f.source(), revoked=withdrawn)

        def witness():
            nonlocal withdrawn
            response = f.witness()
            if case == 'withdraw':
                withdrawn = True
            return response

        port, finish = load(store, f, witness, source)
        check(case + ' taken', history(store, f), 'UNCONFIRMED')
        for kind in toy.ORDER:
            f.stage = kind
            check(case + ' ' + kind, port.lookup(f.binding, kind) == f.expected[kind], True)
        check(case + ' read only', history(store, f), 'UNCONFIRMED')
        if case == 'good':
            check('parent reconciled', finish(), True)
            expected, refusal = 'CONFIRMED', 'already confirmed'
        else:
            if case == 'bad':
                f.receipts['primary'] = replace(f.receipts['primary'], digest='0' * 64)
            reject(case, finish, 'no live permission' if case == 'withdraw' else 'confirmation mismatch')
            expected, refusal = 'UNCONFIRMED', 'occupied'
        check(case + ' final', history(store, f), expected)
        reject(case + ' finish again', finish, 'reader closed')
        check(case + ' projection calls', f.witness_calls, 1)
        check(case + ' object names and bytes unchanged',
              {p.name: p.read_bytes() for p in f.anchor.directory.iterdir()} == prior, True)
        # New interpreter with a fresh positive snapshot cannot regain the number.
        f.stage, f.calls = 'primary', 0
        check(case + ' cross-process replay', race(store, f, 1), [(refusal, 0)])
        check(case + ' history after replay', history(store, f), expected)
    check('administrative files', sorted((p.suffix, p.stat().st_size) for p in base.iterdir()),
          [('.ok', 65)] + [('.taken', 65)] * 4)
    print('RESULT: PASS', flush=True)


if __name__ == '__main__':
    run()
