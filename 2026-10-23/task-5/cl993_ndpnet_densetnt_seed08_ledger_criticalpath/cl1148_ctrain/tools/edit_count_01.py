"""ego_arrays.py count: how large the world coordinates of the used records are (power of two), because the training stores keep float32; check_silence knows the new line."""
from pathlib import Path
C = Path(__file__).resolve().parents[1] / 'code'
def sub(name, pairs):
    p = C / name; s = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a); s = s.replace(a, b)
    p.write_bytes(s.encode()); print(name, 'edited', len(pairs))
sub('ego_arrays.py', [
 ("v0_edge=0, v0_max=0.0, coord_max=0.0)", "v0_edge=0, v0_max=0.0, coord_max=0.0, coord_log2=[0] * 20)"),
 ("                    used += 1; v_used.append(e['v0']);", "                    used += 1; v_used.append(e['v0']); doc['coord_log2'][max(0, int(math.floor(math.log2(max(1.0, float(np.abs(e['pos'][20:51]).max()))))))] += 1;"),
 ("print('COORD_MAX_FLOOR', int(doc['coord_max']))", "print('COORD_MAX_FLOOR', int(doc['coord_max'])); print('COORD_LOG2_USED', *doc['coord_log2'])"),
])
sub('check_silence.py', [("f'COORD_MAX_FLOOR {N}',", "f'COORD_MAX_FLOOR {N}', rf'COORD_LOG2_USED( {N}){{20}}',")])
