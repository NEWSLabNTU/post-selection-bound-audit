import json, sys
src, dst = sys.argv[1], sys.argv[2]
with open(src, encoding="utf-8") as f:
    d = json.load(f)
c = d.get("content", d)
out = []
def walk_elems(elems):
    for e in elems:
        if "paragraph" in e:
            s = "".join(r.get("textRun", {}).get("content", "") for r in e["paragraph"].get("elements", []))
            out.append(s.rstrip("\n"))
        elif "table" in e:
            for row in e["table"].get("tableRows", []):
                cells = []
                for cell in row.get("tableCells", []):
                    tmp = []
                    for ce in cell.get("content", []):
                        if "paragraph" in ce:
                            tmp.append("".join(r.get("textRun", {}).get("content", "") for r in ce["paragraph"].get("elements", [])).strip())
                    cells.append(" / ".join(tmp))
                out.append(" | ".join(cells))
def walk_tabs(tabs):
    for t in tabs:
        body = t.get("documentTab", {}).get("body", {}).get("content", [])
        walk_elems(body)
        walk_tabs(t.get("childTabs", []))
if "tabs" in c:
    walk_tabs(c["tabs"])
else:
    walk_elems(c.get("body", {}).get("content", []))
with open(dst, "w", encoding="utf-8") as f:
    f.write("revisionId=" + str(c.get("revisionId")) + "\n")
    f.write("\n".join(out))
print("lines", len(out), "rev", c.get("revisionId"))
