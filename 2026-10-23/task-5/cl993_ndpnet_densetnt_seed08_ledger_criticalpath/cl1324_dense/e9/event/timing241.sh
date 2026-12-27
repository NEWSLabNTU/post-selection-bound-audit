set -eu
umask 077
ulimit -c 0
printf '%s' 'eyJnbyI6ICI0MmQxMTkwOTZhMzMxMTk3MGFkYWZiNWY2N2M4Y2MxNzU0N2VjODQzYTc0NjIwY2IxYjYwNDE1YjRhMWU5NDJmIn0=' | base64 -d | /usr/bin/python3 -IB /home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9/code/admin24.py timing 241 91d91742d40c6fa03ac46ff9847038689ddddbc8a21f5b0f418daa47573bd976 0ecfaab91401b2ab324d6721a24bf90bae1e43c6877ea80dc7b87b223701a6ad
