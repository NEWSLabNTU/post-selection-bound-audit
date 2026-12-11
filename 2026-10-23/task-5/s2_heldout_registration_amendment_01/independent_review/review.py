"""Prepare and send fixed, locally archived S2 review packets."""
import hashlib
import difflib
import json
from pathlib import Path
import sys
import urllib.request
import winreg

here = Path(__file__).resolve().parent
project = here.parents[1]
stage, action = sys.argv[1:]
assert stage in ("initial", "recovery", "targeted", "r4_high", "r6_high", "r7_high") and action in ("prepare", "send")
draft = here.parent / ("S2_AMENDMENT_01_DRAFT_r3.md" if stage == "targeted" else "S2_AMENDMENT_01_DRAFT_r2.md")
if stage == "r4_high":
    draft = here.parent / "S2_AMENDMENT_01_REVIEWED_r4.md"
    pin = "5782c3fc36e45c4ad4dae2f36ac1e366998f9262abac18216dc71f472014679f"
    assert hashlib.sha256(draft.read_bytes()).hexdigest() == pin
if stage == "r6_high":
    draft = here.parent / "S2_AMENDMENT_01_DRAFT_r6.md"
    pin = "75aa59037b5feb85316844aed317eb59d205230cc398877e359c0bc610df6f8c"
    assert hashlib.sha256(draft.read_bytes()).hexdigest() == pin
if stage == "r7_high":
    draft = here.parent / "S2_AMENDMENT_01_DRAFT_r7.md"
    pin = "655fcea9716bc3b9a3faa7154d96cb1daddef3a549ebb6cc74a9d1f23773633f"
    assert hashlib.sha256(draft.read_bytes()).hexdigest() == pin
text = draft.read_text(encoding="utf-8")
anchors = text.split("```claims")[-1].split("```")[0].strip().splitlines()
parts = [(here / "BRIEF.md").read_text(encoding="utf-8")]
if stage == "r6_high":
    parts = [f"""Independent closure review of S2 Amendment 01 r6, local SHA-256 {pin}.
Decide whether the identified candidate is ready for owner signature. Evaluate (1) the relationship between the registered reporting obligations, applicable site restrictions, and the role of gate 7b, including unresolved conflicts, and (2) the accuracy of the review history for each version. Also flag any material new defect in the changes. Assess whether the text resolves each prior signature blocker or leaves it open, giving the strongest evidence for your judgment. Distinguish future execution evidence from a signature prerequisite. Do not assume earlier opinions or the local disposition are correct.
C01-C08 are underlying records with different scopes. C09-C12 are historical evidence of what reviewers said, not scientific authority. C11 predates C12. Exact revision diffs and the full candidate follow. Historical sources are reproduced in their original languages. Work from supplied sources, cite sections and passages, and identify any missing evidence and its consequence. Return PASS, REVISE or INDETERMINATE on these bytes, with reasons in English (up to 1500 words). End with END OF REVIEW."""] 
if stage == "r4_high":
    parts.append(f"Give a direct independent disposition for the attached r4, locally pinned SHA-256 {pin}. State PASS if suitable for owner signature as written, REVISE if edits are required before signature, or INDETERMINATE if the evidence cannot decide. Explain any blocker with exact passages. Evaluate future site-gate obligations separately. Do not infer the owner's preferred answer.")
if stage == "r7_high":
    parts = [f"""Independent high-effort closure review of S2 Amendment 01 r7 (locally verified SHA-256 {pin}). Evaluate the single change in the context of the full candidate, the original governing sources, and the prior r6 opinion. Does the changed paragraph close the missing-output and schema-mismatch access issue? Separately, is this version ready for signature? Identify any remaining blocker, distinguish a binding provision from a suggested editorial choice, and give a concrete counterexample and original source for any substantive objection. Earlier opinions are historical evidence and have no normative force. Distinguish an undefined registered value, an authorized suppression, and an omitted registered output. Address the effect of the change on any other obligation. Use your own judgment. Return PASS, REVISE or INDETERMINATE for the exact candidate, with reasons in English (up to 1000 words). End with END OF REVIEW."""]
    previous = (here.parent / "S2_AMENDMENT_01_DRAFT_r6.md").read_bytes()
    assert hashlib.sha256(previous).hexdigest() == "75aa59037b5feb85316844aed317eb59d205230cc398877e359c0bc610df6f8c"
    parts.append("Version diff\n" + "".join(difflib.unified_diff(previous.decode().splitlines(True),draft.read_bytes().decode().splitlines(True),"r6","r7", n=0)))
    parts.extend(["Previous independent verdict on r6", (here / "r6_high_response.md").read_text(encoding="utf-8")])
if stage == "targeted":
    parts.append("Reassess the revised text against the governing records and the earlier independent review. State which issues persist and identify any newly introduced material error.")
for line in anchors:
    ref, kind, filename, digest = (v.strip() for v in line.split("|"))
    source = (project / filename).read_bytes()
    assert kind == "sha" and hashlib.sha256(source).hexdigest() == digest
    parts.extend([ref + " | " + filename, source.decode("utf-8-sig")])
if stage == "targeted":
    parts.append((here / "recovery_response.md").read_text(encoding="utf-8"))
if stage == "r6_high":
    versions = [("S2_AMENDMENT_01_REVIEWED_r4.md","5782c3fc36e45c4ad4dae2f36ac1e366998f9262abac18216dc71f472014679f"),("S2_AMENDMENT_01_DRAFT_r5.md","0cce7bd0713661f6b28df59b16e89c508bb703357c9c40b9cf0e28918bae36c7"),(draft.name,pin)]
    previous = None
    for filename, digest in versions:
        raw = (here.parent / filename).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest
        lines = raw.decode("utf-8").splitlines(keepends=True)
        if previous:
            parts.append("".join(difflib.unified_diff(previous, lines, previous_name, filename, n=0)))
        previous, previous_name = lines, filename
parts.extend(["Document for review | " + draft.name, text])
packet = "\n\n".join(parts)
file = here / (stage + "_packet.txt")
if action == "prepare":
    with file.open("xb") as fp:
        fp.write(packet.encode())
    print(file.name, len(packet.encode()))
    sys.exit()
assert file.read_bytes() == packet.encode()
limit = {"initial": 10000, "recovery": 24000, "targeted": 96000, "r4_high": 120000, "r6_high": 64000, "r7_high": 30000}[stage]
# Reserve each request at a conservative byte-based input bound plus framing.
reserve = (len(packet.encode()) + 8192) * 8e-6 + limit * 40e-6
used = 0.0
for reservation in here.glob("*.reserved"):
    response = here / (reservation.stem + "_response.json")
    if response.exists():
        usage = json.loads(response.read_bytes())["usage"]
        assert usage["service_tier"] == "standard" and usage["speed"] == "standard"
        assert usage["cache_creation_input_tokens"] == usage["cache_read_input_tokens"] == 0
        used += usage["input_tokens"] * 8e-6 + usage["output_tokens"] * 40e-6
    else:
        used += float(reservation.read_text())
assert reserve + used <= 10
data = json.dumps(dict(model="claude-fable-5-2", max_tokens=limit,
                       output_config={"effort":{"r4_high":"high","r6_high":"high","r7_high":"high","recovery":"low"}.get(stage,"medium")},
                       messages=[{"role":"user","content":packet}])).encode()
with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as registry:
    key = winreg.QueryValueEx(registry, "ANTHROPIC_API_KEY")[0]
req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=data,
                             headers={"x-api-key":key,"anthropic-version":"2023-06-01","content-type":"application/json"})
with (here / (stage + ".reserved")).open("x") as fp:
    fp.write(str(reserve))
with urllib.request.urlopen(req, timeout=650) as resp:
    raw = resp.read()
(here / (stage + "_response.json")).write_bytes(raw)
obj = json.loads(raw)
answer = "\n".join(b["text"] for b in obj["content"] if b["type"] == "text")
(here / (stage + "_response.md")).write_bytes(answer.encode())
print(obj["model"], obj["stop_reason"], obj["usage"])
