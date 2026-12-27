import sys
b = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr08_gpu1_restart_20261219/cases/rehearsal_pc_01/previous_running'
print(open(b + ("/gpu_apps" if "--query-compute-apps=pid" in sys.argv else "/gpu_mem")).read().strip())
