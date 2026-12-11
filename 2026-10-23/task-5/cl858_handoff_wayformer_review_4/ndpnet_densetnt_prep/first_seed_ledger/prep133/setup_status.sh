date -Is
python3 -B -c 'import torch; print(torch.__version__,torch.version.cuda)'
ps -u thsxw -o pid,etime,args | grep -E 'pip install|setup.py' || true
df -B1 /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
