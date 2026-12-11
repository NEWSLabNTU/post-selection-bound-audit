"""Check the final whole-file receipts against the live receiver identity readback."""
import argparse
import json
from collections import Counter
from pathlib import Path

from prepare_trial_upload import read_ledger
from relay_transfer_r4 import TOKEN, validate_readback


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('readback', type=Path)
    args = parser.parse_args()
    prefix = 'RELAY_READBACK '
    records = [json.loads(line[len(prefix):]) for line in args.readback.read_text(encoding='utf-8').splitlines()
               if line.startswith(prefix)]
    if len(records) != 1:
        raise ValueError(f'expected one fresh 142 record, observed={len(records)}')
    products, ledger_digest = read_ledger()
    lengths = {name: proof['bytes'] for name, proof in products.items()}
    verified = {name: [proof['bytes'], proof['sha256']] for name, proof in products.items()}
    identities = {}
    validate_readback(records[0], lengths, verified, Counter({('file_list.pkl', 0): 1}), identities)
    print(json.dumps({'status': 'COMPLETED_RELAY_READBACK_PASS', 'ledger_sha256': ledger_digest,
                      'token': TOKEN, 'products': products, 'receiver_inodes': identities,
                      'wayformer_run': {key: records[0][key] for key in ('run_identity', 'pid', 'state', 'card')}},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
