from pathlib import Path

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parent
PDF = ROOT / "ACC_Midterm_Proposal_Heterogeneous_Platoon_Final_v6_Compatibility.pdf"

reader = PdfReader(PDF)
text = "\n".join((page.extract_text() or "") for page in reader.pages)

required = [
    "ẋi = vi",
    "v̇i = ai",
    "τi ȧi + ai = ui",
    "以 xi、vi、ai 與 ui",
    "τi>0",
    "車輛差異僅由 τi",
    "ri,des = d0 + h vi",
    "kp>0",
    "θ=(h,kp,kv)",
    "不同的 θ",
    "θN = (hN, kp,N, kv,N)",
    "對相同 h 的候選",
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
    "Department of Civil Engineering",
    "7  組員分工",
    "陸一銘： 搜尋研究課題、制定研究計畫並製作研究提案。",
    "楊宥廷： 參與研究課題討論、提出研究計畫優化方案並製作簡報。",
    "吳昀宸： 參與研究課題討論、提出研究提案與簡報的修改建議，並負責上臺報告研究計畫。",
]

forbidden = [
    "@@", "TOKEN", r"\div", "Via", "T=ms", "0 前快", "0-N",
    "0-C", "0-c", "O^-N", "A^-N", "A=C", "κ0", "Yiming Lu", "�",
]

missing = [item for item in required if item not in text]
present_forbidden = [item for item in forbidden if item in text]
if len(reader.pages) != 8 or missing or present_forbidden:
    raise SystemExit(
        f"Compatibility validation failed: pages={len(reader.pages)}, "
        f"missing={missing}, forbidden={present_forbidden}"
    )

print(
    f"PASS: {len(reader.pages)} pages; {len(required)} required strings present; "
    "no forbidden strings found."
)
