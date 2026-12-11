"""CL788 seed 20261008 packing investigation, Part A reader (dispatch aa4a2da6).

Reads the stopped 08 certificate comparison and writes nothing. The same bytes run locally
on stand-in trees and on 142 (embedded by build_s08_reader_script_20261206_01.py and passed
to python with -c, so no file is created for the program).

Order:
  A6 start: CUDA_VISIBLE_DEVICES must be empty; snapshot of every entry in the read folders.
  A1: RECEIPT, DIFFERENCES, formal INDEX, certificate INDEX and the two bundle files are
      bound to their expected digests before any DIFFERENCES row is parsed; the receipt
      fields must name the same formal, certificate and differences digests.
  A3: one pass over every DIFFERENCES row (the bytes that were hashed); totals vs receipt.
  A2: COMPLETE scope, HEADER identity fields and roles, the two INDEX window lists.
  A4: zero-based position of each above-line, maximum and flipped action, found separately
      in both INDEX files.
  A5: only the stored rows of the flipped actions; each shard is checked against INDEX
      before its row is read; the metrics are recomputed with the compare_window
      expressions (packing.py) on a one-row batch.
  A6 end: RECEIPT and DIFFERENCES digests again; the snapshot again.

Every result line starts with CL788_S08_INVESTIGATION. Exit codes, first match wins:
5 something changed in the read folders or in the RECEIPT/DIFFERENCES digests;
2 stopped on an identity, scope, alignment or shard-digest failure (later steps not run);
3 integrity failure (unreachable flip, or stored Top-1 not the first maximum);
4 a recomputed flip metric differs from DIFFERENCES; 0 every property holds.
"""
import io
import json
import math
import os
import sys
import zipfile
from datetime import datetime
from hashlib import sha256
from pathlib import Path

import numpy as np

PREFIX = "CL788_S08_INVESTIGATION"
FRAMES = 30
MODES, FUTURE, CHANNELS = 6, 60, 5
LINE_MM = 0.1
PROBABILITY_TOLERANCE = 1e-6
METRICS = ("e_mm", "e6_mm", "max_xy_mm", "formal_margin", "certificate_margin", "max_probability_difference")
COMPARED = ("e_mm", "e6_mm", "max_xy_mm", "formal_top1", "certificate_top1", "top1_flip", "formal_margin",
            "certificate_margin", "max_probability_difference", "flip_reachable")
IDENTITY_FIELDS = ("window_id", "key", "vehicle_day", "slot_ids", "candidate_ids", "actions", "input_sha256")
COMMON_HEADER = ("model", "cache_sha256", "code_sha256", "K", "slots", "store")
BUNDLE_FILES = ("cl471_wayformer_training/cl787_stage_a/wfledger/packing.py",
                "cl788_wayformer_ledger_stage_b/code/packing_gate.py")


class StopRead(Exception):
    pass


def now():
    return datetime.now().astimezone().isoformat(timespec="milliseconds")


def emit(kind, value):
    print(PREFIX, json.dumps(dict(kind=kind, value=value), sort_keys=True, allow_nan=False), flush=True)


def digest_bytes(data):
    return sha256(data).hexdigest()


def digest_file(path):
    h = sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(8 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def snapshot(directories):
    """Size, mtime_ns, ctime_ns and inode of every entry directly inside each folder."""
    table = {}
    for directory in directories:
        with os.scandir(directory) as entries:
            for entry in entries:
                st = entry.stat(follow_symlinks=False)
                table[entry.path] = [st.st_size, st.st_mtime_ns, st.st_ctime_ns, st.st_ino]
    return table


def compare_snapshots(before, after):
    added = sorted(set(after) - set(before))
    removed = sorted(set(before) - set(after))
    changed = sorted(p for p in set(before) & set(after) if before[p] != after[p])
    return dict(added=added, removed=removed, changed=changed, same=not (added or removed or changed))


def bind(path, expected, label, step, seen=None, name=None):
    data = Path(path).read_bytes()
    actual = digest_bytes(data)
    if seen is not None:
        seen[name] = actual
    if actual != expected:
        raise StopRead(step + " identity differs: " + label + " expected " + expected + " observed " + actual)
    return data, dict(path=str(path), sha256=actual, bytes=len(data))


def action_key(row):
    return (row["window_id"], json.dumps(row["action"], sort_keys=True))


def window_identity_digest(window):
    values = [window[k] for k in IDENTITY_FIELDS]
    return digest_bytes(json.dumps(values, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))


def read_npy_row(archive, member, row_index):
    """Seek to one action row of a stored .npy member; other rows are not decoded."""
    with archive.open(member + ".npy") as stream:
        version = np.lib.format.read_magic(stream)
        if version == (1, 0):
            shape, fortran, dtype = np.lib.format.read_array_header_1_0(stream)
        elif version == (2, 0):
            shape, fortran, dtype = np.lib.format.read_array_header_2_0(stream)
        else:
            raise StopRead("A5 unsupported stored NPY version in " + member)
        if fortran or dtype.hasobject or not 0 <= row_index < shape[0]:
            raise StopRead("A5 unsupported stored array layout in " + member)
        row_shape = tuple(shape[1:])
        size = math.prod(row_shape) * dtype.itemsize
        stream.seek(row_index * size, 1)
        payload = stream.read(size)
        if len(payload) != size:
            raise StopRead("A5 incomplete stored action row in " + member)
        return np.frombuffer(payload, dtype=dtype).reshape(row_shape).copy(), tuple(shape), str(dtype)


def recompute(formal, certificate):
    """compare_window (packing.py:25-50) on a one-row batch."""
    ft, fp, fi = formal
    ct, cp, ci = certificate
    ft, ct = ft[None][:, :, :FRAMES, :2].astype(np.float64), ct[None][:, :, :FRAMES, :2].astype(np.float64)
    fi, ci = np.array([fi]), np.array([ci])
    fp, cp = fp[None], cp[None]
    f = np.arange(len(fi))
    selected = ft[f, fi] - ct[f, ci]
    e = 1000 * np.hypot(selected[..., 0], selected[..., 1]).mean(axis=1)
    mode_delta = ft - ct
    distances = 1000 * np.hypot(mode_delta[..., 0], mode_delta[..., 1])
    e6 = distances.mean(axis=2).max(axis=1)
    coordinates = distances.max(axis=(1, 2))
    fp, cp = fp.astype(np.float64), cp.astype(np.float64)
    ordered_f, ordered_c = np.sort(fp, axis=1), np.sort(cp, axis=1)
    margin_f = ordered_f[:, -1] - ordered_f[:, -2]
    margin_c = ordered_c[:, -1] - ordered_c[:, -2]
    max_probability_difference = np.max(np.abs(fp - cp), axis=1)
    values = dict(e_mm=float(e[0]), e6_mm=float(e6[0]), max_xy_mm=float(coordinates[0]),
                  formal_top1=int(fi[0]), certificate_top1=int(ci[0]), top1_flip=bool(fi[0] != ci[0]),
                  formal_margin=float(margin_f[0]), certificate_margin=float(margin_c[0]),
                  max_probability_difference=float(max_probability_difference[0]),
                  flip_reachable=bool(margin_f[0] <= 2 * max_probability_difference[0]))
    return values, ft[0], ct[0], distances[0]


def main(argv):
    (root, seed_dir, attempt_name, receipt_sha, differences_sha, formal_sha, certificate_sha,
     certificate_header_sha, certificate_complete_sha, packing_py_sha, packing_gate_sha,
     windows_expected, actions_expected, differences_bytes_expected) = argv
    windows_expected, actions_expected = int(windows_expected), int(actions_expected)
    differences_bytes_expected = int(differences_bytes_expected)
    root = Path(root)
    work = root / seed_dir
    attempt = work / attempt_name
    formal_dir, certificate_dir, compare_dir = work / "formal", attempt / "ledger", attempt / "compare"
    watched = [work, formal_dir, attempt, certificate_dir, compare_dir]
    watched += [(root / "bundle" / name).parent for name in BUNDLE_FILES]
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "":
        emit("stopped", dict(reason="A6 CUDA_VISIBLE_DEVICES is not empty: " + repr(os.environ.get("CUDA_VISIBLE_DEVICES")),
                             at=now()))
        return 2
    before = snapshot(watched)
    emit("started", dict(at=now(), python=sys.version.split()[0], numpy=np.__version__, cuda_visible_devices="",
                         pid=os.getpid(), watched=[str(d) for d in watched], watched_entries=len(before),
                         arguments=dict(root=str(root), seed_dir=seed_dir, attempt=attempt_name,
                                        receipt_sha256=receipt_sha, differences_sha256=differences_sha,
                                        formal_index_sha256=formal_sha, certificate_index_sha256=certificate_sha,
                                        certificate_header_sha256=certificate_header_sha,
                                        certificate_complete_sha256=certificate_complete_sha,
                                        packing_py_sha256=packing_py_sha, packing_gate_sha256=packing_gate_sha,
                                        windows=windows_expected, actions=actions_expected,
                                        differences_bytes=differences_bytes_expected)))
    outcome = dict(integrity=[], metric_mismatches=[], stopped=None, start_digests={})
    try:
        run(root, formal_dir, certificate_dir, compare_dir, receipt_sha, differences_sha, formal_sha,
            certificate_sha, certificate_header_sha, certificate_complete_sha, packing_py_sha, packing_gate_sha,
            windows_expected, actions_expected, differences_bytes_expected, outcome)
    except StopRead as stop:
        outcome["stopped"] = str(stop)
        emit("stopped", dict(reason=str(stop), at=now()))
    # End digests are compared with the digests this run observed at the start (A1), when it got that far;
    # the snapshot covers sizes, mtimes, ctimes and inodes in every case.
    end = dict(receipt=digest_file(compare_dir / "RECEIPT.json"),
               differences=digest_file(compare_dir / "DIFFERENCES.jsonl"))
    start = outcome["start_digests"]
    digests_same = {k: (end[k] == start[k]) if k in start else "not hashed at start" for k in end}
    changes = compare_snapshots(before, snapshot(watched))
    same = changes["same"] and all(v is True or v == "not hashed at start" for v in digests_same.values())
    emit("A6_nothing_changed", dict(start_digests=start, end_digests=end, digests_same=digests_same,
                                    snapshot=changes, holds=same))
    if not same:
        code = 5
    elif outcome["stopped"] is not None:
        code = 2
    elif outcome["integrity"]:
        code = 3
    elif outcome["metric_mismatches"]:
        code = 4
    else:
        code = 0
    emit("finished", dict(at=now(), exit_code=code, stopped=outcome["stopped"],
                          integrity_failures=len(outcome["integrity"]),
                          metric_mismatches=len(outcome["metric_mismatches"]), read_folders_unchanged=same,
                          full_comparison_rerun=False, predictions_regenerated=False))
    return code


def run(root, formal_dir, certificate_dir, compare_dir, receipt_sha, differences_sha, formal_sha, certificate_sha,
        certificate_header_sha, certificate_complete_sha, packing_py_sha, packing_gate_sha, windows_expected,
        actions_expected, differences_bytes_expected, outcome):
    # A1: identities before any row.
    receipt_bytes, receipt_ref = bind(compare_dir / "RECEIPT.json", receipt_sha, "RECEIPT", "A1",
                                      outcome["start_digests"], "receipt")
    receipt = json.loads(receipt_bytes)
    named = dict(formal=receipt.get("formal_sha256"), certificate=receipt.get("certificate_sha256"),
                 differences=receipt.get("differences_sha256"))
    if named != dict(formal=formal_sha, certificate=certificate_sha, differences=differences_sha):
        raise StopRead("A1 receipt fields name other digests: " + json.dumps(named, sort_keys=True))
    differences_bytes, differences_ref = bind(compare_dir / "DIFFERENCES.jsonl", differences_sha, "DIFFERENCES", "A1",
                                              outcome["start_digests"], "differences")
    if len(differences_bytes) != differences_bytes_expected:
        raise StopRead("A1 DIFFERENCES size differs: " + str(len(differences_bytes)))
    formal_index_bytes, formal_ref = bind(formal_dir / "INDEX.json", formal_sha, "formal INDEX", "A1")
    certificate_index_bytes, certificate_ref = bind(certificate_dir / "INDEX.json", certificate_sha,
                                                    "certificate INDEX", "A1")
    identities = dict(packing=receipt_ref, differences=differences_ref, formal=formal_ref, certificate=certificate_ref)
    for name, expected in zip(BUNDLE_FILES, (packing_py_sha, packing_gate_sha)):
        identities[name] = bind(root / "bundle" / name, expected, name, "A1")[1]
    emit("A1_identities_verified_before_rows", dict(identities=identities, receipt=receipt))

    # A3: every DIFFERENCES row once, from the hashed bytes.
    emit("A3_stream_started", dict(at=now()))
    count = 0
    crossings, flips, maximum_rows = [], [], []
    crossing_windows, flip_windows = {}, set()
    maximum = -1.0
    e_max = e6_max = 0.0
    e_over = e6_over = 0
    for line_number, line in enumerate(io.BytesIO(differences_bytes), 1):
        row = json.loads(line)
        for name in METRICS:
            value = row[name]
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
                raise StopRead("A3 invalid metric " + name + " at line " + str(line_number))
        if row["top1_flip"] != (row["formal_top1"] != row["certificate_top1"]):
            raise StopRead("A3 top1_flip disagrees with the two Top-1 indices at line " + str(line_number))
        count += 1
        x = row["max_xy_mm"]
        e_max, e6_max = max(e_max, row["e_mm"]), max(e6_max, row["e6_mm"])
        e_over += row["e_mm"] > LINE_MM
        e6_over += row["e6_mm"] > LINE_MM
        if x > maximum:
            maximum, maximum_rows = x, [dict(differences_line=line_number, **row)]
        elif x == maximum:
            maximum_rows.append(dict(differences_line=line_number, **row))
        if x > LINE_MM:
            crossings.append(dict(differences_line=line_number, **row))
            crossing_windows[row["window_id"]] = crossing_windows.get(row["window_id"], 0) + 1
        if row["top1_flip"]:
            rule = row["formal_margin"] <= 2 * row["max_probability_difference"]
            flips.append(dict(differences_line=line_number, registered_rule_from_margins=rule, **row))
            flip_windows.add(row["window_id"])
            if not (row["flip_reachable"] is True and rule):
                outcome["integrity"].append(dict(property="A5 reachability", differences_line=line_number,
                                                 flip_reachable_field=row["flip_reachable"], rule_from_margins=rule))
    del differences_bytes
    totals = dict(rows=count, flips=len(flips), maximum=maximum)
    if (count, len(flips), maximum) != (receipt["actions"], receipt["top1_flips"], receipt["max_xy_mm"]):
        raise StopRead("A3 stream totals differ from the receipt: " + json.dumps(totals, sort_keys=True))
    if count != actions_expected:
        raise StopRead("A3 row count differs from the closeout count: " + str(count))
    crossing_keys = {action_key(r) for r in crossings}
    counts = dict(actions=count, coordinate_over_0_1_mm_actions=len(crossings),
                  coordinate_over_0_1_mm_windows=len(crossing_windows), crossing_windows=crossing_windows,
                  maximum_mm=maximum, maximum_rows=maximum_rows, top1_flip_actions=len(flips),
                  top1_flip_windows=len(flip_windows),
                  flip_and_coordinate_over_actions=sum(action_key(r) in crossing_keys for r in flips),
                  flip_and_coordinate_over_windows=len({r["window_id"] for r in flips
                                                        if action_key(r) in crossing_keys}),
                  common_windows_even_if_different_action=len(flip_windows & set(crossing_windows)),
                  e_max_mm=e_max, e6_max_mm=e6_max, e_over_0_1_mm_actions=e_over, e6_over_0_1_mm_actions=e6_over,
                  over_line_share_of_actions=len(crossings) / count, stream_totals_equal_receipt=True)
    emit("A3_counts", counts)

    # A2: scope, headers, window lists. Retain only the windows of interesting actions.
    interesting = {r["window_id"] for r in crossings + flips + maximum_rows}
    indexes, headers, scope = {}, {}, {}
    window_digests = {}
    for role, directory, index_bytes, expected_index in (
            ("formal", formal_dir, formal_index_bytes, formal_sha),
            ("certificate", certificate_dir, certificate_index_bytes, certificate_sha)):
        index = json.loads(index_bytes)
        header_bytes, header_ref = bind(directory / "HEADER.json", index["header_sha256"], role + " HEADER", "A2")
        if role == "certificate" and header_ref["sha256"] != certificate_header_sha:
            raise StopRead("A2 certificate HEADER differs from the closeout reading: " + header_ref["sha256"])
        headers[role] = json.loads(header_bytes)
        complete_bytes = (directory / "COMPLETE.json").read_bytes()
        complete_ref = dict(path=str(directory / "COMPLETE.json"), sha256=digest_bytes(complete_bytes),
                            bytes=len(complete_bytes))
        if role == "certificate" and complete_ref["sha256"] != certificate_complete_sha:
            raise StopRead("A2 certificate COMPLETE differs from the closeout reading: " + complete_ref["sha256"])
        complete = json.loads(complete_bytes)
        if (complete.get("ledger_sha256"), complete.get("windows"), complete.get("actions")) != (
                expected_index, windows_expected, actions_expected):
            raise StopRead("A2 " + role + " COMPLETE scope differs: " + json.dumps(complete, sort_keys=True))
        rows = index["windows"]
        listed_actions = sum(len(r["actions"]) for r in rows)
        if len(rows) != windows_expected or listed_actions != actions_expected:
            raise StopRead("A2 " + role + " INDEX count differs: " + str(len(rows)) + " windows, "
                           + str(listed_actions) + " actions")
        window_digests[role] = [window_identity_digest(r) for r in rows]
        indexes[role] = {r["window_id"]: r for r in rows if r["window_id"] in interesting}
        scope[role] = dict(header=header_ref, complete=complete_ref, complete_content=complete,
                           index_windows=len(rows), index_actions=listed_actions)
        del index, rows
    if window_digests["formal"] != window_digests["certificate"]:
        first = next((i for i, (a, b) in enumerate(zip(window_digests["formal"], window_digests["certificate"]))
                      if a != b), min(len(window_digests["formal"]), len(window_digests["certificate"])))
        raise StopRead("A2 INDEX window lists differ at window position " + str(first))
    for field in COMMON_HEADER:
        if headers["formal"].get(field) != headers["certificate"].get(field):
            raise StopRead("A2 HEADER field differs: " + field)
    if headers["formal"].get("packing") != "formal" or headers["certificate"].get("packing") != "certificate":
        raise StopRead("A2 packing roles differ")
    list_digest = digest_bytes("\n".join(window_digests["formal"]).encode("ascii"))
    emit("A2_scope_headers_window_lists", dict(
        scope=scope, header_identity={k: headers["formal"][k] for k in COMMON_HEADER},
        roles=dict(formal=headers["formal"]["packing"], certificate=headers["certificate"]["packing"]),
        batch_size=dict(formal=headers["formal"].get("batch_size"), certificate=headers["certificate"].get("batch_size")),
        window_lists_equal=True, window_identity_fields=list(IDENTITY_FIELDS), window_list_digest=list_digest))

    # A4: positions from both INDEX files.
    def locate(r):
        found = {}
        for role in ("formal", "certificate"):
            window = indexes[role].get(r["window_id"])
            if window is None:
                raise StopRead("A4 window missing in " + role + " INDEX: " + r["window_id"])
            positions = [i for i, a in enumerate(window["actions"]) if a == r["action"]]
            if len(positions) != 1:
                raise StopRead("A4 action not unique in " + role + " INDEX at line " + str(r["differences_line"]))
            found[role] = (positions[0], window["input_sha256"][positions[0]])
        if found["formal"][0] != found["certificate"][0]:
            raise StopRead("A4 positions differ at line " + str(r["differences_line"]))
        if not found["formal"][1] == found["certificate"][1] == r["input_sha256"]:
            raise StopRead("A4 input digest differs at line " + str(r["differences_line"]))
        r["action_index_zero_based"] = found["formal"][0]
        r["position_formal_index"] = found["formal"][0]
        r["position_certificate_index"] = found["certificate"][0]
        r["window_key"] = indexes["formal"][r["window_id"]]["key"]

    for r in crossings + maximum_rows + flips:
        locate(r)
    for r in crossings:
        emit("A4_above_line_action", dict(
            window_id=r["window_id"], action=r["action"], input_sha256=r["input_sha256"],
            differences_line=r["differences_line"], action_index_zero_based=r["action_index_zero_based"],
            position_formal_index=r["position_formal_index"],
            position_certificate_index=r["position_certificate_index"],
            slot=r["action"].get("slot"), candidate=r["action"].get("candidate"), max_xy_mm=r["max_xy_mm"],
            e_mm=r["e_mm"], e6_mm=r["e6_mm"], formal_top1=r["formal_top1"], certificate_top1=r["certificate_top1"],
            top1_flip=r["top1_flip"], window_key=r["window_key"], difference=r))
    emit("A4_maximum_rows", maximum_rows)

    # A5: stored rows of the flipped actions only.
    shards = {}

    def shard(role, wid):
        if (role, wid) not in shards:
            directory = formal_dir if role == "formal" else certificate_dir
            path = directory / (wid + ".npz")
            data, ref = bind(path, indexes[role][wid]["shard_sha256"], role + " shard " + wid, "A5 before row")
            shards[(role, wid)] = (data, ref)
        return shards[(role, wid)]

    for r in flips:
        wid, position = r["window_id"], r["action_index_zero_based"]
        stored, checks, refs = {}, {}, {}
        for role in ("formal", "certificate"):
            data, refs[role] = shard(role, wid)
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                t, t_shape, t_dtype = read_npy_row(archive, "trajectory", position)
                p, p_shape, p_dtype = read_npy_row(archive, "probability", position)
                top, top_shape, top_dtype = read_npy_row(archive, "top1", position)
            count_actions = len(indexes[role][wid]["actions"])
            layout_ok = (t_shape == (count_actions, MODES, FUTURE, CHANNELS) and p_shape == (count_actions, MODES)
                         and top_shape == (count_actions,) and t_dtype == "float32" and p_dtype == "float32"
                         and top_dtype == "int16")
            if not layout_ok:
                raise StopRead("A5 stored layout differs from (count, 6, 60, 5) float32 / (count, 6) float32 / "
                               "(count,) int16 in " + role + " shard " + wid + ": " + json.dumps(
                                   [t_shape, t_dtype, p_shape, p_dtype, top_shape, top_dtype]))
            p64 = p.astype(np.float64)
            probability_ok = bool(np.isfinite(p).all() and np.all(p >= 0) and np.all(p <= 1)
                                  and abs(float(p.sum(dtype=np.float64)) - 1) <= PROBABILITY_TOLERANCE)
            first_maximum = int(np.argmax(p))
            checks[role] = dict(trajectory_finite=bool(np.isfinite(t).all()), probability_valid=probability_ok,
                                stored_top1=int(top), first_maximum=first_maximum,
                                stored_top1_is_first_maximum=int(top) == first_maximum,
                                probability_sum_float64=float(p64.sum()), layout=[list(t_shape), t_dtype,
                                                                                  list(p_shape), p_dtype,
                                                                                  list(top_shape), top_dtype])
            if not checks[role]["stored_top1_is_first_maximum"]:
                outcome["integrity"].append(dict(property="A5 first maximum", role=role,
                                                 differences_line=r["differences_line"], stored_top1=int(top),
                                                 first_maximum=first_maximum))
            if not (checks[role]["trajectory_finite"] and probability_ok):
                outcome["integrity"].append(dict(property="A5 stored values", role=role,
                                                 differences_line=r["differences_line"], checks=checks[role]))
            stored[role] = (t, p, int(top))
        values, ft, ct, distances = recompute(stored["formal"], stored["certificate"])
        mismatches = [dict(field=k, differences=r[k], recomputed=values[k]) for k in COMPARED if values[k] != r[k]]
        for m in mismatches:
            outcome["metric_mismatches"].append(dict(differences_line=r["differences_line"], **m))
        fi, ci = values["formal_top1"], values["certificate_top1"]
        separation = {}
        for role, traj in (("formal", ft), ("certificate", ct)):
            delta = traj[fi] - traj[ci]
            separation[role + "_selected_modes_mean_distance_mm"] = float(
                (1000 * np.hypot(delta[:, 0], delta[:, 1])).mean())
        emit("A5_flipped_action", dict(
            difference=r, recomputed=values, metric_mismatches=mismatches, stored_checks=checks,
            registered_reachability=dict(formal_margin=r["formal_margin"],
                                         twice_max_probability_difference=2 * r["max_probability_difference"],
                                         holds=r["formal_margin"] <= 2 * r["max_probability_difference"]),
            probabilities=dict(formal=stored["formal"][1].astype(np.float64).tolist(),
                               certificate=stored["certificate"][1].astype(np.float64).tolist()),
            trajectories_first_30_m=dict(formal=ft.tolist(), certificate=ct.tolist()),
            same_index_mode_mean_mm=distances.mean(axis=1).tolist(), mode_separation=separation,
            over_coordinate_investigation_line=action_key(r) in crossing_keys,
            window_has_over_line_action=wid in crossing_windows, shard_refs=refs))
    emit("A5_summary", dict(flips=len(flips), loaded_prediction_rows=2 * len(flips),
                            integrity_failures=outcome["integrity"], metric_mismatches=outcome["metric_mismatches"]))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
