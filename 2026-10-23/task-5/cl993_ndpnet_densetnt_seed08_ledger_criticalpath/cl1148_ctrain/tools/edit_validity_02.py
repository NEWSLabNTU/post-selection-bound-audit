"""CL1148: code_06/{dense_input,ego_arrays}.py from code/ (the first start's files). Two checks changed, nothing a product is made from. New files; prints digests."""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]
def make(name, old, subs):
    b = (H / 'code' / name).read_text(encoding='utf-8'); assert hashlib.sha256(b.encode()).hexdigest() == old
    for x, y in subs:
        assert b.count(x) == 1, x; b = b.replace(x, y)
    (H / 'code_06' / name).open('x', encoding='utf-8', newline='\n').write(b); print(hashlib.sha256(b.encode()).hexdigest(), name)
make('dense_input.py', '0fcdc329031039e73a0110510b14e25de8ec501390b800ee38e802175528d334', [('''def agents_equal(item, record, center):
''', '''def pack_states(item, n):
    """What the pack's agent rows say about each actor's 21 frames: valid or not, and the signs of length and width. 20 rows per actor: the state at t in columns 0-6, at t+1 in 20-26, all zero when invalid."""
    w = item['matrix'][:n * 20].reshape(n, 20, -1); valid = np.zeros((n, 21), bool); sign = np.ones((n, 21, 2), np.float32)
    valid[:, :20] |= w[:, :, 2] != 0; valid[:, 1:] |= w[:, :, 22] != 0
    sign[:, :20][w[:, :, 2:4] < 0] = -1; sign[:, 1:][w[:, :, 22:24] < 0] = -1
    return valid, sign


def agents_equal(item, record, center):
'''), ('''    length = a['length'][k].numpy(); valid = length > 0
''', '''    # The store has no validity per frame: it has valid_mask (frames t and t-1 both valid) and sizes, and an invalid raw state can carry a size. It also keeps the magnitude of a
    # size where the raw one is negative. So validity and the size's sign are read from the pack; the validity must give valid_mask in every frame and have no state without a size.
    length, n = a['length'][k].numpy(), len(k)
    if item['map_start_polyline_idx'] != n or len(item['matrix']) < 20 * n or length.shape != (n, 21):
        return False
    valid, sign = pack_states(item, n); pairs = valid[:, 1:] & valid[:, :-1]
    if (pairs != a['valid_mask'][k, 1:21].numpy()).any() or (valid & ~(length > 0)).any():
        return False
'''), ("length, a['width'][k].numpy(), a['heading']", "length * sign[:, :, 0], a['width'][k].numpy() * sign[:, :, 1], a['heading']")])
make('ego_arrays.py', 'e84ebf8ed971ed8d28bb7b7be507cdbbff9865de484990e643a8bd876117b85f', [('''def count(out, roots):
''', '''def point_limit(e):
    """Largest difference the two copies of a future point may have: 2 mm, or the rounding of the store's float32 world coordinates where that is larger (half a spacing of x plus half a spacing of y, after a rotation)."""
    s = np.spacing(np.abs(e['pos'][20:51]).max(0).astype(np.float32)); return max(2e-3, 0.5 * float(s[0] + s[1]) + 1e-5)


def count(out, roots):
'''), ("bad['future_points'] += not (np.abs(y - other)[ok] < 2e-3).all()", "bad['future_points'] += not (np.abs(y - other)[ok] < point_limit(e)).all()")])
