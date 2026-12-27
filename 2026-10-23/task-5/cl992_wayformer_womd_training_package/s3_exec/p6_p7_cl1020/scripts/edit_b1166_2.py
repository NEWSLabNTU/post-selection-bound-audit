from pathlib import Path
f = Path('drafts/B1166_draft.md')
s = f.read_bytes().decode()
for a, b in (("writing only below `/home/thsxw/wf_p7_cl1020` [N01].", "writing only below `/home/thsxw/wf_p7_cl1020` [C15][C27]."),
             ("The programs rename only within one folder [N01].", "A failed folder is renamed inside its own parent folder [C05]."),
             ("plus a field-by-field comparison of the records |", "plus a field-by-field comparison of the records [C24][C25] |")):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
f.write_bytes(s.encode())
