"""Non-overlapping capacity terms for the existing shared assessment. No grants."""
WINDOWS=5858
LIVE=3247
OUTSIDE=96660
REPLACEMENTS=31*OUTSIDE
ROWS=3299254
WIRE=ROWS*2933*3
MANIFEST=29034607205-WIRE
F64_PATH=30*2*8
# Three seed delta blocks, first seed menu, three native and one S0, three 29-field views.
ARRAYS=4*REPLACEMENTS*F64_PATH + 4*WINDOWS*F64_PATH + 3*WINDOWS*29*8
# Conservative 64-bit index width for one complete schedule.
SCHEDULE=2000*WINDOWS*8
# Raw sizes of 4x3 sets of live records, exclusive of payloads shared with input arrays.
KEPT=4*3*LIVE
def positive(*vals):
    if any(type(x) is not int or x<=0 for x in vals):raise ValueError('bound')
def estimate(*,source_buffers,base_and_decoded,python_per_action,per_kept,fit_and_draw_extra,
             process_overhead,margin):
    """source_buffers covers concurrent binary, manifest and block buffers, incl. nested copies.
    base_and_decoded includes index/feature buffers and decoded metadata for all nine roles.
    Per-action overhead accounts for Python identifiers, menu integers, tuples, array headers.
    Fit extras include transient expansions and retained shared arrays not booked per record.
    """
    positive(source_buffers,base_and_decoded,python_per_action,per_kept,fit_and_draw_extra,
             process_overhead,margin)
    return dict(source=ARRAYS+source_buffers,
                other_inputs=base_and_decoded+3*ROWS*python_per_action,
                fit_draw_retained=KEPT*per_kept+SCHEDULE+fit_and_draw_extra,
                processes_allocator=process_overhead,rss_margin=margin)
def demand(joint,terms,wall_limit_s,tasks,scratch,inodes):
    """Only after operator confirmation of placement-specific bounds and existing controls.
    rss_limit is a reservation with margin. No assumption of kernel enforcement.
    """
    return joint.Need(cell='NDPNet',**terms,wall_limit_s=wall_limit_s,tasks=tasks,
                      scratch=scratch,inodes=inodes)
def assess(joint,sample,envelope,group,now_ns):
    """The shared scheduler still owns the reservation and final decision."""
    if sum(v.cell=='NDPNet' for v in group)!=1:raise ValueError('owner')
    return joint.proposal(sample,envelope,group,now_ns)
