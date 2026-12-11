"""Evidence for an independent static review. No reviewed functions are executed."""
from pathlib import Path
from review_inputs import OUT

directory = OUT / "records"
# A row denotes an exact numbered original source line in review_sources.py output.
groups = {
    "inventory": [("hunks", None), ("sources_run", None)],
    "persist": [("new_cl286_roles.py", [201, 210, 219, 229, 231, 232, 233]), ("new_cl286_truth.py", [740, 749, 750, 767, 769, 771, 774, 775, 789, 793, 794, 1022, 1025, 325, 338])],
    "access": [("new_cl286_runtime.py", [136, 141, 143, 153, 158, 164, 169, 177, 181, 186, 192]), ("new_cl286_truth.py", [737, 827, 832, 961, 964, 967, 1011, 1032, 1035, 1038]), ("new_cl286_preflight.py", [248, 257, 459, 470])],
    "startup": [("new_cl286_truth.py", [374, 439, 492, 521, 567, 568, 1117, 1119, 1122]), ("new_cl286_preflight.py", [389, 429, 496])],
    "release": [("release_revision01.py", [11, 41, 47, 48, 77, 85]), ("verify_release_revision01.py", [14, 33, 60, 63, 68, 71]), ("C14", [7, 14, 77, 78, 81, 211, 212, 256, 284, 424, 449, 499])],
    "signal": [("C41", [10, 11, 13, 21, 38, 53, 57, 58, 59, 61, 62, 68, 69, 70, 71, 72, 80]), ("new_cl286_controller.py", [32, 75, 100, 121, 122, 303, 495, 571, 572, 642, 645])],
    "schema": [("new_cl286_analysis.py", [39, 41, 52, 65, 68, 149, 150, 169, 181]), ("new_cl286_truth.py", [668, 675, 677, 679, 680, 681, 697, 698, 700]), ("new_vendor_cl168_cross.py", [52, 155, 168, 177, 205]), ("C42", [26, 28, 29, 30, 31, 32, 57, 58])],
    "inputs": [("new_cl286_roles.py", [24, 36, 54, 56, 80, 130, 211, 225, 227, 235, 264, 280, 295, 297, 316]), ("new_cl286_preflight.py", [145, 180, 232, 233]), ("new_cl286_truth.py", [997, 1005, 1007])],
    "publication": [("old_cl286_controller.py", [302]), ("new_cl286_controller.py", [303, 305, 624, 633, 642, 644, 645])],
}

with (directory / "decision_evidence.txt").open("x", encoding="utf-8") as dest:
    for key, sources in groups.items():
        for name, indices in sources:
            if indices is None:
                if name == "hunks":
                    print(key, name, len((directory / "hunks.txt").read_text(encoding="utf-8").splitlines()), file=dest)
                continue
            numbered = (directory / (name + ".txt")).read_text(encoding="utf-8").splitlines()
            for i in indices:
                print(key, name, numbered[i].strip(), file=dest)
print("Saved line-level evidence for", len(groups), "review topics")
