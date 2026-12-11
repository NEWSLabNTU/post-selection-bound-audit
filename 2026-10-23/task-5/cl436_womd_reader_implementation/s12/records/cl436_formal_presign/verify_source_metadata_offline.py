"""Check authorized JSON metadata with the original dev35 provider predicate."""

import argparse
import hashlib
import json
from pathlib import Path
import sys
from types import SimpleNamespace


ROOT = Path(__file__).resolve().parent
PACKAGE = ROOT.parent / 'cl885_candidate_and_A/candidate/dev35'
PROVIDER_SHA = 'b4e841c76a2fa20f2877af1753481f35ee8bc0fefade4d7c5fdf661c72728dfc'
MAPPING_SHA = 'dd7079c107418bf7b809297af6f5a4dc954f0bf585be78f0f974f654857801b1'


def load_bound(path, digest):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError(f'metadata digest mismatch for {path.name}')
    return json.loads(raw)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--release-review-json', type=Path, required=True,
                        help='a local authorized JSON document containing locators and annotations')
    parser.add_argument('--sha256', required=True, help='external pin for that local JSON document')
    args = parser.parse_args()

    provider_path = PACKAGE / 'womdr/provider.py'
    if hashlib.sha256(provider_path.read_bytes()).hexdigest() != PROVIDER_SHA:
        raise ValueError('dev35 provider digest mismatch')
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(PACKAGE))
    from womdr.common import Stop
    from womdr.provider import check_source_metadata

    census = load_bound(ROOT / 'PRENATIVE_STAGE0_METADATA.json', MAPPING_SHA)
    release = load_bound(args.release_review_json, args.sha256)
    metadata = SimpleNamespace(_locators=release.get('locators'), _annotations=release.get('annotations'))
    try:
        check_source_metadata(metadata, census['prenative'], census['stage0_by'])
    except Stop as exc:
        print(f'HELD: {exc}')
        return 2
    print(f'PASS: original check_source_metadata accepted {len(census["prenative"])} bound rows')
    return 0


if __name__ == '__main__':
    sys.exit(main())
