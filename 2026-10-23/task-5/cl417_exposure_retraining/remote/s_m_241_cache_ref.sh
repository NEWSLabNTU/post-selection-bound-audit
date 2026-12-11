date -Iseconds
grep -rnoE '.{0,80}cache_v2(/HEADER\.json|_HEADER\.json)?.{0,40}' /home/thsxw/cl131/cl308_womd_noise_w1/code /home/thsxw/cl131/cl308_womd_noise_w1/ctl /home/thsxw/cl131/cl307_womd_recompute --include='*.py' --include='*.sh' --include='*.json' --include='*.txt' 2>/dev/null | cut -c1-260 | head -20
grep -rlE 'womd_train' /home/thsxw/cl131 --include='*.py' --include='*.sh' --include='*.json' 2>/dev/null | head -20
