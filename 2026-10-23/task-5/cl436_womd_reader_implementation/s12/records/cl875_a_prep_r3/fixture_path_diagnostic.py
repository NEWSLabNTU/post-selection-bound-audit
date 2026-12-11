"""Report exact fabricated output paths from the first fixture invocation."""
from pathlib import Path
import json


if __name__ == '__main__':
    base = Path(__file__).resolve().parent / 'fixture_01/test_source_inventory_before_adapter/inputs'
    paths = (base, base / 'original_06', base / 'original_06/shard0.npz')
    print(json.dumps([{'path': str(p), 'exists': p.exists(), 'parent_exists': p.parent.exists()} for p in paths]))
