"""Wayformer P12 first cell. Only the original verified in-domain process calls this.
No CLI, registration, granting, data discovery, generator fallback or result writer.
The owner supplies an authenticated common_link, generate and combine. No true outcomes.
"""
import math
from ..entry_i import Inputs
from ....wire29h import need

WORLDS = ('blank', 'direct', 'move', 'both')
STAGES = ('total', 'read') + tuple(w + '/' + name for w in WORLDS
                                      for name in ('generate', 'fit', 'downstream'))
N = 2000


def _number(x):
    return type(x) in (float, int) and math.isfinite(x) and x >= 0


def check_resources(report):
    """No sample gaps recorded by the original meter. A sampled peak is not an upper bound."""
    stages = report.get('stages')
    need(type(stages) is dict and tuple(stages) == STAGES, 'WF_MEASURE_STAGES')
    need(report.get('resource_error') is None and 'resource_error' in report
         and 'failure_class' not in report and type(report.get('coverage')) is str
         and bool(report['coverage']) and _number(report.get('period_s')) and report['period_s'] > 0
         and type(report.get('seen_processes')) is int and report['seen_processes'] >= 1, 'WF_MEASURE_TREE')
    for item in stages.values():
        need(item.get('status') == 'ok' and all(type(item.get(x)) is str and item[x] for x in ('start','end'))
             and type(item.get('misses')) is int and item['misses'] == 0
             and _number(item.get('seconds')) and _number(item.get('largest_step_s'))
             and all(type(item.get(x)) is int and item[x] > 0
                     for x in ('tree_peak_rss_bytes','samples','max_processes')), 'WF_MEASURE_ROW')


class FirstCell:
    """One attempt. No callable here can mint a decision. The installed owner verifies
    all code and process identities before entry. take_verified is consumed inside read.
    generate(cell, view, world) -> ('Wayformer','F0',world, rows) in original order.
    combine(cell, outer, prepared, fold) -> weights, extras during this fold only.
    These are in-domain callback arguments. No per-window or fold material is exported.
    """
    def __init__(self, take_verified, common, generate, combine):
        self._pending = (take_verified, common, generate, combine)

    def run(self, report):
        args, self._pending = self._pending, None
        need(args is not None, 'WF_ALREADY_USED')
        need(type(report) is dict and not report, 'WF_NEW_REPORT')
        try:
            take, host, generate, combine = args
            need(all(callable(x) for x in (take, generate, combine, getattr(host,'four',None),
                                          getattr(host,'original_draws',None)))
                 and getattr(host,'WORLDS',None) == WORLDS
                 and getattr(getattr(host,'paired_h',None),'N',None) == N, 'WF_PORTS')
            inputs = Inputs(take)
            finished = 0
            active = None
            current = None
            blocks = 0

            def generate_one(cell, view, world):
                nonlocal current, active, blocks
                need(finished < len(WORLDS) and active is None and world == WORLDS[finished]
                     and cell.name == 'Wayformer' and view is inputs.view and view.name == 'F0'
                     and view.axis == cell.keys, 'WF_WORLD_SEQUENCE')
                if current is None:
                    current = cell
                need(cell is current, 'WF_CELL_REPLACED')
                active = world
                blocks = 0
                return generate(cell, view, world)

            def combine_one(cell, outer):
                nonlocal blocks
                need(active is not None and cell is current and blocks < 15
                     and (outer.seed, outer.a) == divmod(blocks, 5), 'WF_BLOCK_SEQUENCE')
                # AttachedFit also checks all y by object identity, every original key and anchor.
                prepared, fold = inputs.fit.current(outer)
                out = combine(cell, outer, prepared, fold)
                blocks += 1
                return out

            def paired(cell, rows):
                nonlocal active, finished
                need(cell is current and active is not None and blocks == 15
                     and len(rows) == 3*len(cell.live), 'WF_PAIRED_SUPPORT')
                # Same full support schedule as common_link. No subset reshuffle.
                answer = host.original_draws(cell, rows)
                need(type(answer) is tuple and len(answer) == 6 and
                     len(answer[2]) == len(answer[3]) == N, 'WF_PAIRED_COUNT')
                # Preserve undefined draws and the original None for an undefined interval.
                active = None
                finished += 1
                return answer

            result = inputs.run(host, generate_one, combine_one, paired, report)
            need(finished == len(WORLDS) and active is None and tuple(result) == WORLDS, 'WF_CELL_CLOSURE')
            check_resources(report)
            return result
        except Exception as exc:
            report.setdefault('failure_class', type(exc).__name__)
            raise
