# CL870 owner clarification

The owner authorized the DataLoader's automatically created temporary IPC in /dev/shm and required a task-scoped residual check after exit. The authorization covers objects created by the task processes, with existing objects left alone.

The owner authorized using a 5090 alongside other processes when available GPU memory is sufficient. During tests 2 and 3, capture nvidia-smi on the selected card every 10 seconds, including utilization and the memory attributed to other compute processes. Label every step measurement as measured with card sharing. This revises the dispatch's exclusive-card condition and the associated P2 acceptance fixture. Post-exit cleanup remains required.
