nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
# Read-only: file names and sizes in the finished 07 ledger folder, and where the sources name the file eval.<n>.
ls -l --time-style=full-iso /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261007
grep -rnE --include='*.py' "eval\.|/eval" /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sources 2>/dev/null | grep -vE "\.eval\(|do_eval" | cut -c1-220 | head -12
