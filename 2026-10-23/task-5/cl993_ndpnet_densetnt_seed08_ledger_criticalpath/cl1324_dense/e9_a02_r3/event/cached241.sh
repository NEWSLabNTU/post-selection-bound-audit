set -eu
umask 077
ulimit -c 0
printf '%s' 'eyJnbyI6ICJjZjgwMmZmNjYzYmJiZWFlMDlmMzQxZDJkY2Y4NGZjYmYxOGZkNjI3NDBhZmFiYzk5Y2M5N2FkYzI3ODIzOTgwIn0=' | base64 -d | /usr/bin/python3 -IB /home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9_a02/code/admin24.py cached 241 3179f85de55911eca0c918e4aecf09a6d24ab2024ce86118bd485ad31d1949b6 62124e2702e60693a864d02bdb37c0d2b83f3bf00b55dca8adc26bbc5338082f
