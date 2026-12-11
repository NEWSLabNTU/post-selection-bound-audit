"""CL436, CL536 point 4: the arms block of two SEED_AGGREGATES files of stand-in runs, compared whole.

  python -I -B m_rss12_compare.py REFERENCE PROBE      prints the replaceable count and whether the blocks are equal
"""
import json
import sys

blocks = []
for path in sys.argv[1:3]:
    with open(path, encoding='utf-8') as f:
        blocks.append(json.load(f)['arms'])
print('replaceable %d' % blocks[1]['replaceable'])
print('arms aggregates equal' if blocks[0] == blocks[1] else 'arms aggregates differ')
