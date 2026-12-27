"""Review candidate under bridge.site18 only. C/D/E, separate from the frozen AB tree.
The original trusted operator supplies all signed plans, registered capabilities,
pre-attested dedicated pipe endpoints, consumer and runtime. No CLI or authority."""
import os
import pwd
import socket
from pathlib import Path
from . import link18
from .admission import PINS
from .routes_c18 import Routes
from .transfer import ACT, B1, B2, INDEX, SEEDS, WEIGHTS, need, pinned, sha
from .reader import ident

LINK = 'aefb6181e1c5151fd5fe495da14941f4026e4e85802fad61d5dcae6641413522'
MAIN = 'ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c'
HOST = {'118': 'newslab-118-server', '241': 'newslab-server-241'}
EVIDENCE = (
    'original_retention', 'CL1205_preserved', 'three_B1_closes',
    'three_B2_private_closes', 'three_B3_intakes', 'three_B4_rebinds',
    'reader_code', 'same_environment', 'same_support_exclusions',
    'independent_review', 'positive_control_disposition',
    'no_outcome_based_selection', 'owner_source_ruling',
)

def original(host):
    need(socket.gethostname() == HOST[host] and pwd.getpwuid(os.getuid()).pw_name == 'thsxw')
    need(sha(Path(link18.__file__).read_bytes()) == LINK and link18.MERGED == MAIN)

def proposal_from_pins(evidence):
    # Supplied by the responsible reviewers. The disposition fixes the method
    # in advance. It is never an assertion of a completed K6 measurement.
    fields = {name: evidence[name] for name in EVIDENCE}
    for value in fields.values():
        pinned(value)
    return dict(fields, model='DenseTNT', seeds=list(SEEDS), B1=B1, B2=B2,
                actions=ACT, index=INDEX)

def evidence241(registry, evidence, decision):
    original('241')
    proposal = proposal_from_pins(evidence)
    need(decision['scope'] == 'evidence-only' and decision['proposal'] == ident(proposal))
    # downstream.b5 owns the sole claim and original intake/rebind checks.
    return link18.evidence_only(registry, proposal, decision)

def private_context(host, scope, source, receiver, reading, observed, supervisor, signer):
    original(host)
    need(scope in ('E9', 'T1') and scope == reading['scope'])
    need(observed['host'] == host and observed['user'] == 'thsxw')
    for role, site, plan in (('B2-private-link','118',source), ('table-consumer','241',receiver)):
        need(plan['host'] == site and plan['stage'] == role and plan['reader_scope'] == scope)
        need(plan['model'] == 'DenseTNT' and plan['seeds'] == list(SEEDS))
        need(plan['weights'] == {str(s): WEIGHTS[s] for s in SEEDS})
        need(plan['pins'] == PINS and plan['through_B3'] is False)
        need(plan['payload_only'] == 'restricted-calibration')
        need(plan['transport'] == 'DenseTNT-C18-pc-memory' and plan['direct'] is False)
        need(plan['pc_decrypt'] is False and plan['pc_persist'] is False)
        pinned(plan['public_check'])
    need(source['public_check'] == receiver['public_check'])
    need(ident(receiver) == reading['table_plan'])
    # Only this side gets live handles. Remote grant metadata stays under
    # the original restricted custody. Never use DenseRoutes or a file relay.
    return Routes(supervisor, signer, source['public_check'])

def provide118(scope, registry, source, receiver, reading, observed, supervisor, signer):
    pipes = private_context('118', scope, source, receiver, reading, observed, supervisor, signer)
    # No pre-open. The original provider waits for the matching table-ready
    # message, consumes its one claim and validates the same bytes in memory.
    return link18.provide(registry, source, receiver, reading, observed, pipes)

def consume241(scope, registry, source, receiver, reading, observed, supervisor, signer,
               cfg, runtime, main, paper, same, out, recipient):
    pipes = private_context('241', scope, source, receiver, reading, observed, supervisor, signer)
    need(cfg['scope'] == scope == runtime.scope and cfg['model'] == 'DenseTNT')
    need(ident(cfg) == reading['configuration'] == receiver['configuration'])
    need(cfg['train_sha'] == receiver['refs'])
    if scope == 'E9':
        need(cfg['plant']['model'] == 'DenseTNT' and cfg['scientific_approval'] == ident(cfg['plant']))
    # The original T1 release authority owns the measured K6 determination.
    # No B5 record or E9 reservation can substitute for its release.
    return link18.read(registry, source, receiver, reading, observed, pipes,
                       cfg, runtime, main, paper, same, out, recipient)
