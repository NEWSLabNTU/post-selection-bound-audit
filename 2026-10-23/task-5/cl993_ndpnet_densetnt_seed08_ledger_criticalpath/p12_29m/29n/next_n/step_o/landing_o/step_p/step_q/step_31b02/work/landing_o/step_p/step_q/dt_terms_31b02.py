"""DenseTNT 29P control projection. Call inside the allocator's generation lock.

The caller supplies the previously verified port_p module. Use only its own
port_p.dt.desk for choose() and Offer. Echo comes from the allocator's separate
commit receipt. The coordinator may bind grant to the final public order's
original-byte SHA256. The private attachment follows, never use it as grant.
python_pin is the authorized digest of the executable at STATION_PYTHON.
No credentials are issued here. Do not print the inputs or return values.
"""
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO

STATION_PYTHON = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
ENTRY = "2c5828ce78131424e8b029c23c2dc1733ca9a647899fb20668271ff23096e1bd"
FILES = "27698d9e0ef9000c40e38cd3f14e0bebfe48daf350daa11630d183cbdadc3727"


def candidate(port_p, *, choice, echo, grant, python_pin, now_ns):
    """Return (unsigned canonical bytes, digest) for independent private review."""
    dt = port_p.dt
    if (port_p.FILES != FILES or dt.r.PYTHON != STATION_PYTHON
            or dt.CELL != "DenseTNT" or dt.desk.DT != dt.CELL):
        raise ValueError("program")
    port_p.file(port_p.D / "port_31b02.py", ENTRY)
    if not (dt.e.pin(grant) and dt.e.pin(python_pin) and dt.e.positive(now_ns)):
        raise ValueError("bindings")
    with redirect_stdout(StringIO()):
        # canonical verifies the row, reruns the same desk projection at now_ns,
        # fills only the fixed 29N template and calls launch_dense.validate.
        payload = dt.canonical(choice=choice, echo=echo, now_ns=now_ns,
                               python_pin=python_pin, grant=grant)
    return payload, sha256(payload).hexdigest()


def terms(port_p, *, choice, echo, grant, python_pin, now_ns, approved,
          control_pin, frsize, other_bytes, other_inodes):
    """Recheck independent approval at handoff. Return only the nine 29P keys.

    approved and control_pin must come from the independent issuing authority.
    The holder still checks the actual current clock, release and private journal.
    """
    payload, digest = candidate(port_p, choice=choice, echo=echo, grant=grant,
                                python_pin=python_pin, now_ns=now_ns)
    if type(approved) is not bytes or approved != payload or control_pin != digest:
        raise ValueError("independent approval")
    room = port_p.k.compare(frsize=frsize, extra_bytes=other_bytes,
                            extra_nodes=other_inodes, ceiling_bytes=port_p.MAX_BYTES,
                            ceiling_nodes=port_p.MAX_INODES, resources=echo["resources"],
                            control_bytes=len(approved))
    if not room["fit"]:
        raise ValueError("disk-review")
    return dict(choice=choice, echo=echo, grant=grant, python_pin=python_pin,
                approved=approved, control_pin=control_pin, frsize=frsize,
                other_bytes=other_bytes, other_inodes=other_inodes)
