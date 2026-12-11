import json
import numpy as np
import cl240_core as C
import cl474_core as K


def main():
    rng = np.random.default_rng(474)
    groups = {name: {part: K.Group() for part in ("replace", "delete", "legal_delete")}
              for name in ("top1", "min6", "fixed6")}
    for n in range(7):
        count = 12 if n else 1
        y = rng.normal(size=(30, 2))
        xy = y + rng.normal(size=(count, 30, 2))
        xy[:, 0] = y[0]
        if count > 1:
            xy[-1] = xy[0]
        probs = rng.uniform(size=(count, 6))
        traj = np.repeat(xy[:, None], 6, axis=1)
        motion, fields = K.window_fields(traj, probs, y, 0)
        dirs = K.unit(rng.normal(size=(20, 30, 2)))
        kind = np.arange(count)
        selections = {"delete": (kind > 0) & (kind < 6), "replace": kind >= 6}
        if n:
            selections["legal_delete"] = selections["delete"]
        for name, (d, delta, switch, direction) in fields.items():
            for left, right in zip(fields[name], fields["top1"]):
                assert left.tobytes() == right.tobytes(), name
            g = K.project(delta, direction)
            alt = -1000. * np.einsum("mtk,rtk->mr", delta, dirs) / C.SCORE_FRAMES
            for part, mask in selections.items():
                groups[name][part].add(d[mask], g[mask], motion[mask], switch[mask], alt[mask])
    dumps = [json.dumps({p: group.finish() for p, group in groups[name].items()}, sort_keys=True, allow_nan=False)
             for name in groups]
    assert dumps[0] == dumps[1] == dumps[2]
    print("PASS: identical mode copies; raw arrays byte-identical and all aggregate outputs identical")


if __name__ == "__main__":
    main()
