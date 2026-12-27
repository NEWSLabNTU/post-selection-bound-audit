"""Names of the records that are not UTF-8 text."""
import glob
for f in sorted(glob.glob('records/*')):
    try:
        open(f, encoding='utf-8').read()
    except UnicodeDecodeError as e:
        print(f, e.start)
