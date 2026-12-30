"""In-memory mapping from the combined receipt to the existing locked chooser.

The issuer authenticates the chosen versions of desk, receiver and this file,
the current slot, the immutable request, both streams, metadata and real return,
and (binding, control) as a unit under the original allocation lock. This
function does not acquire that lock, sample a machine, grant or book anything.
"""


def require(ok, key):
    if not ok:
        raise ValueError(key)


def choose_29p(desk, receiver, *, submitted, stdout, stderr, meta, wrapper_rc,
               expected_number, binding, control, now_ns, ready):
    """Pass the verified original objects. Do not build binding from this result.

    binding projects the combined-sample part of the *same* authenticated record.
    control.raw_sha256 remains the canonical inner digest used by resource.project.
    Independent quota, commitments, unit and offer costs remain with the allocator.
    """
    packet = receiver.receive(desk.resource, submitted, stdout, stderr, meta,
                              wrapper_rc, expected_number)
    outer, inner = packet['stdout_sha256'], packet['projection_sha256']
    require(outer != inner, 'roles')
    require(binding['request_sha256'] == receiver.REQUEST and
            type(binding['number']) is int and binding['number'] == expected_number, 'receipt')
    require(binding['stdout_sha256'] == outer, 'stdout')
    require(binding['projection_sha256'] == inner == control['raw_sha256'], 'projection')
    require(type(binding['unit']) is int and binding['unit'] == packet['unit'], 'unit')
    require(binding['generation'] == control['generation'], 'generation')
    # Never turn a filesystem observation into a verified lower bound.
    # The unchanged projector checks the independent scope, evidence, time,
    # per-dimension limits and pending commitments before offer selection.
    require(control.get('quota') is not None, 'quota evidence')
    return desk.choose(packet['frame'], control, now_ns, ready)
