import json, math
import numpy as np


def record(path):
    line, _, rest = path.read_bytes().partition(b'\n')
    h = json.loads(line); v = {}
    for k, shape in h['arrays']:
        size = 8 * math.prod(shape)
        v[k] = np.frombuffer(rest[:size], '<f8').reshape(shape); rest = rest[size:]
    assert not rest
    return h, v


def journal(path):
    line, _, rest = path.read_bytes().partition(b'\n')
    h = json.loads(line); rows = []
    k, o = len(h['columns']), len(h['order_columns'])
    while rest:
        line, _, rest = rest.partition(b'\n')
        r = json.loads(line); a, b = 8 * r['rows'] * k, 8 * r['order_rows'] * o
        rows.append((r, np.frombuffer(rest[:a], '<f8').reshape(-1, k), np.frombuffer(rest[a:a + b], '<f8').reshape(-1, o)))
        rest = rest[a + b:]
    return h, rows
