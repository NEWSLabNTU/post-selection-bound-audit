"""Optional original-holder input assembly for split24.execute.
The coordinator authenticates actual site & schedule receipts before calling.
No CLI, credentials, control events, logs, guest, issuance, probes or defaults.
Uses net available bytes after existing allocations. Concurrent values are
only scheduled increases not yet charged. All costs require original evidence.
"""
from types import SimpleNamespace as NS
import os
import time

SITE_FIELDS = ('host uid boot valid_from_ns valid_until_ns executor quota_basis runtime_basis '
               'domain_basis evidence binaries gpu_uuid gpu_index compute_pids controls '
               'planned cpu allowance gpu limits source_conflicts').split()
SCHEDULE_FIELDS = ('assigned order_resolved exit_restricted uninterrupted start_ns end_ns '
                   'full_run_ns fd_room fd_peak extra concurrent net release_basis').split()
COMMON = ('run grant manifest host uid boot quota_basis runtime_basis domain_basis '
          'source_conflicts').split()


def prepare(host, bundle, registry, site, schedule):
    """site, schedule are already authenticated in-process namespaces.
    Nested values are data dictionaries. Operator socket already charged in the live FD baseline.
    schedule.sha256 and site.release_pin are digests of the coordinator's
    original schedule and release bytes. No self-certifying raw envelope.
    """
    need = host.need
    need(site.authenticated is schedule.authenticated is True)
    need(registry.identity['parent'] == os.getpid())
    need(registry.identity['coord'] == host.COORD)
    need(registry.identity['release'] == site.release_pin)
    need(registry.identity['schedule'] == schedule.sha256)
    need(site.executor == host.ORIGIN and site.target == '241')
    need(registry.expiry >= time.time_ns()+schedule.full_run_ns)
    need(schedule.fd_peak['outer'] >= 10)
    need(all(getattr(site,k)==getattr(schedule,k) for k in COMMON))
    bound = host.Bound(bundle)
    o, phase, inputs = (bound.role(k) for k in ('o','phase','inputs'))
    need(site.run == schedule.assigned == o.RUN and site.grant == o.GRANT)
    need(site.manifest == o.MANIFEST and registry.plan == bound.assets['PLAN.tsv'])
    need(schedule.release_basis == site.evidence['mtr_accept_release'])
    need(site.reviews == o.REVIEWS+[bound.role('adapter').FINAL])
    need(site.objects_sha256 == o.OBJECTS and site.pins_sha == inputs.PINS)
    need(site.plan_sha == inputs.PLAN)
    # Recompute the minimum residual under every stage. Keep both the
    # original strict reservation and overlap test, without adding them.
    assessment = NS(authenticated=schedule.authenticated,
                    **{k:getattr(schedule,k) for k in COMMON+SCHEDULE_FIELDS})
    phase.check_scope(assessment)
    phase.capacity(assessment.net, assessment.extra, assessment.concurrent)
    record = NS(authenticated=site.authenticated,
                **{k:getattr(site,k) for k in SITE_FIELDS+
                   'run grant manifest target reviews objects_sha256 pins_sha plan_sha'.split()})
    limits = inputs.effective_limits(record.limits)
    residual = min(assessment.net[k]-assessment.concurrent[k] for k in phase.phases())
    ram = min(residual, min(limits['ram'].values()))
    o.positive(ram)
    record.limits = dict(record.limits, ram=dict(record.limits['ram'],available=ram))
    # No issuer method called. The live host repeats the original admission
    # immediately before P, including identity, binary, GPU, FD and RAM checks.
    bound.role('resources').compute(o,bound.role('activation'),record.planned,record.cpu,
                                    record.allowance,record.gpu,inputs.effective_limits(record.limits))
    return record, assessment
