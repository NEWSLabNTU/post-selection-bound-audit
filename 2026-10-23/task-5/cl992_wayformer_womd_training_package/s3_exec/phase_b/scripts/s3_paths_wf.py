import os,pathlib
# CL992-S3 phase B, 142 counterpart of CL211 full_code/paths_cl208.py (79343a71...): every write path under the new 142
# directory /tmp3/thsxw_wf/womd_v1.  Run and shard come from the environment, as CL211's did.
#   S3_RUN=pre       : step 4, import and one-scene native preprocessing of 00008 (first scene of the summary)
#   S3_RUN=p7a | p7b : the two independent 00008 writes of step 5 (separate cache roots, separate logs)
#   S3_RUN=full      : step 6, the 100 roots
# The cache root sits two levels below cache_path, as in CL211 (cache_path/<dataset_name>/<phase>), so that the
# entry's check_read_layout lands on it: cache_path=<base>, dataset_name=cache_raw, phase=training-<shard>.
WROOT=pathlib.Path('/tmp3/thsxw_wf/womd_v1')
SHARD=os.environ.get('S3_SHARD','00008')
RUN=os.environ['S3_RUN']
assert len(SHARD)==5 and SHARD.isdigit(),SHARD
assert RUN in ('pre','p7a','p7b','full'),RUN
BASE=WROOT if RUN=='full' else WROOT/'pre' if RUN=='pre' else WROOT/'p7'/RUN[-1]
CACHE=BASE/'cache_raw'/('training-'+SHARD)
CONVERTED=WROOT/'converted'/SHARD
CODE=WROOT/'code'
P=WROOT/'logs'/RUN/SHARD
P4_RECEIPT=WROOT/'receipts'/'P4'/(SHARD+'.txt')
ALLOWED=[str(WROOT)]
DENY_READ=[]
