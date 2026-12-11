from pathlib import Path, PurePosixPath
from io import StringIO
import pickletools
import zipfile

root = Path(__file__).resolve().parent
checkpoint = root / "NDPNet.ckpt"
names = ("output_head", "pose_ac", "head_ac", "pose_lr", "head_lr", "output_dim", "num_modes")


def save(name, lines):
    with (root / name).open("x", encoding="utf-8", newline="\n") as out:
        out.write("\n".join(lines) + "\n")


if not zipfile.is_zipfile(checkpoint):
    raise SystemExit("Not a ZIP archive")
with zipfile.ZipFile(checkpoint) as archive:
    members = archive.infolist()
    payload, = [m for m in members if m.filename.endswith("data.pkl")]
    raw = archive.read(payload)
    listing = [f"Total members: {len(members)}"]
    count = size = 0
    for member in members:
        path = PurePosixPath(member.filename)
        if path.parent == PurePosixPath(payload.filename).parent / "data" and not member.is_dir():
            count += 1
            size += member.file_size
        else:
            listing.append(f"{member.filename}\t{member.file_size} bytes")
    listing.append(f"Tensor blocks: {count}\t{size} bytes total")
    save("ZIP_MEMBERS.txt", listing)

disassembly = StringIO()
pickletools.dis(raw, out=disassembly)
lines = disassembly.getvalue().splitlines()
save("PICKLE_DISASSEMBLY.txt", lines)
ops = list(pickletools.genops(raw))
line_at = {}
for i, line in enumerate(lines):
    offset, sep, rest = line.partition(":")
    if sep and offset.strip().isdigit():
        line_at[int(offset)] = i + 1

strings = [(i, arg) for i, (op, arg, _) in enumerate(ops)
           if isinstance(arg, str) and ("STRING" in op.name or "UNICODE" in op.name)]
present = any(arg == "hyper_parameters" for _, arg in strings)
report = ["(a) hyper_parameters: " + ("有" if present else "没有"),
          "(b) String operands containing each name and the following five opcodes"]
for name in names:
    matches = [i for i, arg in strings if name in arg]
    report.append(f"\n{name} ({len(matches)} occurrences)")
    for i in matches:
        for _, _, offset in ops[i:i + 6]:
            number = line_at[offset]
            report.append(f"{number}\t{lines[number - 1]}")
        report.append("")
report.append("(c) Distinct string operands containing head (case-insensitive)")
report.extend(sorted({arg for _, arg in strings if "head" in arg.lower()}))
save("HPARAMS_AND_HEAD_KEYS.txt", report)
