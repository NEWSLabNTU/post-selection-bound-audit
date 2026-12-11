"""Synthetic coverage negatives; both fail before any historical trace is read."""

import json

from inventory_recovery_traces import ROWS, inventory


discovered = [row[0] for row in ROWS]
for name, rows in [('omitted_trace', ROWS[1:]), ('duplicate_trace', ROWS + ROWS[:1])]:
    try:
        inventory(rows, discovered)
    except ValueError as error:
        print('INVENTORY_NEGATIVE', json.dumps({'case': name, 'expected': 'REFUSE',
              'observed': 'REFUSE', 'message': str(error)}, sort_keys=True))
    else:
        raise AssertionError('Incomplete inventory was accepted')
print('INVENTORY_NEGATIVE_RESULT PASS')
