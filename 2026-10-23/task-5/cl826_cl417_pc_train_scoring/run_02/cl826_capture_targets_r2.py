"""P2 on 243. Acquire the two training fields through the bound original H5Truth."""

import argparse
import hashlib
from io import BytesIO
from pathlib import Path
import os
import re
import stat
from zipfile import ZipFile, ZIP_DEFLATED

import h5py
import numpy as np

import cl826_bound as B


SOURCE_PATTERN = re.compile(r"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/"
                            r"train-s02-batch-[0-9]{4}-autobot-full(?:-r2)?/0[.]h5")
LABELS = ("center_gt_trajs", "center_gt_trajs_mask")


def file_identity(info):
    return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)


def actual_handle(truth, route, expected):
    route = Path(route)
    B.need(route.resolve(strict=True) == route and truth.f.mode == "r", "route path or mode differs")
    fd = truth.f.id.get_vfd_handle()
    opened = os.fstat(fd)
    B.need(stat.S_ISREG(opened.st_mode) and file_identity(opened) == file_identity(route.stat()),
           "opened handle does not name the route file")
    h = hashlib.sha256()
    pos = 0
    while pos < opened.st_size:
        chunk = os.pread(fd, min(1024 * 1024, opened.st_size - pos), pos)
        B.need(bool(chunk), "read of the route file was short")
        h.update(chunk)
        pos += len(chunk)
    observed = h.hexdigest()
    B.log("P2_OPEN_ROUTE_SHA", path=str(route), bytes=pos, observed=observed, expected=expected)
    B.need(observed == expected, "opened H5 route digest differs")
    B.need(file_identity(os.fstat(fd)) == file_identity(opened), "route changed during digest")
    return fd, file_identity(opened)


def bound_pair(wid, mapping, expected_groups):
    observed = mapping[wid]
    expected = expected_groups[wid]
    B.need(observed == expected, f"wrong H5 group for window {wid}")
    return observed


def checked_link(truth, alias, training):
    link = truth.f.get(alias, getlink=True)
    B.need(isinstance(link, h5py.ExternalLink) and link.path == "/" + alias, f"route alias differs: {alias}")
    source = Path(link.filename)
    if training:
        B.need(SOURCE_PATTERN.fullmatch(str(source)) is not None, f"non-training source: {source}")
    B.need(source.resolve(strict=True) == source, f"source path is not canonical: {source}")
    group = truth.f[alias]
    B.need(group.name == link.path and Path(group.file.filename).resolve(strict=True) == source, "wrong target group")
    return source, group


def h5_text(value):
    return value.decode("utf-8") if isinstance(value, bytes) else str(value)


def compare_history(CB, common, group, arrays, meta):
    B.need(set(common.T1_FIELDS) <= common.H5_INPUT_WHITELIST and not set(common.T1_FIELDS) & set(LABELS),
           "T1 whitelist differs")
    fields = set(common.T1_FIELDS) | {"center_objects_id", "scenario_id"}
    B.need(all(isinstance(group.get(k, getlink=True), h5py.HardLink) for k in fields), "nonlocal history dataset")
    live = {field: group[field][()] for field in common.T1_FIELDS}
    expected = {field: arrays[("s0_" if field in common.AGENT_FIELDS else "w_") + field] for field in common.T1_FIELDS}
    matches = CB.t1_compare(live, expected)
    B.need(set(matches) == set(common.T1_FIELDS) and all(matches.values()),
           f"history differs at {meta['window_id']}: {sorted(k for k in matches if not matches[k])}")
    B.need(h5_text(group["center_objects_id"][()]) == str(meta["sdc_id"]) and
           h5_text(group["scenario_id"][()]) == str(meta["scenario_id"]), "scenario or ego identity differs")
    return len(matches)


def handoff_entry(blob, values):
    buf = BytesIO()
    np.savez(buf, gt=values[0], mask=values[1])
    data = buf.getvalue()
    blob.write(data)
    return hashlib.sha256(data).hexdigest()


def capture(args, CB, common, scoring):
    windows, _ = B.roster_from(args.windows)
    header, rows = B.bind_cache(args.cache, CB, common, windows)
    route = Path(header["h5_path"])
    source = scoring.H5Truth("train", str(route), str(args.cache))
    try:
        fd, route_stat = actual_handle(source, route, header["h5_sha256"])
        B.need(set(source.group) == set(windows), "H5Truth window roster differs")
        proof = {}
        sources = {}
        fields = 0
        for pos, wid in enumerate(sorted(windows), 1):
            cached, arrays = CB.load_window(str(args.cache), rows[wid])
            row = windows[wid]
            B.need(cached["status"] == "cached" and all(cached["t1"].values()) and cached["window_id"] == wid and
                   all(str(cached[k]) == row[k] for k in ("vehicle_day", "recording_id")) and
               str(cached["anchor_us"]) == row["actual_anchor_timestamp_us"],
                   f"cache row identity differs: {wid}")
            alias = bound_pair(wid, source.group, {wid: cached["h5_group"]})
            source_path, group = checked_link(source, alias, training=True)
            observed_source = file_identity(os.fstat(group.file.id.get_vfd_handle()))
            B.need(observed_source == file_identity(source_path.stat()) and
                   sources.setdefault(source_path, observed_source) == observed_source, "source changed during T1")
            fields += compare_history(CB, common, group, arrays, cached)
            proof[wid] = (alias, str(source_path))
            if pos % 500 == 0:
                B.log("P2_HISTORY_PROGRESS", checked=pos, expected=len(windows))
        B.need(len({pair[0] for pair in proof.values()}) == len(windows) and len(sources) == 18 and
               fields == len(windows) * len(common.T1_FIELDS), "route or history coverage differs")
        B.need(file_identity(os.fstat(fd)) == route_stat, "route changed before T1 completion")
        proof_record = dict(status="P2_HISTORY_PASS", route_path=str(route), route_sha256=header["h5_sha256"],
                            cache_index_sha256=B.CACHE_INDEX, windows=len(proof), fields=list(common.T1_FIELDS),
                            t1_cells=fields, same_open_handle=True,
                            source_file_identities={str(path): identity for path, identity in sources.items()})
        B.save_json(args.output / "history.pass.json", proof_record)
        B.log("P2_HISTORY_PASS", windows=len(proof), fields=len(common.T1_FIELDS), source_shards=len(sources))
        B.save_json(args.output / "label_read_started.json",
                    dict(windows=len(proof), route_sha256=header["h5_sha256"], fields=LABELS))
        transport = args.output / "training_targets.zip"
        transferred = []
        with ZipFile(transport, "x", compression=ZIP_DEFLATED, compresslevel=4) as archive:
            verified_groups = {wid: item[0] for wid, item in proof.items()}
            for pos, (wid, (alias, source_path)) in enumerate(proof.items()):
                B.need(file_identity(os.fstat(fd)) == route_stat, "route changed during label read")
                bound_pair(wid, source.group, verified_groups)
                path, group = checked_link(source, alias, training=True)
                B.need(str(path) == source_path and file_identity(os.fstat(group.file.id.get_vfd_handle())) == sources[path]
                       and file_identity(path.stat()) == sources[path], "training source changed after T1")
                B.need(all(isinstance(group.get(k, getlink=True), h5py.HardLink) for k in LABELS),
                       "nonlocal label dataset")
                values = source.get(wid)
                B.need(all(not val.dtype.hasobject for val in values), "unexpected target dtype")
                name = f"{pos:05d}.npz"
                with archive.open(name, "w") as output:
                    sha = handoff_entry(output, values)
                transferred.append(dict(window_id=wid, h5_group=alias, filename=name, sha256=sha))
                if (pos + 1) % 500 == 0:
                    B.log("P2_CAPTURE_PROGRESS", windows=pos + 1, expected=len(proof))
        B.need(file_identity(os.fstat(fd)) == route_stat and all(file_identity(p.stat()) == stamp for p, stamp in sources.items()),
               "source or route changed during target capture")
        result = dict(status="P2_PASS", route_sha256=header["h5_sha256"], history_sha256=B.digest(args.output / "history.pass.json"),
                      cache_header_sha256=B.CACHE_HEADER, cache_index_sha256=B.CACHE_INDEX, window_sha256=B.WINDOWS,
                      windows=len(transferred), fields=LABELS, file=transport.name, bytes=transport.stat().st_size,
                      sha256=B.digest(transport), entries=transferred)
        B.save_json(args.output / "targets.pass.json", result)
        B.log("P2_PASS", windows=result["windows"], route_sha256=result["route_sha256"], file=transport.name,
              bytes=result["bytes"], sha256=result["sha256"], receipt_sha256=B.digest(args.output / "targets.pass.json"))
    finally:
        source.f.close()


def synthetic(args, CB, common, scoring):
    # This is an independent miniature cache and external-link route.
    cache = args.output / "synthetic_cache"
    cache.mkdir()
    path = args.output / "synthetic_source.h5"
    route = args.output / "synthetic_route.h5"
    wrong = args.output / "synthetic_alternate_route.h5"
    windows = {"A": "group_A", "B": "group_B"}
    arrays = {("s0_" if k in common.AGENT_FIELDS else "w_") + k: np.array([pos], dtype=np.float32)
              for pos, k in enumerate(common.T1_FIELDS)}
    with h5py.File(path, "x") as f:
        for wid, alias in windows.items():
            g = f.create_group(alias)
            for field in common.T1_FIELDS:
                key = ("s0_" if field in common.AGENT_FIELDS else "w_") + field
                g[field] = arrays[key]
            g["center_objects_id"] = "ego"
            g["scenario_id"] = wid
            g[LABELS[0]] = np.zeros((60, 4), dtype=np.float32)
            g[LABELS[1]] = np.ones(60, dtype=bool)
    with h5py.File(route, "x") as f, h5py.File(wrong, "x") as g:
        for alias in windows.values():
            f[alias] = g[alias] = h5py.ExternalLink(str(path), "/" + alias)
        g.attrs["changed"] = "wrong route bytes"
    B.save_json(cache / "HEADER.json", {"split": "synthetic"})
    with (cache / "WINDOWS.jsonl").open("x", encoding="utf-8") as index:
        for wid, alias in windows.items():
            meta_path = cache / f"{wid}.json"
            B.save_json(meta_path, dict(window_id=wid, h5_group=alias, sdc_id="ego", scenario_id=wid))
            index.write(common.canonical_json(dict(window_id=wid, meta_file=meta_path.name, meta_sha256=B.digest(meta_path))) + "\n")
    legit = scoring.H5Truth("synthetic", str(route), str(cache))
    alternate = scoring.H5Truth("synthetic", str(wrong), str(cache))
    try:
        actual_handle(legit, route, B.digest(route))
        for wid, alias in windows.items():
            _, g = checked_link(legit, bound_pair(wid, legit.group, windows), training=False)
            compare_history(CB, common, g, arrays, dict(window_id=wid, sdc_id="ego", scenario_id=wid))
        for key, check, failure in (
            ("wrong_route", lambda: actual_handle(alternate, wrong, B.digest(route)), "opened H5 route digest differs"),
            ("swapped_window", lambda: bound_pair("A", dict(legit.group, A=windows["B"]), windows), "wrong H5 group for window A"),
        ):
            try:
                check()
            except ValueError as exc:
                B.need(str(exc) == failure, f"wrong rejection: {exc}")
                B.log("P2_NEGATIVE", name=key, expected=failure, observed=str(exc), label_reads=0)
            else:
                raise ValueError(f"negative accepted: {key}")
        got = legit.get("A")
        B.need(np.array_equal(got[0], np.zeros((60, 4), dtype=np.float32)) and got[1].all(), "synthetic target differs")
        B.log("P2_SYNTHETIC_PASS", positive_windows=2, negatives=2)
    finally:
        legit.f.close()
        alternate.f.close()


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("mode", choices=("synthetic", "capture"))
    cli.add_argument("--package", type=Path, required=True)
    cli.add_argument("--cache", type=Path)
    cli.add_argument("--windows", type=Path)
    cli.add_argument("--output", type=Path, required=True)
    args = cli.parse_args()
    CB, common, _, scoring = B.import_cl131(args.package)
    args.output.mkdir()
    if args.mode == "synthetic":
        synthetic(args, CB, common, scoring)
    else:
        B.need(args.windows is not None and args.cache is not None, "capture arguments missing")
        capture(args, CB, common, scoring)


if __name__ == "__main__":
    main()
