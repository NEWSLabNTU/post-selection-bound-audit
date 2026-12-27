set -eu
umask 077
ulimit -c 0
printf '%s' 'eyJzZXNzaW9uIjogIjkxZDkxNzQyZDQwYzZmYTAzYWM0NmZmOTg0NzAzODY4OWRkZGRiYzhhMjFmNWIwZjQxOGRhYTQ3NTczYmQ5NzYifQ==' | base64 -d | /usr/bin/python3 -IB /home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9/code/admin24.py start 241 91d91742d40c6fa03ac46ff9847038689ddddbc8a21f5b0f418daa47573bd976 dd8cd45f753950c3df597448c4cda84b766f02fe3c976f8d2e37e28d0b052b13
