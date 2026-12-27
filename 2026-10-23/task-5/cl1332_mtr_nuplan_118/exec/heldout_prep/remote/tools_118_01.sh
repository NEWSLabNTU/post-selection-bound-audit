nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: which encryption libraries are importable on this host, and the free local space
date -Is
for py in /home/thsxw/cl820/cl823/venv/bin/python /usr/bin/python3; do for m in cryptography nacl Crypto; do timeout 20 $py -B -c "import $m; print('$py', '$m', getattr($m, '__version__', '?'))" 2>/dev/null || echo "$py $m absent"; done; done
openssl version; df -B1 --output=avail /home/thsxw | tail -n 1
echo READ_DONE
