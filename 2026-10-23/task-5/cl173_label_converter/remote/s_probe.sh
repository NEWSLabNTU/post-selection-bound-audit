date -Iseconds
N=/home/thsxw/cl131/policy_pipeline_v1_0
echo "55c174272d7d961e5535a01f8c60e514557984cd8dcb3e3595b7d067cd745751  $N/code_s2/deploy_cl162_stage2.tar" | sha256sum -c -
cd $N/code_s2 && sha256sum cl162/*.py tests/*.py
ls -la /home/thsxw/cl131/cl151_scoring/out/
find /home/thsxw/cl131/formal_s20261008 -maxdepth 4 -name "actions.csv" -o -maxdepth 4 -name "windows.csv" -o -maxdepth 4 -name "SUMMARY.json" | head
for f in /home/thsxw/cl131/cl151_scoring/out/actions.csv $(find /home/thsxw/cl131/formal_s20261008 -maxdepth 4 -name actions.csv); do echo "== $f"; head -1 $f; done
for f in /home/thsxw/cl131/cl151_scoring/out/windows.csv $(find /home/thsxw/cl131/formal_s20261008 -maxdepth 4 -name windows.csv); do echo "== $f"; head -1 $f; done
echo === end
