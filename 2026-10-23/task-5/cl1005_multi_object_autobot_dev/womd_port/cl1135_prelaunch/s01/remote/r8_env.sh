f=/home/thsxw/cl131/cl1005_multiobj/womd/v4/env.sh
echo "FILE v4_env.sh $(sha256sum $f | cut -c1-64) $(base64 -w0 $f)"
