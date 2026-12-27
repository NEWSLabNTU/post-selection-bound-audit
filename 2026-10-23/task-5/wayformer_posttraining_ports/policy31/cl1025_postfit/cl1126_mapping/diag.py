from step0 import C,H
raw=(C/'records/cl556/receipt_inventory_v2_final.txt').read_bytes()
print('first rows',raw.splitlines(True)[:3])
print('LF',raw.count(b'\n'),'CRLF',raw.count(b'\r\n'))
print('regex',next(x for x in (H/'step0.py').read_bytes().splitlines() if b're.findall' in x))
print('parsed receipt log rows',[x for x in (H/'records/step0.txt').read_bytes().splitlines() if b'BATCH_RECEIPT' in x])
