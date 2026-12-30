"""Bind independently attested AutoBot row projections to the common A24 entry.

The caller supplies original headers, a full-window Scope and in-domain blocks
from an authorized source. This adapter neither loads nor attests an artifact.
Physical row labels must arrive from each source and are never reconstructed
from the position of a value in a projected array.
"""
from dataclasses import dataclass

import a24_m as common


@dataclass(frozen=True)
class Block:
    stamp: tuple
    physical_rows: tuple
    values: object


@dataclass(frozen=True)
class SeedInput:
    seed: str
    passed: bool
    errors: object
    choices: object


def _field(block, stamp, physical, kind, side):
    common.need(type(block) is Block, side + '-missing')
    common.need(common.same(block.stamp, stamp), side + '-source')
    common.need(type(block.physical_rows) is tuple
                and common.same(block.physical_rows, physical), side + '-physical-order')
    return common.Field(block.stamp, block.physical_rows, kind, block.values)


def _rows(header, scope, payload):
    errors = iter(payload.errors)
    choices = iter(payload.choices)
    end = object()
    for window in scope.windows:
        if not window.eligible:
            yield common.Row(window)
            continue
        physical = common.physical('AutoBot', window)
        stamp = (header.batch, header.model, header.version, payload.seed,
                 window.key, window.fold, window.menu_ref)
        error = _field(next(errors, end), stamp, physical, 'error_mm', 'error')
        kind = 'selection' if scope.route == 'columns' else 'top1_m'
        choice = _field(next(choices, end), stamp, physical, kind, 'choice')
        yield common.Row(window, error, choice)
    common.need(next(errors, end) is end and next(choices, end) is end, 'extra-window-payload')


def _packets(header, scope, seed_inputs):
    for payload in seed_inputs:
        common.need(type(payload) is SeedInput, 'seed-input')
        yield payload.seed, payload.passed, _rows(header, scope, payload)


def evaluate(expected, source, scope, seed_inputs):
    """Return the existing A24 aggregate from one supplied seed stream."""
    return common.autobot(expected, source, scope, _packets(source, scope, seed_inputs))
