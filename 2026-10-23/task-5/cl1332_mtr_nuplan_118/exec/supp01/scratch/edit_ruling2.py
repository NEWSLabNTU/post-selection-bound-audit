from pathlib import Path
src = (Path(__file__).resolve().parent / 'edit_ruling.py').read_text(encoding='utf-8')
head, tail = src.split("with open(X / 'OWNER_MT118_02.txt', 'x'")
tail = "edit(S / 'report/build_supp01.py'," + tail.split("edit(S / 'report/build_supp01.py',")[1]
assert tail.count("(\"S / 'serial/TEST_SERIAL.txt', \", \"S / 'serial/TEST_SERIAL.txt', S /") == 1
tail = tail.replace("(\"S / 'serial/TEST_SERIAL.txt', \", \"S / 'serial/TEST_SERIAL.txt', S /", "(\"S / 'serial/SUMS_BEFORE_START_serial.txt', S / 'serial/TEST_SERIAL.txt', \", \"S / 'serial/SUMS_BEFORE_START_serial.txt', S / 'serial/TEST_SERIAL.txt', S /")
exec(compile(head.replace('__file__', repr(str(Path(__file__).resolve()))) + tail, 'edit_ruling2', 'exec'))
