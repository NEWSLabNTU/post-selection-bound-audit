"""CL1148: code_05/dense_input.py = code/dense_input.py with one function changed (agents_equal, how a history frame counts as valid). New file; prints both digests."""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; a = (H / 'code/dense_input.py').read_text(encoding='utf-8'); b = a
assert hashlib.sha256(a.encode()).hexdigest() == '0fcdc329031039e73a0110510b14e25de8ec501390b800ee38e802175528d334'
def sub(x, y):
    global b
    assert b.count(x) == 1, x; b = b.replace(x, y)
sub('''def agents_equal(item, record, center):
    """The agent rows of the pack against get_agents(...) run again in inference mode on the store's 21 history frames: same bits."""
''', '''def frame_validity(item, size, mask):
    """Validity of each actor's 21 history frames, or None when the pack contradicts the store. The store keeps valid_mask (frames t and t-1 both valid) and the sizes, no flag per frame.
    A size means a valid frame except in rare raw states that are invalid and still carry one; there the sizes contradict valid_mask. Only for such an actor the validity written in the
    pack's rows is taken, and it must give valid_mask in every frame and have no state without a size."""
    pairs = lambda v: v[:, 1:] & v[:, :-1]
    valid = size.copy(); odd = (pairs(size) != mask[:, 1:]).any(1)
    if odd.any():
        n = len(size); w = item['matrix'][:n * 20].reshape(n, 20, -1); pack = np.zeros_like(size)         # 20 rows per actor: state at t in columns 0-6, at t+1 in 20-26; 2 and 22 are the length
        pack[:, :20] |= w[:, :, 2] != 0; pack[:, 1:] |= w[:, :, 22] != 0
        if (pairs(pack)[odd] != mask[odd, 1:]).any() or (pack & ~size)[odd].any():
            return None
        valid[odd] = pack[odd]
    return valid


def agents_equal(item, record, center):
    """The agent rows of the pack against get_agents(...) run again in inference mode on the store's 21 history frames: same bits."""
''')
sub("    length = a['length'][k].numpy(); valid = length > 0\n", "    length = a['length'][k].numpy()\n    if item['map_start_polyline_idx'] != len(k) or len(item['matrix']) < 20 * len(k) or length.shape != (len(k), 21):\n        return False\n    valid = frame_validity(item, length > 0, a['valid_mask'][k, :21].numpy())\n    if valid is None:\n        return False\n")
(H / 'code_05/dense_input.py').open('x', encoding='utf-8', newline='\n').write(b); print(hashlib.sha256(b.encode()).hexdigest(), len(b.splitlines()) - len(a.splitlines()), 'lines added')
