"""Set the approved process-local EVO reserve, then delegate to dev35's entry."""

import hashlib
import importlib
import json
import os
from pathlib import Path
import runpy
import sys


ARCHIVED_RESERVE = 70_000_000_000
FORMAL_RESERVE = 20_000_000_000
ENTRY = 'womdr.entry'
SOURCE_PINS = {
    'environment.py': 'de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1',
    'entry.py': '13b41c580349cfbb5aadbd8b89f5632af0caa5235776650c3fc29f7025bfc203',
}


def apply_evo_reserve(package):
    if 'womdr' in sys.modules:
        raise ValueError('candidate_already_imported')
    for name, expected in SOURCE_PINS.items():
        source = package / 'womdr' / name
        if source.resolve(strict=True) != source or hashlib.sha256(source.read_bytes()).hexdigest() != expected:
            raise ValueError('candidate_source_binding')

    # Reproduce the package working directory at sys.path[0], as for python -m.
    sys.path[0] = str(package)
    environment = importlib.import_module('womdr.environment')
    source = package / 'womdr/environment.py'
    if Path(environment.__file__) != source or environment.EVO_RESERVE != ARCHIVED_RESERVE:
        raise ValueError('candidate_environment_identity')
    archived = environment.EVO_RESERVE
    environment.EVO_RESERVE = FORMAL_RESERVE
    return {
        'event': 'formal_evo_reserve',
        'pid': os.getpid(),
        'environment': str(source),
        'environment_sha256': SOURCE_PINS[source.name],
        'entry': str(package / 'womdr/entry.py'),
        'entry_sha256': SOURCE_PINS['entry.py'],
        'archived_evo_reserve_bytes': archived,
        'effective_evo_reserve_bytes': environment.EVO_RESERVE,
    }


def main():
    if not sys.platform.startswith('linux') or not sys.dont_write_bytecode:
        raise SystemExit('formal_evo_requires_linux_and_no_bytecode')
    try:
        evidence = apply_evo_reserve(Path.cwd().resolve(strict=True))
    except (OSError, ValueError, ImportError, AttributeError):
        raise SystemExit('formal_evo_source_binding_refused') from None
    print(json.dumps(evidence, sort_keys=True), flush=True)
    # Keep the caller's argv and propagate the original entry's SystemExit.
    runpy.run_module(ENTRY, run_name='__main__', alter_sys=True)


if __name__ == '__main__':
    main()
