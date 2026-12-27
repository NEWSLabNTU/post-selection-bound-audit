set -eu
umask 077
ulimit -c 0
printf '%s' 'eyJzZXNzaW9uIjogIjMxNzlmODVkZTU1OTExZWNhMGM5MThlNGFlY2YwOWE2ZDI0YWIyMDI0Y2U4NjExOGJkNDg1YWQzMWQxOTQ5YjYifQ==' | base64 -d | /usr/bin/python3 -IB /home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9_a02/code/admin24.py start 241 3179f85de55911eca0c918e4aecf09a6d24ab2024ce86118bd485ad31d1949b6 e9a6800510f4d9b9390ff8335137d2ece7b631c0390320802b969eecd2432e57
