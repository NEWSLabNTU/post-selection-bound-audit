import hashlib, json, os
T = r"D:\Codex\2026-10-23\task-5"
R = os.path.join(T, "cl625_skills_rebuttal")
ITEMS = [
    (os.path.join(R, "REBUTTAL_CL625_FOR_FABLE.md"), "a35489546d61e85ea0a37a6eb06bcc8223b31956c41849f460873337267adb6c"),
    (os.path.join(T, "cl623_external_view_skills", "PACKET_SKILLS_CL623.md"), "f036a654a23cf38c6d8924d5e9d33bfe874528fc6d72690f8fe8eb27acdfa6f7"),
    (os.path.join(T, "cl623_external_view_skills", "response_fable52", "raw_response.json"), "70352c654d14fb022b89f294a6488e2758ea48c2c20e8bf117cb054c00de4c83"),
    (os.path.join(T, "cl623_external_view_skills", "response_fable52", "RESPONSE_CL623.md"), "8748775d429df157917da928407a76797357e88b10963ab3ab7c28dc852945bd"),
]
res = []
for p, e in ITEMS:
    b = open(p, "rb").read()
    g = hashlib.sha256(b).hexdigest()
    res.append({"path": p, "expected": e, "got": g, "match": g == e, "crlf": b"\r\n" in b, "bom": b[:3] == b"\xef\xbb\xbf"})
out = {"items_compared": len(res), "all_match": all(r["match"] for r in res), "items": res,
       "out_dir_exists": os.path.exists(os.path.join(R, "response_fable52"))}
json.dump(out, open(os.path.join(R, "records", "check_inputs_cl625.out.json"), "w"), indent=2)
print(json.dumps(out, indent=1))
