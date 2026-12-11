"""Use fabricated values to verify the B2 public allowlist and B3 extraction."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from metrics import compare_reference, extract_window
from sealed_eval import public_status


def rejects(fn, detail):
    try:
        fn()
    except ValueError as exc:
        assert str(exc) == detail
        print(f"EXPECTED_REJECTION {detail}")
    else:
        raise AssertionError(f"unexpected acceptance: {detail}")


def rows():
    metadata = dict(vehicle_day="fictional-day", recording_id="fictional-rec", N_w=15,
                    slot_ids=["ego"] + [f"slot-{number}" for number in range(1, 15)], cand_ids=["candidate"])
    window = dict(window_id="fictional-window", vehicle_day="fictional-day", recording_id="fictional-rec",
                  N_w=15, L_w=1, scorable="True", J_S0_mm=12, H_w_mm=3, T6_max_abs_mm=0.0)
    actions = [dict(a_type=0, J_top1_mm=12.0, D_mm=0.0)]
    for kind in (1, 2):
        for slot in range(1, 15):
            gain = 2 if kind == 1 else 3
            actions.append(dict(window_id=window["window_id"], a_type=kind, o_slot=slot, o_id=f"slot-{slot}",
                                i_id="" if kind == 1 else "candidate", D_mm=gain, J_top1_mm=12-gain,
                                R_geom_mm=gain, R_switch_mm=0, G_del_mm=2, G_fill_mm=(gain - 2),
                                T6_residual_mm=0))
    return metadata, window, actions


if __name__ == "__main__":
    assert public_status("mx_score", "pass", {"windows": 2915})["counts"] == {"windows": 2915}
    rejects(lambda: public_status("mx_score", "pass", {"mean_mm": 0.0}), "restricted fields in public output")
    metadata, window, actions = rows()
    received = extract_window(window, actions, metadata)
    assert {key: received[key] for key in ("J", "H", "Hdel")} == {"J": 12, "H": 3, "Hdel": 2}
    reports = compare_reference({"w": received}, {"w": {"J": 12, "H": 3, "Hdel": 2}}, {"w": True})
    assert all(row == {"equal_count": 1, "max_abs_diff_mm": 0.0} for row in reports.values())
    rejects(lambda: extract_window(dict(window, N_w=13), actions, metadata), "window N_w differs")
    changed = dict(metadata, N_w=14, cand_ids=[])
    structural = extract_window(dict(window, N_w=14, L_w=0, H_w_mm=0), actions[:15], changed)
    assert structural["H"] == structural["Hdel"] == 0.0
    print("B2_B3_SYNTHETIC_CONTRACTS_PASS")
