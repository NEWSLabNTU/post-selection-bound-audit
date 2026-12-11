"""CL471 supplement 06, start step 0: refuse to send unless every file has the SHA submitted for approval.
usage: python checks/s06_verify_before_start_v1.py > records/<new name>       (exit 0 and BYTES_AS_SUBMITTED, or exit 3)
This shows the bytes are those submitted.  It does not show that they were approved: that is the reviewer's ruling."""
import datetime
import hashlib
import pathlib
import sys

H = pathlib.Path(__file__).resolve().parent.parent
SUBMITTED = {
    'remote/deploy_start_v3_1.sh': '96416dbbefe5cd920d282b374400b7cb9865c77879733db660b7b18eaf6c347b',
    'remote/watch_launch_v4_1.sh': 'd7f7a42ba83ef127caefa9f3ac8e303d918055a7503a8a70ef8afd27588a5489',
    'remote/formal_daemon_v3_1.py': '6582177450b32e594d5060389fce508f3c8d8f7f110e8e184cbc1d28eae7305f',
    'remote/launch_preconditions_v1.py': 'bc5105365f8ade8e05abdd55576a9b4d905faf7dea6f4d1eb502789193e0d901',
    'checks/s06_acceptance_compare_142_v2.sh': 'c8e6460a98d3d9dd8c41d1b4416736adb1c232172477209402da3971df2718bb',
    'remote/ssh142.py': '03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d',
}
print('CHECKED_AT', datetime.datetime.now().astimezone().isoformat(timespec='seconds'))
bad = 0
for rel, want in SUBMITTED.items():
    got = hashlib.sha256((H / rel).read_bytes()).hexdigest()
    print('%s %s %s' % ('OK  ' if got == want else 'DIFF', got, rel))
    bad += got != want
print('BYTES_AS_SUBMITTED' if not bad else 'DO_NOT_SEND %d' % bad)
sys.exit(3 if bad else 0)
