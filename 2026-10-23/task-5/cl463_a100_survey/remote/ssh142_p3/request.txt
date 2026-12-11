nvidia-smi -L
echo "--- gdal"; (command -v gdal-config && gdal-config --version) 2>&1; dpkg -l 'libgdal*' 2>/dev/null | grep '^ii' | awk '{print $2,$3}'
echo "--- python3.10 dev headers"; ls /usr/include/python3.10/Python.h 2>&1
echo "--- environment modules"; bash -lc 'type module >/dev/null 2>&1 && module avail 2>&1 | head -40 || echo "module cmd not available"'
