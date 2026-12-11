import argparse
import collections
import json
import pathlib
import re

parser = argparse.ArgumentParser()
parser.add_argument("transcript", type=pathlib.Path)
args = parser.parse_args()

record_types = collections.Counter()
locators = {
    "research-core/SKILL.md": r"research-core[/\\]+SKILL\.md",
    "dispatch": r"(?<!CLAIMS_)DISPATCH_FROZEN_TRAJECTORY_RERANKING_REVIEW\.md",
    "incoming receipt": r"CLAIMS_DISPATCH_FROZEN_TRAJECTORY_RERANKING_REVIEW\.txt",
    "C01 brief": r"GEMINI_BRIEF_FROZEN_TRAJECTORY_RERANKING\.md",
    "C02 specification": r"SPEC_CL247_v1_0\.md",
    "C03 discipline": r"DISPATCH_CHECK_DISCIPLINE_v4\.md",
    "active release locator": r"cl635_skills_release_active[/\\]+ENVIRONMENT\.md",
    "gate procedures": r"reviewer_tools[_/\\].{0,60}(?:README\.md|commit_gate\.py)",
    "delivery workspace": r"lit_frozen_trajectory_reranking_codex",
    "own session record": r"(?:rollout-|CODEX_THREAD_ID|CODEX_SESSION_ID)",
}
path_hits = collections.defaultdict(list)
operations = []
coverage = collections.Counter()
danger = re.compile(
    r"(?im)^\s*(?:Remove-Item|rm|rmdir|del|erase|Move-Item|mv|Stop-Process|"
    r"git\s+(?:reset|clean|push)|ssh|scp|rsync|sudo)\b"
)
write = re.compile(r"(?i)\b(?:Set-Content|New-Item|Tee-Object|Out-File|write_text|apply_patch)\b")
with args.transcript.open(encoding="utf-8") as handle:
    for number, row in enumerate(handle, 1):
        coverage["records read"] += 1
        try:
            item = json.loads(row)
        except json.JSONDecodeError:
            coverage["malformed records"] += 1
            continue
        record_types[item.get("type")] += 1
        payload = item.get("payload", {})
        if not isinstance(payload, dict):
            continue
        if payload.get("type") not in {"function_call", "custom_tool_call"}:
            continue
        coverage["tool call records"] += 1
        content = payload.get("arguments", payload.get("input", ""))
        if not isinstance(content, str):
            content = json.dumps(content, ensure_ascii=False)
        printable = content.replace("\\n", "\n").replace("\\\\", "\\")
        for label, pattern in locators.items():
            if re.search(pattern, printable, re.I):
                path_hits[label].append(number)
        if "web__run" in printable:
            coverage["web orchestration calls"] += 1
        if "exec_command" in printable or "apply_patch" in printable:
            coverage["local orchestration calls"] += 1
            # Generated reports and tool code contain quoted command examples.
            # Flag command-position tokens for manual adjudication.
            for match in danger.finditer(printable):
                operations.append((number, "destructive/remote token", match.group(0).strip()))
            if write.search(printable):
                operations.append((number, "write token", "review output path in call"))
print("Source:", args.transcript)
for key in ("records read", "malformed records", "tool call records", "web orchestration calls", "local orchestration calls"):
    print(f"{key}: {coverage[key]}")
print("Record kinds:", dict(record_types))
print("Mentioned local locators (tool-call records, validate actual operations manually):")
for label in locators:
    print(f"{label}: {','.join(map(str, path_hits[label])) or 'none'}")
print("Operation flags:")
for number, kind, detail in operations:
    print(f"{number}: {kind}: {detail}")
print("Destructive/remote token flags:", sum(kind == "destructive/remote token" for _, kind, _ in operations))
print("Limits: snapshot through capture time; nested commands and reads require manual tool-call review.")

