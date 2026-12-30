"""W05. Structural index for invented paper-* tokens in memory only.
Source is in original (recording_id UTF-8) order. Never sort or renumber after filtering.
No reader, predictions, numerical perturbation, signer, split policy or main.
"""
from collections import namedtuple

ShareIndex = namedtuple("ShareIndex", "seed method amplitude_index amplitude_label windows")
Window = namedtuple("Window", "ordinal recording_id window_id k L share_row entries n2_directions")
Position = namedtuple("Position", "index batch within")
Move = namedtuple("Move", "slot object_id direction")
Noise = namedtuple("Noise", "position q repeat moves")
Physical = namedtuple("Physical", "position kind slot candidate object_id candidate_id")
Direction = namedtuple("Direction", "part index object_id direction")


def need(ok, why):
    if not ok:
        raise ValueError(why)


def token(x):
    return type(x) is str and x.startswith("paper-") and len(x) > 6


def dimensions(slots, candidates):
    need(type(slots) is tuple and len(slots) == 32 and type(candidates) is tuple, "SOURCE_SHAPE")
    n = next((j for j, v in enumerate(slots) if v is None), len(slots))
    active = slots[:n]
    need(n and all(token(x) for x in active + candidates)
         and all(x is None for x in slots[n:]), "PAPER_SLOTS")
    need(len(set(active)) == n and not set(active).intersection(candidates), "SLOT_IDENTITIES")
    need((not candidates or n == 32) and
         tuple(sorted(set(candidates), key=lambda x: x.encode("utf8"))) == candidates, "CANDIDATES")
    return n - 1, len(candidates)


def positions(count, batches):
    # End-exclusive batch ranges. q/index is always relative to the full window.
    need(type(batches) in (tuple, list) and len(batches) == (count + 127) // 128, "BATCH_COUNT")
    for b, pair in enumerate(batches):
        start = b * 128
        stop = min(start + 128, count)
        need(type(pair) in (tuple, list) and all(type(x) is int for x in pair)
             and tuple(pair) == (start, stop), "BATCH_RANGE")
        for j in range(start, stop):
            yield Position(j, b, j - start)


def paper_index(full, share, aw2):
    """full: (recording_id, window_id, slot_ids, candidate_ids) rows.
    share: one AW2 paper tuple (seed, method, amplitude_index, label, ordered rows).
    aw2: previously pinned paper helpers. This index has no receipt or aggregation role.
    """
    seed, method, a, label, rows = share
    need(type(full) in (tuple, list) and type(rows) in (tuple, list), "PAPER_ONLY")
    need(seed in aw2.SEEDS and method in aw2.METHODS and type(a) is int
         and 0 <= a < len(aw2.METHODS[method]) and label == aw2.METHODS[method][a], "SHARE")
    out, seen, previous, j = [], set(), None, 0
    for ordinal, (recording, wid, slots, candidates) in enumerate(full):
        need(token(recording) and token(wid) and wid not in seen, "PAPER_WINDOW")
        encoded = recording.encode("utf8")
        need(previous is None or previous < encoded, "ORIGINAL_ORDER")
        previous = encoded
        seen.add(wid)
        k, length = dimensions(slots, candidates)
        if method != "N2" and not length:
            out.append(Window(ordinal, recording, wid, k, 0, None, (), ()))
            continue
        need(j < len(rows) and rows[j]["window_id"] == wid, "SHARE_ORDER")
        row = rows[j]
        need(type(row["occupancy"]) is int and type(row["L"]) is int
             and (row["occupancy"], row["L"]) == (k, length), "DIMENSIONS")
        keys = row["keys"]
        actions = aw2._physical(slots, candidates, k) if method == "N2" else None
        count = len(actions) if actions is not None else k * length
        need(type(keys) in (tuple, list) and len(keys) == count, "KEY_COUNT")
        angles = {"N1": k * length, "N1b": k * length * k, "N2": k + length}[method]
        need(type(row["n_angles"]) is int and row["n_angles"] == angles, "DIRECTION_COUNT")
        entries, directions = [], ()
        if method == "N2":
            # Directions index the two pre-action populations once per window.
            directions = tuple(Direction("native", o, slots[o], o - 1) for o in range(1, k + 1))
            directions += tuple(Direction("candidate", i, x, k + i) for i, x in enumerate(candidates))
        for pos in positions(count, row["batches"]):
            key = keys[pos.index]
            if method == "N2":
                need(type(key) is dict and key == actions[pos.index] and
                     type(key["slot"]) is int and type(key["candidate"]) is int, "N2_PHYSICAL")
                entries.append(Physical(pos, **key))
            else:
                need(type(key) is int and key == pos.index, "Q_ORDER")
                moves = tuple(Move(o, slots[o], angle) for o, angle in aw2._positions(method, key, k, length))
                entries.append(Noise(pos, key, key % length if method == "N1" else None, moves))
        out.append(Window(ordinal, recording, wid, k, length, j, tuple(entries), directions))
        j += 1
    need(j == len(rows), "EXTRA_WINDOW")
    return ShareIndex(seed, method, a, label, tuple(out))
