"""Local checks for the connection-recovery continuation and original relay contract."""
import copy
import hashlib
import os
import time
from collections import Counter
from pathlib import Path

import relay_transfer_r4 as relay
from relay_io import RATE, target_paths


def refused(label, operation, accepted_errors=(relay.wire.TransferError,)):
    try:
        operation()
    except accepted_errors as error:
        print(f'{label} expected=refusal observed={error}')
        return
    raise AssertionError(f'{label} unexpectedly passed')


def require(label, expected, observed):
    print(f'{label} expected={expected} observed={observed}')
    if expected != observed:
        raise AssertionError(label)


def main():
    directory = Path(__file__).resolve().parent / 'relay_acceptance_fixture_r4_20261128'
    directory.mkdir()
    wire = relay.wire
    args = ('0.h5', relay.TOKEN, relay.OFFSET, wire.CHUNK)
    src = wire.command('source', 'source', *args)
    dst = wire.command('destination', 'receive', *args)
    require('P1 bound hosts', ('thsxw@10.4.42.243', 'thsxw@10.2.15.142'), (src[-2], dst[-2]))
    require('P1 local pin', wire.PIN_243, wire.verify_source_pin())
    foreign = dst.copy()
    foreign[-2] = 'thsxw@192.0.2.10'
    refused('P1 unbound third host', lambda: wire.verify_command(foreign, 'destination', 'receive'))
    bad = dst.copy()
    bad[bad.index('StrictHostKeyChecking=yes')] = 'StrictHostKeyChecking=no'
    refused('P1 disabled strict checking', lambda: wire.verify_command(bad, 'destination', 'receive'))

    destination, anchor = target_paths(directory, '0.h5', relay.TOKEN)
    require('P2 canonical destination root', directory, destination.parent)
    refused('P2 noncanonical root', lambda: target_paths(directory / '..', '0.h5', relay.TOKEN), (ValueError,))
    with destination.open('xb') as file:
        file.write(b'unowned stand-in')
    refused('P3 preexisting unowned file', lambda: target_paths(directory, '0.h5', relay.TOKEN), (FileExistsError,))
    owned, proof = target_paths(directory, 'file_list.pkl', relay.TOKEN)
    with proof.open('xb') as file:
        file.write(b'owned stand-in')
    os.link(proof, owned)
    require('P3 linked destination', True, owned.samefile(proof))

    prefix = {'0.h5': relay.OFFSET, 'file_list.pkl': 0}
    products = {'0.h5': [31018435554, 'unused stand-in'], 'file_list.pkl': [8641290, 'unused stand-in']}
    inode = {'bytes': relay.OFFSET + 80, 'inode': relay.H5_INODE, 'device': 1, 'regular': True, 'links': 2}
    result = {**relay.SEED, 'task_root_canonical': True, 'token': relay.TOKEN,
              'files': {'0.h5': {'destination': inode.copy(), 'anchor': inode.copy()},
                        'file_list.pkl': {'destination': None, 'anchor': None}}}
    identities = {}
    relay.validate_readback(result, prefix, products, Counter(), identities)
    require('Recovery verified inode', (1, relay.H5_INODE), identities['0.h5'])
    for key, value in (('pid', 1), ('run_identity', 'other'), ('state', 'finished'), ('token', 'bad')):
        refusal = {**result, key: value}
        refused(f'Recovery changed {key}', lambda: relay.validate_readback(refusal, prefix, products, Counter(), {}))
    refusal = copy.deepcopy(result)
    refusal['files']['0.h5']['anchor']['inode'] += 1
    refused('Recovery changed anchor', lambda: relay.validate_readback(refusal, prefix, products, Counter(), {}))
    refusal = copy.deepcopy(result)
    for kind in ('anchor', 'destination'):
        refusal['files']['0.h5'][kind]['bytes'] = relay.OFFSET - 1
    refused('Recovery truncated verified prefix', lambda: relay.validate_readback(refusal, prefix, products, Counter(), {}))

    require('P4 rate bound', str(RATE), dst[-1].rsplit(' ', 1)[1])
    unlimited = dst.copy()
    unlimited[-1] = unlimited[-1].rsplit(' ', 1)[0] + ' 0'
    refused('P4 missing rate', lambda: wire.verify_command(unlimited, 'destination', 'receive'))

    known = hashlib.sha256(b'chunk stand-in').hexdigest()
    wire.compare_digests(known, known, known)
    wire.compare_digests(known, known)
    refused('P5 altered chunk digest', lambda: wire.compare_digests(known, known, '0' * 64))
    refused('P5 altered final digest', lambda: wire.compare_digests(known, '0' * 64))
    require('P5 contiguous old ledger binding', relay.STOPPED_LEDGER_SHA256, wire.sha(wire.LEDGER.read_bytes()))

    source = Path(relay.__file__)
    authenticated = wire.sha(source.read_bytes())
    wire.verify_binding(source, authenticated)
    refused('P6 altered script binding', lambda: wire.verify_binding(source, '0' * 64))
    require('P6 transient connection timeout', True,
            relay.connection_error(wire.TransferError('destination connection timed out', retryable=True)))
    require('P6 host identity failure terminal', False,
            relay.connection_error(wire.TransferError('Host key verification failed; connection closed', retryable=True)))
    refused('P6 elapsed absolute deadline', lambda: relay.Budget(time.time() - 1).remaining())
    print('RELAY_R4_ACCEPTANCE_PASS')


if __name__ == '__main__':
    main()
