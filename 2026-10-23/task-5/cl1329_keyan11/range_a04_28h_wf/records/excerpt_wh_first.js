await eval(load("rr"))("audit_wh.py","","audit_wh.txt",true)
text(load("raw_records/audit_wh.txt")?.split("\n").filter(l=>/^(observed events|destructive|raw direct|transport or request|nonzero|supplement \d+ (def|\s+.*(?:reasons=|base=|return r|key=|r.require\(\(f.source))))/.test(l)))
