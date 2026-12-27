from pathlib import Path
p = Path('site241/z01_start.part'); t = p.read_bytes().decode('utf-8')
a = 'else B=$PWD/full/base; nice'
assert t.count(a) == 1
t = t.replace(a, 'else B=/home/thsxw/cl1344_full_b15; [ "$(df --output=avail -BG /home | tail -1 | tr -d " G")" -ge 100 ] || exit 1; mkdir $B; nice')
p.write_bytes(t.encode('utf-8'))
