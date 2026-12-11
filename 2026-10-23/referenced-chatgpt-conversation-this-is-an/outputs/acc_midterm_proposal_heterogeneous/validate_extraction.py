from pathlib import Path

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parent
PDF = ROOT / "ACC_Midterm_Proposal_Heterogeneous_Platoon_Final_v5.pdf"

text = "\n".join((page.extract_text() or "") for page in PdfReader(PDF).pages)

required = [
    "ẋi = vi",
    "v̇i = ai",
    "τi ȧi + ai = ui",
    "以 xi、vi、ai 與 ui",
    "τi>0",
    "車輛差異僅由 τi",
    "kp>0",
    "θ=(h,kp,kv)",
    "θN = (hN, kp,N, kv,N)",
    "|Gi(jω)| ≤ 1",
    "∀ω ≥ 0",
    "A 組與 O 組",
    "T=4 s",
    "0≤ζ≤1",
    "vL(t)",
    "Ri,peak = max |δvi|",
    "Ri,2 = (∫|δvi|2dt)1/2",
    "ji=ȧi",
    "āi,2(t)",
    "Δ t",
    "O 前快後慢組",
    "O-N",
    "O-C",
    "A-N",
    "A-C",
    "θC 下重複三組配置",
]

forbidden = [
    "@@",
    "TOKEN",
    r"\div",
    "Via",
    "T=ms",
    "0 前快",
    "0-N",
    "0-C",
    "0-c",
    "O^-N",
    "A^-N",
    "A=C",
    "κ0",
    "Yiming Lu",
    "�",
]

missing = [item for item in required if item not in text]
present_forbidden = [item for item in forbidden if item in text]

if missing or present_forbidden:
    raise SystemExit(
        f"Extraction validation failed. Missing={missing}; "
        f"forbidden={present_forbidden}"
    )

print(f"PASS: {len(required)} required strings present; no forbidden strings found.")
