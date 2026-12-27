import os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for k in "w0115 w0490 w2424 w1250 w2397".split():
    b = open(H + "/fulltext/" + k + "/text.txt", "rb").read(); print(k, "lone CR", b.count(b"\r") - b.count(b"\r\n"), "CRLF", b.count(b"\r\n"), "LF", b.count(b"\n"))
