"""Fixed binary record from the fit worker to the supervisor (one write on an inherited pipe).  Standard library only.

layout '<8sBIB20IBIBBIB32sB32sI': magic, status (0 SUCCESS, 2 REFUSED, 3 FAILED), system, has_counts, 5 x (days,
recordings, windows, replaceable), has_fallbacks, fallbacks, nonfinite (0, 1, 255 = null), has_m, m, has_handoff,
handoff digest, has_h5, h5 digest, slot index k (SUCCESS: the slot at which the worker linked the handoff).  Nothing else crosses the process boundary.
"""
import struct

MAGIC = b'CL449W01'
FMT = '<8sBIB20IBIBBIB32sB32sI'
SIZE = struct.calcsize(FMT)
NULL8 = 255


def pack(status, system, counts=None, fallbacks=None, nonfinite=None, m=None, handoff=None, h5=None, slot=0):
    flat = [0] * 20
    if counts is not None:
        flat = [int(v) for row in counts for v in row]
    return struct.pack(FMT, MAGIC, int(status), int(system), int(counts is not None), *flat,
                       int(fallbacks is not None), int(fallbacks or 0),
                       NULL8 if nonfinite is None else int(nonfinite),
                       int(m is not None), int(m or 0),
                       int(handoff is not None), bytes.fromhex(handoff) if handoff else b'\0' * 32,
                       int(h5 is not None), bytes.fromhex(h5) if h5 else b'\0' * 32, int(slot))


def unpack(data, system):
    """Returns a validated tuple or None (anything unexpected -> None; the supervisor then uses the FAILED template)."""
    if type(data) is not bytes or len(data) != SIZE:
        return None
    v = struct.unpack(FMT, data)
    magic, status, sysv, hc = v[0], v[1], v[2], v[3]
    flat = v[4:24]
    hf, fb, nf, hm, m, hh, hd, h5f, h5d, slot = v[24:34]
    if magic != MAGIC or sysv != system or status not in (0, 2, 3) or nf not in (0, 1, NULL8):
        return None
    if any(x not in (0, 1) for x in (hc, hf, hm, hh, h5f)):
        return None
    if status == 0:
        if not (hc and hf and hm and hh and nf == 0):
            return None
    elif hc or hf or hm or hh or h5f or nf == 0:
        return None
    counts = tuple(tuple(int(flat[4 * a + j]) for j in range(4)) for a in range(5)) if hc else None
    return {'status': {0: 'SUCCESS', 2: 'REFUSED', 3: 'FAILED'}[status], 'counts': counts,
            'fallbacks': int(fb) if hf else None, 'nonfinite': None if nf == NULL8 else int(nf),
            'm': int(m) if hm else None, 'handoff': hd.hex() if hh else None, 'h5': h5d.hex() if h5f else None,
            'slot': int(slot)}
