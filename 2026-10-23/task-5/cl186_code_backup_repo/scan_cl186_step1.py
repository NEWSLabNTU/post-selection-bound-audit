"""CL186 step 1: inventory task-5 locally. Run with Python 3.9 or newer."""

import csv
import hashlib
import os
from pathlib import Path
import re
import stat
from collections import Counter

OUTPUT = Path(__file__).resolve().parent
ROOT = OUTPUT.parent
REPORT = "REPORT_CL186_STEP1.md"
INCLUDE = "INVENTORY_INCLUDE.tsv"
EXCLUDE = "INVENTORY_EXCLUDE.tsv"
REVIEW = "INVENTORY_REVIEW.tsv"
SUMS = "SHA256SUMS_CL186_STEP1.txt"
SCRIPT = Path(__file__).name
DELIVERABLES = (REPORT, INCLUDE, EXCLUDE, REVIEW, SCRIPT)
GENERATED = set(DELIVERABLES) | {SUMS}
MAX_FILE_BYTES = 20_000_000
MAX_EXTENSIONLESS_BYTES = 64 * 1024
TEXT = set(".py .md .txt .json .jsonl .csv .tsv .diff .patch .sh .ps1 .yaml .yml .toml .cfg .ini".split())
BINARY = set(
    ".h5 .hdf5 .pkl .pickle .npz .npy .pt .pth .ckpt .bin .safetensors "
    ".tar .tgz .gz .zip .7z .db .sqlite .parquet .feather .arrow "
    ".png .jpg .jpeg .gif .mp4 .pdf".split()
)
DATA_EXTENSIONS = {".json", ".jsonl", ".csv", ".tsv", ".txt", ""}
MODEL_EXTENSIONS = {".pt", ".pth", ".ckpt", ".safetensors", ".bin"}
RAW_LOG_DIR = re.compile(r"^(?:ssh|sandbox)[-_. ]?logs?$", re.I)
RAW_LOG_FILE = re.compile(r"^(?:ssh|sandbox)[-_. ]?logs?(?:[-_. ].*)?$", re.I)
SESSION_LOG = re.compile(
    r"^(?:stdout|stderr|request|ssh[-_.]exit|dispatch[-_.](?:launch|exit))"
    r"(?:[-_.][^.]+)*\.(?:jsonl?|txt|log|raw)$", re.I
)
SESSION_FIELDS = re.compile(
    r'"(?:stdout|stderr|hostname|account|argv|command_line|cmd|processes)"\s*:', re.I
)
SCENE_NAME = re.compile(
    r"(?:^|[_.-])(?:scene(?:s|[-_]manifest|[-_]meta)?|scenario(?:s|[-_]mapping)?|"
    r"tracks?|trajector(?:y|ies)|object_tracks?|ego_states?|ground_truth|"
    r"identities|anchors?|samples?|predictions?|per_track|per_anchor)(?=$|[_.-])",
    re.I,
)
AGGREGATE_NAME = re.compile(r"(?:aggregate|summary|summaries|metrics|counts|costs|ranking)", re.I)
MOTION_CONTAINER = {
    "tracks", "trajectories", "trajectory", "object_tracks", "tracked_objects", "detections",
    "ego_state", "ego_states", "ego_pose", "past_trajectory", "future_trajectory", "agent_state",
    "agent_states", "agent_pose", "ground_truth_trajectory", "sampled_trajectory", "predicted_trajectories",
}
ENTITY_FIELD = {
    "track_id", "track_ids", "eligible_vehicle_track_ids_json", "object_id", "object_ids", "agent_id",
    "agent_ids", "scenario_id", "scenario_ids", "scenario_token", "scenario_tokens", "scene_id", "scene_ids",
    "frame_id", "frame_ids", "recording_id", "recording_ids", "start_token", "start_tokens",
    "actual_anchor_token", "actual_anchor_tokens",
}
MOTION_FIELD = {
    "position", "positions", "translation", "translations", "velocities", "heading", "headings",
    "yaw", "center_x", "center_y", "latitude", "longitude", "x", "y",
}
TIME_FIELD = re.compile(r"(?:actual_anchor_)?timestamps?(?:_us|_ns|_ms)?\Z")
CANDIDATE_FIELD = re.compile(r"""["']([a-z0-9_]{1,48})["']\s*:""")
ALL_SCENE_FIELDS = MOTION_CONTAINER | ENTITY_FIELD | MOTION_FIELD

LITERALS = (
    "ghp_", "github_pat_", "-----BEGIN", "PRIVATE KEY", "password", "passwd", "token=",
    "Authorization:", "AKIA", ".ssh/", "id_rsa", "id_ed25519",
)
SPECIAL_CREDENTIALS = {
    "token": ("token=", re.compile(r"token\s*=")),
    "authorization": ("Authorization:", re.compile(r"authorization\s*:")),
}
CREDENTIAL_LITERALS = tuple(
    (label, label.lower()) for label in LITERALS
    if label not in {".ssh/", "token=", "Authorization:"}
)
RASDIAL = re.compile(
    r'\brasdial(?:\.exe)?["\x27]?(?:\s+|[\s,\[\x22\x27]+)'
    r'(?:/user\s*:|(?:[^\s,\x22\x27;|]+|["\x27][^"\x27]+["\x27])'
    r'[\s,\x22\x27]+(?:[^\s,\x22\x27;|]+|["\x27][^"\x27]+["\x27])'
    r'[\s,\x22\x27]+[^\s,\x22\x27;|]+)', re.I
)


def sha256(path):
    with path.open("rb") as handle:
        digest = hashlib.sha256()
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def path_exclusion(relative):
    parts = [part.casefold() for part in relative.parts]
    folders = parts[:-1]
    name = parts[-1]
    if ".git" in parts:
        return "Git metadata"
    if re.match(r"^cl\d+_timestamp_", parts[0]) and any(part in {"staging", "verify"} for part in folders):
        return "registration staging or verification copy"
    if any(left == "evidence" and right == "local_scan" for left, right in zip(folders, folders[1:])):
        return "raw evidence/local_scan file"
    if any(RAW_LOG_DIR.fullmatch(part) for part in folders):
        return "raw SSH or sandbox log directory"
    if RAW_LOG_FILE.fullmatch(name) and relative.suffix.casefold() not in {".py", ".sh", ".ps1", ".md", ".diff", ".patch"}:
        return "raw SSH or sandbox log filename"
    return ""


def checkpoint_candidate(relative):
    extension = relative.suffix.casefold()
    if extension not in MODEL_EXTENSIONS:
        return False
    if extension == ".pth" and re.search(r"(?:site.packages|editable|precedence|redirector)", relative.name, re.I):
        return False
    return extension != ".bin" or bool(
        re.search(r"(?:checkpoint|model_state|seed[_-]?[123]|(?:^|[_.-])(?:last|best|final)[_.-])",
                  relative.as_posix(), re.I)
    )


def decode_text(data):
    if data.startswith((b"\xff\xfe\x00\x00", b"\x00\x00\xfe\xff")):
        encodings = ("utf-32",)
    elif data.startswith((b"\xff\xfe", b"\xfe\xff")):
        encodings = ("utf-16",)
    elif b"\x00" in data:
        # A zero byte in every ASCII code unit can indicate UTF-16 without a BOM.
        if len(data) % 2 or data.count(b"\x00") < len(data) // 5:
            return None
        encoding = "utf-16-le" if data[1::2].count(0) > data[::2].count(0) else "utf-16-be"
        encodings = (encoding,)
    else:
        encodings = ("utf-8-sig", "gb18030", "cp1252")
    for encoding in encodings:
        try:
            decoded = data.decode(encoding)
        except UnicodeError:
            continue
        if not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]", decoded):
            return decoded
    return None


def raw_session_log(relative, text):
    if SESSION_LOG.fullmatch(relative.name):
        return relative.suffix.casefold() in {".txt", ".log", ".raw"} or bool(SESSION_FIELDS.search(text))
    return False


def scene_review(relative, text):
    if relative.suffix.casefold() not in DATA_EXTENSIONS:
        return ""
    stem = relative.stem
    structured = relative.suffix.casefold() in {".json", ".jsonl", ".csv", ".tsv"} or text.lstrip().startswith(("{", "["))
    named_like_data = bool(SCENE_NAME.search(stem))
    if not (structured or named_like_data):
        return ""
    lowered = text.lower()
    if relative.suffix.casefold() in {".csv", ".tsv"}:
        header = lowered.partition("\n")[0]
        delimiter = "\t" if relative.suffix.casefold() == ".tsv" else ","
        fields = {value.strip().strip('"') for value in header.split(delimiter)}
    else:
        fields = {match.group(1) for match in CANDIDATE_FIELD.finditer(lowered)
                  if match.group(1) in ALL_SCENE_FIELDS or "timestamp" in match.group(1)}
    has_time = any(TIME_FIELD.fullmatch(field) for field in fields)
    has_coordinates = {"x", "y"} <= fields or {"latitude", "longitude"} <= fields
    motion = (fields & MOTION_FIELD) - {"x", "y"}
    if fields & MOTION_CONTAINER or (
        (fields & ENTITY_FIELD or has_time) and (has_coordinates or motion)
    ):
        return "possible raw trajectory or scene content"
    explicit_synthetic = any(
        re.search(r"(?:^|[_.-])synthetic(?:$|[_.-])", part, re.I) for part in relative.parts
    )
    if not explicit_synthetic and named_like_data and not AGGREGATE_NAME.search(stem):
        return "uncertain raw scene provenance (filename)"
    if not explicit_synthetic and fields & ENTITY_FIELD and has_time:
        return "uncertain raw scene provenance (entity identifiers and timestamps)"
    return ""


def credential_hits(text):
    lowered = text.lower()
    literals = [(label, needle) for label, needle in CREDENTIAL_LITERALS if needle in lowered]
    special = [(label, pattern) for marker, (label, pattern) in SPECIAL_CREDENTIALS.items()
               if marker in lowered]
    scan_ssh = ".ssh/" in lowered or ".ssh\\" in lowered
    scan_rasdial = "rasdial" in lowered
    if not (literals or special or scan_ssh or scan_rasdial):
        return
    for line_number, line in enumerate(lowered.splitlines(), 1):
        for label, needle in literals:
            if needle in line:
                yield line_number, label
        for label, pattern in special:
            if pattern.search(line):
                yield line_number, label
        if scan_ssh and (".ssh/" in line or ".ssh\\" in line):
            yield line_number, ".ssh/"
        if scan_rasdial and "rasdial" in line and RASDIAL.search(line):
            yield line_number, "rasdial with credential arguments"


def rows():
    errors = []
    for base, folders, files in os.walk(ROOT, onerror=errors.append):
        folders.sort(key=str.casefold)
        for name in sorted(folders + files, key=str.casefold):
            path = Path(base, name)
            if path.parent == OUTPUT and name in GENERATED:
                continue
            relative = path.relative_to(ROOT)
            key = relative.as_posix()
            try:
                info = path.lstat()
            except OSError as error:
                if name in folders:
                    folders.remove(name)
                yield "exclude", (key, "", f"unreadable metadata (errno {error.errno})"), ()
                continue
            if info.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                if name in folders:
                    folders.remove(name)
                yield "exclude", (key, "", "filesystem reparse point (target not followed)"), ()
                continue
            if stat.S_ISDIR(info.st_mode):
                continue
            size = info.st_size
            reason = path_exclusion(relative)
            if reason:
                yield "exclude", (key, size, reason), ()
                continue
            candidate = checkpoint_candidate(relative)
            if candidate:
                try:
                    digest = sha256(path)
                except OSError as error:
                    yield "exclude", (key, size, f"checkpoint candidate unreadable (errno {error.errno})"), ()
                else:
                    reason = "local model/checkpoint candidate; deferred binary; SHA-256 " + digest
                    yield "exclude", (key, size, reason), (key, size, digest)
                continue
            extension = path.suffix.casefold()
            if size > MAX_FILE_BYTES:
                reason = "larger than 20 MB"
            elif extension in BINARY:
                reason = "data or binary extension"
            elif extension and extension not in TEXT:
                reason = "extension outside the allowlist"
            elif not extension and size > MAX_EXTENSIONLESS_BYTES:
                reason = "extensionless file exceeds the small-text threshold"
            if reason:
                yield "exclude", (key, size, reason), ()
                continue
            try:
                data = path.read_bytes()
            except OSError as error:
                yield "exclude", (key, size, f"unreadable file (errno {error.errno})"), ()
                continue
            if len(data) != size:
                yield "review", (key, size, "file size changed during inventory", "", ""), ()
                continue
            decoded = decode_text(data)
            if decoded is None:
                category = "review" if extension else "exclude"
                row = (key, size, "unable to verify text encoding")
                yield category, row + ("", "") if extension else row, ()
                continue
            if raw_session_log(relative, decoded):
                yield "exclude", (key, size, "raw session log (filename and/or log fields)"), ()
                continue
            reason = scene_review(relative, decoded)
            hits = tuple(credential_hits(decoded))
            if hits or reason:
                if hits:
                    for line, pattern in hits:
                        yield "review", (key, size, reason or "credential pattern", line, pattern), ()
                else:
                    yield "review", (key, size, reason, "", ""), ()
            else:
                yield "include", (key, size, hashlib.sha256(data).hexdigest()), ()
    for error in errors:
        relative = Path(error.filename).relative_to(ROOT).as_posix()
        yield "exclude", (relative, "", f"unreadable directory (errno {error.errno})"), ()


def tsv(path, columns, entries):
    with path.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(entries)


def markdown_cell(value):
    return str(value).replace("|", r"\|").replace("\n", " ").replace("\r", " ")


def table(*columns):
    title = "| " + " | ".join(columns) + " |"
    rule = "| " + " | ".join("---" for _ in columns) + " |"
    return [title, rule]


def mdrow(*values):
    return "| " + " | ".join(map(markdown_cell, values)) + " |"


def main():
    for name in (REPORT, INCLUDE, EXCLUDE, REVIEW, SUMS):
        if (OUTPUT / name).exists():
            raise SystemExit(f"Output already exists: {name}")
    included, excluded, review = [], [], []
    buckets = {"include": included, "exclude": excluded, "review": review}
    checkpoints = []
    for count, (bucket, entry, checkpoint) in enumerate(rows(), 1):
        if count % 5000 == 0:
            print(f"inventory_records_scanned={count}", flush=True)
        buckets[bucket].append(entry)
        if checkpoint:
            checkpoints.append(checkpoint)
    for entries in buckets.values():
        entries.sort(key=lambda entry: entry[0].casefold())
    review_files = {row[0]: row[1] for row in review}
    credential_files = {row[0] for row in review if row[4]}
    counters = {bucket: Counter() for bucket in buckets}
    for bucket, entries in (("include", included), ("exclude", excluded), ("review", review_files.items())):
        for path, size, *_ in entries:
            top, sep, _ = path.partition("/")
            counters[bucket][top if sep else "(T5 root)"] += size if isinstance(size, int) else 0
    total_bytes = {bucket: sum(values.values()) for bucket, values in counters.items()}
    total_number = len(included) + len(excluded) + len(review_files)
    unreadable = [row for row in excluded if "unreadable" in row[2]]
    unknown_size = sum(size == "" for _, size, _ in excluded)
    tsv(OUTPUT / INCLUDE, ("relative_path", "bytes", "sha256"), included)
    tsv(OUTPUT / EXCLUDE, ("relative_path", "bytes", "reason"), excluded)
    tsv(OUTPUT / REVIEW, ("relative_path", "bytes", "reason", "line", "pattern"), review)
    report = [
        "# CL186 第一步清点回报",
        "",
        "清点源为 T5。本阶段仅本地读取源文件并生成清单、扫描脚本和报告。"
        "仓库初始化、配置与推送留待第二步确认。",
        "",
        "## 汇总",
        "",
        *table("分类", "记录数", "已知字节数"),
        mdrow("收入文件", f"{len(included):,}", f"{total_bytes['include']:,}"),
        mdrow("排除条目", f"{len(excluded):,}", f"{total_bytes['exclude']:,}"),
        mdrow("待审文件（去重）", f"{len(review_files):,}", f"{total_bytes['review']:,}"),
        mdrow("合计", f"{total_number:,}", f"{sum(total_bytes.values()):,}"),
        "",
        f"待审清单共 {len(review):,} 条。凭据模式命中 {len(credential_files):,} 个文件，"
        f"共 {sum(bool(row[4]) for row in review):,} 个文件内行号与模式组合。"
        "清单只记录路径、行号和模式标签。普通技术词汇及示例也可能匹配。",
        f"读取或元数据失败 {len(unreadable):,} 条，详见排除清单。"
        f"{unknown_size:,} 个排除条目的字节数未知，合计不计入其体积。"
        "目录读取失败和未跟随的重解析点以单个排除条目计数。",
        "",
        "## 范围判定",
        "",
        "- 20 MB 按 20,000,000 字节计算，无扩展名的小文本采用 64 KiB 上限。"
        "严格使用派发列出的扩展名，因此 .sha256 扩展名在排除清单，.txt 形式的 SHA 清单按文本规则清点。",
        "- 排除的目录只遍历路径和大小，不读取内容。按各次登记推送目录识别其 staging、verify；"
        "登记仓库 repo 下已签入的工作树文件适用普通规则。",
        "- 按文件名和字段识别疑似原始轨迹、场景及原始会话日志。可能涉及原始场景、"
        "实体标识加时间戳、或文本编码不明的候选项交待审。明确标为 synthetic 的文件仍检查轨迹字段。"
        "这是启发式清点，收入清单仍需审查方复核。",
        "- 本步骤生成的交付物不计入源清点。",
        "",
        "## 本机 checkpoint 候选",
        "",
        "未识别出三颗种子的最终 checkpoint 本机副本。以下为本机发现的模型或 checkpoint 候选，"
        "其中以 initial_model_state 命名的是初始模型状态。未连接实验服务器。",
        "",
        *table("相对路径", "字节数", "SHA-256"),
        *(mdrow(path, f"{size:,}", digest) for path, size, digest in sorted(checkpoints)),
        "",
        "## 最大的 20 个收入文件",
        "",
        *table("相对路径", "字节数"),
        *(mdrow(path, f"{size:,}") for path, size, _ in sorted(included, key=lambda row: (-row[1], row[0]))[:20]),
        "",
        "## 按顶层目录分布",
        "",
        *table("顶层目录", "收入字节数", "排除已知字节数", "待审已知字节数"),
    ]
    top_paths = set().union(*(counter.keys() for counter in counters.values()))
    for top in sorted(top_paths, key=lambda name: (-counters["include"][name], name.casefold())):
        report.append(mdrow(top, *(f"{counters[bucket][top]:,}" for bucket in buckets)))
    with (OUTPUT / REPORT).open("x", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(report) + "\n")
    with (OUTPUT / SUMS).open("x", encoding="utf-8", newline="\n") as handle:
        for name in DELIVERABLES:
            handle.write(f"{sha256(OUTPUT / name)}  {name}\n")
    print(f"report_sha256={sha256(OUTPUT / REPORT)}")
    print(f"include_files={len(included)} include_bytes={total_bytes['include']}")
    print(f"review_rows={len(review)} review_files={len(review_files)} credential_files={len(credential_files)}")
    print(f"excluded_entries={len(excluded)} unreadable_entries={len(unreadable)} checkpoint_candidates={len(checkpoints)}")


if __name__ == "__main__":
    main()
