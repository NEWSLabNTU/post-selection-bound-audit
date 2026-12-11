nvidia-smi --query-gpu=index,memory.used --format=csv,noheader 1>&2
ls -l /home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt 1>&2
sha256sum /home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt 1>&2
base64 -w0 /home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt
