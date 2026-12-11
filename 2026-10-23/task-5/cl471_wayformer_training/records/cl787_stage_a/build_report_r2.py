from pathlib import Path
import hashlib
import re
import runpy

ROOT = Path.cwd()
TASK = ROOT / "cl471_wayformer_training"
RECORDS = TASK / "records" / "cl787_stage_a"
REPORT = TASK / "REPORT_CL787_STAGE_A_20261130.md"
ANCHORS = {
    "C01": "7f82c511fad4b89db326f5e2e7c6382fe728972313237f4f4d51a01200a43de3",
    "C02": "9230fb81c1aef5608ea21b2dd02c9053399bd07f7b45b8474649326cff6b4e90",
    "C03": "6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301",
    "C04": "405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e",
    "C05": "691d068a77959d0f8af11b3aa20df9128c1965eb468341e6821b940abe64fb0c",
    "C06": "9a05e5a0a0a888c1fec6ee76d8d2287a022dccc0866dda9ed21e2c6d0ed2e639",
    "C07": "99b1999b6603e106c85a62dcbe271ae3629ed15f106396356672f3094387473b",
    "C08": "763270a7717164668ad296dc3aea6ffeab9b3b1511326061389207cc39bcb51b",
    "C13": "ddb48c0f252bcd8652309b07845d18aaad3e4129fe76bee3a55a6b46e2f0c9fb",
    "C14": "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd",
    "C15": "8546114afe764f7f83d6aee82776af67c1741a39aa31f8abd21aef198e776d8c",
}

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def bind(match):
    claim, name, placeholder = match.groups()
    observed = sha(ROOT / name)
    expected = ANCHORS.get(claim, observed)
    print(f"{claim}: observed={observed}; expected={expected}")
    if expected != observed:
        raise ValueError(f"{claim} changed")
    return match[0].replace(placeholder, observed)

def main():
    template = (RECORDS / "REPORT_template.md").read_text(encoding="utf-8")
    body = re.sub(r"(?m)^(C\d+) \| sha \| ([^|\n]+?) \| (@@[A-Z0-9]+@@)$", bind, template)
    if "@@" in body:
        raise ValueError("unbound placeholder")
    prose, claims = body.split("```claims\n")
    defined = set(re.findall(r"(?m)^(C\d+) \|", claims))
    gate = runpy.run_path(str(ROOT / "cl637_reviewer_tools_v4" / "commit_gate.py"))
    for index, line in enumerate(prose.splitlines(), 1):
        for sentence in re.split(r"(?<=[.\u3002;\uff1b!?\uff01\uff1f])\s+", line):
            tags = set(gate["TAG"].findall(sentence))
            if tags - defined or gate["HEX"].search(sentence):
                raise ValueError(f"unbound claim in line {index}: {sentence}")
            if not tags and any(gate[key].search(sentence) for key in ("EXPECT", "LINEREF", "STATUS")):
                raise ValueError(f"claim tag needed in line {index}: {sentence}")
    with REPORT.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(body)
    print(f"Report SHA before gate: {sha(REPORT)}")

if __name__ == "__main__":
    main()
