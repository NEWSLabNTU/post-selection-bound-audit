"""HP07 sizing only. No site, authenticated status, P or runnable entry.
All numbers are byte allocations for a planning comparison. No runtime upper
bound or measured peak is inferred. Keep this module outside admission.
"""
MiB = 1048576
GiB = 1024 * MiB
BASE = 74832956439
# Current approved phase_handoff.phases payload subtotals, bytes, not totals.
PAYLOAD = {
    'cache0':4242080040, 'load1':27236946232, 'load2':50184503724,
    'load3':73132061216, 'cpu3':73084752516,
    'weight1':73012488468, 'pair1':74599901844, 'send1':73116535668,
    'weight2':50146822992, 'pair2':51734236368, 'send2':50250870192,
    'weight3':27281157516, 'pair3':28868570892, 'send3':27385204716,
    'audit3':4415492040,
}
# A proposed division of 24 GiB host, 2 GiB per simultaneous H worker
# and 18 GiB for a single GPU worker. See amounts.tsv for limitations.
HOST_MIB = dict(models_cpu=1024, cpu_scratch=512, ipc_extra=256, unpack_peak=4096,
                libs_and_sandbox=6144, features_policy=512, plan_objects=1024,
                digest_work=256, parent_recompute=2048, other_and_reserve=8704)
CPU_MIB = dict(private_pages=1024, H_numeric=128, H_actions=128, H_objects=768)
DEVICE_MIB = dict(model=64, contexts=2048, workspace=12288, inputs_outputs=448, reserve=3584)
FD_MIN = dict(outer=10, parent=17, **{'6':8,'7':10,'8':12})
SEEDS = ('6','7','8')


def allocation():
    def sizes(group):
        return {k:v*MiB for k,v in group.items()}
    return dict(planned=sizes(HOST_MIB), cpu={s:sizes(CPU_MIB) for s in SEEDS},
                allowance={s:32*GiB for s in SEEDS}, gpu=sizes(DEVICE_MIB),
                fd_peak={'outer':64,'parent':64,'6':256,'7':256,'8':256},
                extra={k:30*GiB for k in PAYLOAD})


def compare(profile, net, concurrent, gpu_free, disk_free):
    """All quantities in bytes. net before incremental concurrent commitments.
    No assumption of idle device, unlimited quota or zero competing work.
    Never use output as original evidence or as a decision to issue.
    """
    keys = set(PAYLOAD)
    if set(net)!=keys or set(concurrent)!=keys or set(profile['extra'])!=keys:
        raise ValueError('phase mismatch')
    total = BASE + sum(profile['planned'].values()) + sum(
        sum(profile['cpu'][s].values()) for s in SEEDS)
    rows = {}
    for k, payload in PAYLOAD.items():
        local = payload + profile['extra'][k]
        rows[k] = dict(phase=local, combined_min=max(total,local)+1,
                       residual=net[k]-concurrent[k]-max(total,local)-1)
    return dict(strict_min=total+1, phases=rows,
                gpu_residual=gpu_free-sum(profile['gpu'].values())-1,
                disk_physical_residual=disk_free-2**31)
