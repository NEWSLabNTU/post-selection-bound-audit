import unittest,struct,zlib,io,zipfile
from stage import parse_header
from audit_partition import key,day
class DataPreparationTests(unittest.TestCase):
 def test_day_groups_different_recordings_together(self):
  self.assertEqual(day('2021.06.14.16.32.09_veh-35'),day('2021.06.14.18.33.41_veh-35'))
  self.assertNotEqual(day('2021.06.14.16.32.09_veh-35'),day('2021.06.15.16.32.09_veh-35'))
 def test_partition_key_has_no_gain(self):
  self.assertEqual(key('partition','abc'),key('partition','abc'));self.assertNotEqual(key('partition','abc'),key('unit','abc'))
 def test_real_zip_header_and_crc(self):
  raw=b'SQLite format 3\x00'+b'fixture'*100;buffer=io.BytesIO()
  with zipfile.ZipFile(buffer,'w',zipfile.ZIP_DEFLATED) as z:z.writestr('data/cache/train_boston/x.db',raw)
  blob=buffer.getvalue()
  with zipfile.ZipFile(io.BytesIO(blob)) as z:
   info=z.infolist()[0];row=dict(compression=info.compress_type,CRC32=info.CRC,compressed_bytes=info.compress_size,bytes=info.file_size)
   flags,fn,extra=parse_header(blob[:30],row);decoded=zlib.decompress(blob[30+fn+extra:30+fn+extra+info.compress_size],-15)
   self.assertEqual(decoded,raw);self.assertEqual(zlib.crc32(decoded)&0xffffffff,row['CRC32'])
 def test_encrypted_header_rejected(self):
  header=struct.pack('<IHHHHHIIIHH',0x04034b50,20,1,8,0,0,0,0,0,0,0)
  with self.assertRaises(AssertionError):parse_header(header,dict(compression=8,CRC32=0,compressed_bytes=0,bytes=0))
if __name__=='__main__':unittest.main()
