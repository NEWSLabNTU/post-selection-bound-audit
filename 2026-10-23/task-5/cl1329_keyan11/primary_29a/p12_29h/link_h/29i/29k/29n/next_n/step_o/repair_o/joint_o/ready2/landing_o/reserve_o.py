"""Item 4. Compose the two disk fields of an existing desk offer, in memory.
Caller pins desk_o and admin_charge. No acquisition or allocation here.
Only use confirmed same-volume bounds from the same locked generation.
"""
def _increment(row, name):
    # (upper physical bytes, reflected bytes, upper nodes, reflected nodes)
    if (type(row) is not tuple or len(row) != 4 or
            not all(type(x) is int and x >= 0 for x in row) or
            row[1] > row[0] or row[3] > row[2]):
        raise ValueError(name)
    return row[0] - row[1], row[2] - row[3]


def offer(desk, admin, base, *, unit, directory_and_metadata_bytes,
          max_decimal_digits, other_control, other_private):
    """Return an original desk.p.Offer. base omits both storage fields.

    The fresh attempt directory and markers are wholly new. other_control
    includes other control/admin directories, temporary and metadata charges.
    other_private is separate. Both inputs are disjoint componentwise bounds,
    excluding any pending commitments already charged by resource.project.
    Account for overlap of temporaries and retained failures in each peak.
    """
    if type(base) is not dict or 'scratch' in base or 'inodes' in base:
        raise ValueError('storage-fields')
    b, n = _increment(other_control, 'control')
    pb, pn = _increment(other_private, 'private')
    markers = admin.charge(base['cell'], unit=unit,
                           directory_and_metadata_bytes=directory_and_metadata_bytes,
                           max_decimal_digits=max_decimal_digits)
    return desk.p.Offer(**base,
                        scratch=max(64 << 20, markers['scratch'] + b) + pb,
                        inodes=max(64, markers['inodes'] + n) + pn)
