"""Wayformer fold handoff inside the holder process, immediately before wf_packet."""
import numpy as np


def retain_fold(p, f, consume_fold):
    """Use wf_packet(p, retain_fold(p, f, consume_fold)) on the existing iterator.

    The consumer receives outer-test rows in original order, including empty
    menus. Both index and source refer to the full axis. Candidate indices are
    zero-based within each arm's complete grid, distinct from its threshold grid.
    """
    idx = np.flatnonzero(f.test)
    # The original selectors return the winning dict itself, even on ties.
    selected = {name: next(i for i, row in enumerate(f.grids[name]) if row is pick)
                for name, pick in f.choices.items()}
    grids = {name: tuple(row.copy() for row in rows) for name, rows in f.grids.items()}
    choices = {name: grids[name][i] for name, i in selected.items()}

    def project(arm, policy):
        row = dict(policy=policy, act=arm.act[idx], raw_mm=arm.raw_mm[idx],
                   move_mm=arm.move_mm[idx], gain_mm=arm.gain_mm[idx],
                   score=None if arm.score is None else arm.score[idx])
        if policy in ("S", "Sdonor"):
            # Keep pre-gate winners even on abstentions. Never index a menu by -1.
            row.update(prior_mm=arm.prior_mm[idx], source=arm.source[idx],
                       j=arm.j[idx], position=arm.position[idx],
                       actions=tuple(arm.actions[i] for i in idx),
                       executed_position=arm.executed_position[idx])
        return row

    arms = {name: project(arm, name) for name, arm in f.arms.items()}
    arms["T"] = project(f.T, "S")
    arms["R"] = project(f.R, "Sdonor")
    # No conversion of +/-inf thresholds, missing scores or signed increments.
    consume_fold(cell=p.cell.name, tag=f.tag, outer=f.outer, index=idx,
                 axis=tuple(p.dev.window_id[i] for i in idx), repl=p.dev.repl[idx],
                 grids=grids, selected=selected, choices=choices, arms=arms)
    return f
