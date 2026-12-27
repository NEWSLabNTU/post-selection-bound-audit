D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135
date -Iseconds; sha256sum $D/pre_b.log; grep -v "^  File\|^    " $D/pre_b.log | cut -c1-6000; ls -laR $D/pre_b | head -40
