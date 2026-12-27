"""PC source proposal for the scheduler's existing peaks calculation.
Pure integer accounting only. Never issues a grant or changes a reader.
All inputs refer to the same proposed overlap interval and effective scope.
"""

GIB = 1 << 30
WF_RSS = 12 * GIB
WF_RESERVATION = 24 * GIB
E9_RESERVATION = 70 * GIB


def amount(value):
    if type(value) is not int or value < 0:
        raise ValueError('unconfirmed byte count')
    return value


def projection(*, available, wf_phase_peaks, fit_checkpoint_rss_upper,
               reserve, e9_overlap, e9_already_charged, other_growth):
    """Project only the RAM fields for the existing WF CPU budget.

    available is net effective room from site24.resources()['memory'].
    wf_phase_peaks are whole incremental job requirements, including the
    persistent parent, live sealed buffers and the respective child. Do
    not sum successive children. Other jobs contribute only incremental
    growth. A charge credit must be guaranteed to remain charged throughout
    the overlap or released into the same effective available pool.
    """
    if set(wf_phase_peaks) != {'prelabel', '06', '07', '08', 'pool'}:
        raise ValueError('incomplete phases')
    peaks = [amount(x) for x in wf_phase_peaks.values()]
    if not min(peaks) or not amount(reserve) or type(e9_overlap) is not bool:
        raise ValueError('missing peak, margin or scheduling evidence')
    bound = amount(fit_checkpoint_rss_upper)
    # RSS can include shared pages already charged to the host.
    if not bound:
        raise ValueError('missing checkpoint bound')
    e9 = E9_RESERVATION if e9_overlap else 0
    charged = amount(e9_already_charged)
    if charged > e9:
        raise ValueError('credit exceeds the overlapping reservation')
    # E9 includes its banks and the E9-only 32 GiB line. WF's 24 GiB is
    # one earmark shared with scheduling, not an additional competing job.
    memory = max(max(peaks), WF_RESERVATION if e9_overlap else 0, 7144328420)
    other = amount(other_growth) + e9 - charged
    left = amount(available) - memory - other - reserve
    return dict(memory=memory, other_ram=other, reserve=reserve,
                host_margin_bytes=left, host_room=left > 0,
                checkpoint_margin_bytes=WF_RSS-bound, checkpoint_room=bound <= WF_RSS)
