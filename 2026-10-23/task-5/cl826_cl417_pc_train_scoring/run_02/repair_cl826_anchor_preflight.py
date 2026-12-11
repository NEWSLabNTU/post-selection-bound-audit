"""Correct the task-local anchor field lookup, preserving the first deployment."""

from difflib import unified_diff
from hashlib import sha256
from pathlib import Path


RUN = Path(__file__).resolve().parent


def read(name):
    return (RUN / name).read_text(encoding="utf-8")


def write(name, content):
    with (RUN / name).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(content)
    return sha256((RUN / name).read_bytes()).hexdigest()


def one(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"expected one occurrence: {old}")
    return text.replace(old, new, 1)


def fix_code(name, meta, row):
    original = read(name + ".py")
    old = f'all(str({meta}[k]) == {row}[k] for k in ("vehicle_day", "recording_id", "actual_anchor_timestamp_us"))'
    new = (f'all(str({meta}[k]) == {row}[k] for k in ("vehicle_day", "recording_id")) and\n'
           f'               str({meta}["anchor_us"]) == {row}["actual_anchor_timestamp_us"]')
    fixed = one(original, old, new)
    newer = name + "_r2.py"
    diff = "\n".join(unified_diff(original.splitlines(), fixed.splitlines(), name + ".py", newer, lineterm="")) + "\n"
    write("records/" + name + "_anchor_fix.diff", diff)
    return write(newer, fixed)


def main():
    capture = fix_code("cl826_capture_targets", "cached", "row")
    score = fix_code("cl826_score_train", "meta", "windows[wid]")
    old_capture = "177cb63dd30623da7b14721050b46a1595e43a8a06fa166f0f511b2531e8f33e"
    old_score = "40a3a8e455857ef2a6977ead8e06af02822f95c071679d5480a4e82112700c17"
    doc = read("ACCEPTANCE_CL826_SCORING.md")
    doc = one(doc, "# CL826 P1–P5 评分验收计划", "# CL826 P1–P5 评分验收计划 r2")
    doc = one(doc, "窗口、训练 cache", (
        "241 的首次预检 #4933 已核两臂头、索引和动作计数，后续在执行方字段访问处终止。"
        "#4934 保留原 traceback，原 CL131 cache_build.py 的 read_window_list 将登记的 actual_anchor_timestamp_us "
        "存为 anchor_us。新版使用实际键名比较同一个窗口锚点，附两个单处差异。"
        "原目录保留，241 新目录末尾为 02_r2。243 沿用未占用的 02 目录。\n\n窗口、训练 cache"))
    doc = one(doc, f"cl826_capture_targets.py SHA-256 {old_capture}", f"cl826_capture_targets_r2.py SHA-256 {capture}")
    doc = one(doc, f"cl826_score_train.py SHA-256 {old_score}", f"cl826_score_train_r2.py SHA-256 {score}")
    plan = write("ACCEPTANCE_CL826_SCORING_R2.md", doc)
    gen = read("freeze_cl826_deployment.py")
    gen = one(gen, 'PLAN = RUN / "ACCEPTANCE_CL826_SCORING.md"', 'PLAN = RUN / "ACCEPTANCE_CL826_SCORING_R2.md"')
    gen = one(gen, 'R241 = "/home/thsxw/cl417_exposure/cl826_pc_train_scoring_20261201_02"',
                   'R241 = "/home/thsxw/cl417_exposure/cl826_pc_train_scoring_20261201_02_r2"')
    gen = one(gen, 'RUN / "cl826_capture_targets.py"', 'RUN / "cl826_capture_targets_r2.py"')
    gen = one(gen, 'RUN / "cl826_score_train.py"', 'RUN / "cl826_score_train_r2.py"')
    gen = one(gen, old_capture, capture)
    gen = one(gen, old_score, score)
    for name in ("stage_241_cl826.sh", "stage_243_cl826.sh", "launch_243_cl826_capture_once.sh"):
        gen = one(gen, '"' + name + '"', '"' + name[:-3] + '_r2.sh"')
    gen = one(gen, '"records/score_pre_run_pins.json"', '"records/score_pre_run_pins_r2.json"')
    freezer = write("freeze_cl826_deployment_r2.py", gen)
    print(f"CAPTURE_R2 {capture}")
    print(f"SCORE_R2 {score}")
    print(f"PLAN_R2 {plan}")
    print(f"FREEZER_R2 {freezer}")


if __name__ == "__main__":
    main()
