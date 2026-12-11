import hashlib, json, os
D = r"D:\Codex\2026-10-23\task-5\cl623_external_view_skills"
P = os.path.join(D, "PACKET_SKILLS_CL623.md")
EXP = "f036a654a23cf38c6d8924d5e9d33bfe874528fc6d72690f8fe8eb27acdfa6f7"
b = open(P, "rb").read()
got = hashlib.sha256(b).hexdigest()
out = {"items_compared": 1, "item": P, "expected": EXP, "got": got, "match": got == EXP,
       "bytes": len(b), "crlf_count": b.count(b"\r\n"), "bom": b[:3] == b"\xef\xbb\xbf",
       "out_dir_exists": os.path.exists(os.path.join(D, "response_fable52"))}
json.dump(out, open(os.path.join(D, "records", "check_packet_cl623.out.json"), "w"), indent=2)
print(json.dumps(out, indent=1))
