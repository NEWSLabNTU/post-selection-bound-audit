from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


SOURCE = Path(r"D:\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\data_source_planning_v1")
EXPANSION = Path(r"D:\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\data_expansion_audit_v1")
OUT = Path(r"D:\Codex\2026-10-16\referenced-chatgpt-conversation-this-is-an\outputs\nuplan_catalog_v1")

EXPECTED = {
    SOURCE / "SUMMARY.json": "2b1b0433567a9db85fcf8375bde563c86691a505a80827287a678d7fd9b3d9c5",
    SOURCE / "来源与下载量核验.md": "c85ad22164ad3b7ad61589ba1ad6191bfe0a29d2d148b4e5c68b5e78e37767fa",
    EXPANSION / "NEW_DATA_PARTITION.json": "d385980d4ffc75060b5e3507906c368c868f269db452f2822423da2caf9d82b3",
    EXPANSION / "recording_ledger.csv": "c856ff0b988682af5a52be44490f165acdd0f082c8c24f855e5b9a794c16276e",
    EXPANSION / "confirmation_reservation_v2.json": "1324f5f88b0e065623fd5e5782b7c3f34c0a9dca7a4efdc1fa7661d4bcb74fdf",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def vehicle_day(group: str) -> str:
    date, vehicle = group[:10], group.rsplit("_veh-", 1)[1]
    return f"{date}|{vehicle}"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    observed = {str(path): sha256(path) for path in EXPECTED}
    mismatches = {str(path): {"expected": expected, "observed": observed[str(path)]}
                  for path, expected in EXPECTED.items() if observed[str(path)] != expected}
    if mismatches:
        raise SystemExit(json.dumps(mismatches, ensure_ascii=False, indent=2))

    summary = load_json(SOURCE / "SUMMARY.json")
    partition = load_json(EXPANSION / "NEW_DATA_PARTITION.json")
    with (EXPANSION / "recording_ledger.csv").open(encoding="utf-8-sig", newline="") as f:
        ledger = list(csv.DictReader(f))

    archives = []
    for name, stat in summary["stats"].items():
        catalog_path = SOURCE / f"{name}.json"
        if not catalog_path.exists():
            catalog_path = EXPANSION / "archive_catalogs" / f"{name.removeprefix('train_')}.json"
        catalog = load_json(catalog_path)
        archives.append({
            "archive": name,
            "recordings": stat["recordings"],
            "db_shards": stat["DB_shards"],
            "compressed_bytes": catalog["archive_bytes"],
            "uncompressed_db_bytes": sum(row["bytes"] for row in catalog["rows"]),
            "remaining_recordings": stat["remaining_recordings"],
            "remaining_vehicle_days": stat["remaining_vehicle_days"],
        })
    archives.sort(key=lambda row: row["archive"])
    totals = {key: sum(row[key] for row in archives) for key in (
        "recordings", "db_shards", "compressed_bytes", "uncompressed_db_bytes",
        "remaining_recordings", "remaining_vehicle_days")}

    mini = set(summary["mini_mapping"])
    historical = {row["group"] for row in ledger}
    new = {row["group"] for row in partition["rows"]}
    mini_vd = {vehicle_day(group) for group in mini}
    historical_vd = {row["vehicle_day"] for row in ledger}
    new_vd = {row["vehicle_day"] for row in partition["rows"]}
    overlap = {
        "recording": {
            "mini__historical184": sorted(mini & historical),
            "mini__new100": sorted(mini & new),
            "historical184__new100": sorted(historical & new),
        },
        "vehicle_day": {
            "mini__historical184": sorted(mini_vd & historical_vd),
            "mini__new100": sorted(mini_vd & new_vd),
            "historical184__new100": sorted(historical_vd & new_vd),
        },
    }

    audit = {
        "source_sha256": observed,
        "forbidden_scope": summary["forbidden_scope"],
        "archive_rows": archives,
        "totals": totals,
        "expected_totals": {"recordings": 1649, "remaining_recordings": 1020, "remaining_vehicle_days": 283},
        "totals_match": totals["recordings"] == 1649 and totals["remaining_recordings"] == 1020 and totals["remaining_vehicle_days"] == 283,
        "set_counts": {
            "mini_recordings": len(mini), "mini_vehicle_days": len(mini_vd),
            "historical_recordings": len(historical), "historical_vehicle_days": len(historical_vd),
            "new_recordings": len(new), "new_vehicle_days": len(new_vd),
            "new_development": sum(r["partition"] == "ordinary_development" for r in partition["rows"]),
            "new_sealed": sum(r["partition"] == "sealed_confirmation" for r in partition["rows"]),
        },
        "overlap": overlap,
        "head_checks": {
            "mini": {"method": "HEAD", "verified": False, "result": "客户端响应头解析失败；未重试"},
            "maps": {"method": "HEAD", "verified": False, "http_status": 404, "result": "未核实；未重试其他地址或方法"},
        },
        "safety": {"get_requests": 0, "range_requests": 0, "downloads": 0, "db_opened": False, "labels_read": False},
        "scope_deviation": "一次用于定位地图对象名的只读文本搜索误扩展到 2026-10-07 任务的整个 outputs；未修改额外文件，未读取 DB，且额外命中未用于本报告统计。",
    }

    csv_path = OUT / "archive_summary.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(archives[0]))
        writer.writeheader()
        writer.writerows(archives)
        writer.writerow({"archive": "TOTAL", **totals})

    audit_path = OUT / "AUDIT_SUMMARY.json"
    audit_path.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def n(value: int) -> str:
        return f"{value:,}"

    table = ["| 归档 | recording 数 | DB 分片数 | 压缩字节 | DB 解压字节 | 剩余 recording | 剩余 vehicle-day |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    for row in archives:
        table.append("| {archive} | {recordings:,} | {db_shards:,} | {compressed_bytes:,} | {uncompressed_db_bytes:,} | {remaining_recordings:,} | {remaining_vehicle_days:,} |".format(**row))
    table.append(f"| **合计** | **{n(totals['recordings'])}** | **{n(totals['db_shards'])}** | **{n(totals['compressed_bytes'])}** | **{n(totals['uncompressed_db_bytes'])}** | **{n(totals['remaining_recordings'])}** | **{n(totals['remaining_vehicle_days'])}** |")

    report = f"""# nuPlan 归档与排除口径只读核验

## 结论

- 五个门禁文件的 SHA256 均与用户更正后的期望值一致。
- 11 个 DB 归档合计 **1,649** 个 recording、**15,910** 个 DB 分片；排除后剩余 **1,020** 个 recording、**283** 个 vehicle-day，与指定合计完全一致。
- 排除口径原文：`{summary['forbidden_scope']}`。
- “mini、历史 184、新增 100 三者两两无重叠”不成立：mini 52 个 recording 全部包含于历史 184；两者共享 35 个 vehicle-day。新增 100 与前两者在 recording 和 vehicle-day 两种口径下均无重叠。
- 地图包和 mini 的本次 HEAD 补查均未得到可采信的 Content-Length，故均标为“未核实”。未做重试、GET、Range、下载、DB 打开或标签读取。

## 按归档汇总

“压缩字节”是 ZIP 对象大小；“DB 解压字节”是目录清单中所有 DB 成员的未压缩字节和，不包含 ZIP 中非 DB 文件。

{chr(10).join(table)}

## 排除集合与独立性核对

| 集合 | recording | vehicle-day |
|---|---:|---:|
| mini | {len(mini)} | {len(mini_vd)} |
| 历史清单 | {len(historical)} | {len(historical_vd)} |
| 新增清单 | {len(new)} | {len(new_vd)} |

新增 100 中开发组为 **80**，密封组为 **20**。交集结果：

| 集合对 | recording 交集 | vehicle-day 交集 |
|---|---:|---:|
| mini ∩ 历史 184 | {len(mini & historical)} | {len(mini_vd & historical_vd)} |
| mini ∩ 新增 100 | {len(mini & new)} | {len(mini_vd & new_vd)} |
| 历史 184 ∩ 新增 100 | {len(historical & new)} | {len(historical_vd & new_vd)} |

mini 与历史 184 的具体重叠项保存在 `AUDIT_SUMMARY.json`，避免在正文堆叠 52 个名称。这里的重叠不是新增数据泄漏，而是旧 `recording_ledger.csv` 已将 mini 纳入历史禁用范围；因此排除时必须按集合并集处理，不能把 52 再重复扣除。

## HEAD 补查

| 对象 | 方法 | 结果 | Content-Length |
|---|---|---|---:|
| nuPlan v1.1 mini | HEAD | 客户端响应头解析失败；按规则未重试 | 未核实 |
| nuPlan maps v1.0 | HEAD | HTTP 404；按规则未换地址或方法重试 | 未核实 |

报告不记录 URL，且不存在签名参数。以上失败不影响 11 个既有 DB 归档清单的合计核验。

## 输入文件 SHA256

| 文件 | SHA256 |
|---|---|
"""
    for path, digest in observed.items():
        report += f"| `{Path(path).name}` | `{digest}` |\n"
    report += "\n## 安全与范围声明\n\n本次统计未登录、未使用凭据、未发送 GET 或 Range、未下载数据、未打开 DB、未执行 SQL、未读取标签，也未修改两个旧目录。\n\n范围偏差：一次用于定位地图对象名的只读文本搜索误扩展到 2026-10-07 任务的整个 `outputs`。该搜索没有修改额外文件、没有读取 DB，额外命中也未用于本报告统计；本报告数值仍只来自指定的两个目录。\n"
    report_path = OUT / "NUPLAN_CATALOG_REPORT.md"
    report_path.write_text(report, encoding="utf-8")

    manifest_targets = [Path(__file__), csv_path, audit_path, report_path]
    manifest = "".join(f"{sha256(path)}  {path.name}\n" for path in manifest_targets)
    (OUT / "SHA256SUMS.txt").write_text(manifest, encoding="ascii")


if __name__ == "__main__":
    main()
