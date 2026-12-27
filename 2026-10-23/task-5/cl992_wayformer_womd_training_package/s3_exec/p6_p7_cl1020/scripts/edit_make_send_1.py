from pathlib import Path
f=Path(__file__).resolve().parents[1]/'code/cl1063/make_send.py'; t=f.read_bytes().decode()
for a,b in [('echo "$B%d" | base64 -d | bash; r=$?','bash <(echo "$B%d" | base64 -d) < /dev/null; r=$?'),("it is run by bash from standard input of its own.","it is run by bash from a pipe of its own, with an empty standard input, so a program in it cannot read what follows.")]:
    assert t.count(a)==1,a
    t=t.replace(a,b)
f.write_bytes(t.encode())
