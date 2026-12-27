"""Make the negative cases from a staged package and run check_package.py on the positive and every
negative case. Usage: run_checks.py T5 STAGEDIR NEGROOT DISPATCH ALLOW
Each negative case changes one thing and names the row that must fail."""
import pathlib, sys, json, subprocess, hashlib
T5, STAGE, NEG, DISP, ALLOW = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3]), sys.argv[4], sys.argv[5]
PY = sys.executable
CHECK = str(pathlib.Path(__file__).with_name("check_package_r3.py"))
q0 = (STAGE / "QUESTION.md").read_bytes().decode("utf-8")
L0 = q0.split("\n")

def block_line(lines, bid, k):
    b = lines.index(next(s for s in lines if s.startswith(f"===== {bid} BEGIN")))
    pre = f"{k:>4} | "
    for j in range(b + 1, len(lines)):
        if lines[j].startswith(pre): return j
    raise KeyError((bid, k))

def req(text): return json.dumps(dict(model="gpt-6.3-astra", reasoning=dict(effort="max"), max_output_tokens=100000, background=True, input=text), ensure_ascii=False).encode("utf-8")

cases = []
L = list(L0); j = block_line(L, "D2", 65); assert "lowest" in L[j]; L[j] = L[j].replace("lowest", "lawest", 1)
cases.append(("neg_r1_onechar", "R1", "\n".join(L), None))
L = list(L0); j = block_line(L, "D3", 40); del L[j]
cases.append(("neg_r1_dropline", "R1", "\n".join(L), None))
L = list(L0); j = block_line(L, "D4", 75); L.insert(j + 1, "DenseTNT pooled L = 0.734 on seed 20261006")
cases.append(("neg_r2_dense", "R2", "\n".join(L), None))
L = list(L0); j = block_line(L, "D2", 83); assert L[j].count("[server path]") == 1
L[j] = L[j].replace("[server path]", "/tmp3/thsxw_mtr_formal/nuplan_142_inputs")
cases.append(("neg_r2_path", "R2", "\n".join(L), None))
t = q0.replace("lowest", "lawest", 1)
cases.append(("neg_r3_request", "R3", q0, req(t)))
L = list(L0); j = L.index(next(s for s in L if s.startswith("2. Under Annex W"))); L.insert(j + 1, "3. Should the owner sign this page?")
cases.append(("neg_x1_question", "X1", "\n".join(L), None))

def run(d):
    out = subprocess.run([PY, "-I", "-B", CHECK, T5, str(d), DISP, ALLOW], capture_output=True)
    return out.returncode, out.stdout.decode("utf-8")

ok = True
rc, o = run(STAGE)
rows = {l.split(":")[0][4:]: l.split(": ")[1] for l in o.replace("\r", "").split("\n") if l.startswith("ROW ")}
good = rc == 0 and all(v == "PASS" for v in rows.values()) and "RESULT: PASS" in o
print("positive", STAGE.name, rows, "RESULT", "PASS" if "RESULT: PASS" in o else "FAIL", "->", "as required" if good else "NOT AS REQUIRED")
ok &= good
assert not NEG.exists(), "negative-case folder exists"
NEG.mkdir(parents=True)
for name, row, text, rq in cases:
    d = NEG / name; d.mkdir()
    (d / "QUESTION.md").open("xb").write(text.encode("utf-8"))
    (d / "request.json").open("xb").write(rq if rq is not None else req(text))
    rc, o = run(d)
    rows = {l.split(":")[0][4:]: l.split(": ")[1] for l in o.replace("\r", "").split("\n") if l.startswith("ROW ")}
    good = rows.get(row) == "FAIL" and "RESULT: FAIL" in o
    first = [l.strip() for l in o.replace("\r", "").split("\n") if l.startswith("    ")][:3]
    print("negative", name, "must fail", row, "->", rows, "->", "as required" if good else "NOT AS REQUIRED", "|", " / ".join(first))
    ok &= good
print("RUN RESULT:", "PASS" if ok else "FAIL")
