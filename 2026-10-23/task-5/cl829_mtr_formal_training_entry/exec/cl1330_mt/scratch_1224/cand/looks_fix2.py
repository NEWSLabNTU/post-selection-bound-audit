from pathlib import Path
p = Path(__file__).resolve().parent / 'looks_body.md'
s = p.read_text('utf-8')
a = '挂载时都没有开配额。'
assert s.count(a) == 1
s = s.replace(a, '挂载时都没有开配额 {{E site241/look_1224/q02_labels_stat_host241.txt | /home/thsxw: /dev/sdb1 /home  ext4   rw,relatime}}{{E site241/look_1224/q02_labels_stat_host241.txt | /mnt/evo/thsxw: /dev/nvme1n1p1 /mnt/evo ext4   rw,relatime}}。')
p.write_text(s, 'utf-8', newline='\n')
