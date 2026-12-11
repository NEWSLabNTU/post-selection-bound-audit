import pathlib
# CL992-S3 counterpart of CL211 full_code/paths_cl208.py (digests in records/DIFFS_COPIES.txt): every write path under the new
# 241 directory; the raw shards are read in place (convert_shard names them itself).
ROOT=pathlib.Path('/mnt/evo/thsxw/womd_train')
SHARD='00008'
S3=ROOT/'cl992_s3'
P=S3/'reconvert_logs'/SHARD
CONVERTED=S3/'reconvert'/SHARD
PILOT=S3/'p1'
ALLOWED=[str(S3)]
DENY_READ=['/mnt/evo/thsxw/womd_eval']
