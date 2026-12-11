# Supplement 05 acceptance plan

The destructive request is staged for the additional executable binding. The earlier read-only inventory and creation-receipt checks are recorded separately. This plan binds the exact cleanup source and the rehearsal before execution of the apply branch.

| Property | Check and SHA-256 | Passing case and authority | One change that fails |
| --- | --- | --- | --- |
| Exact source identity | `supp05_cleanup_241.py` `af68b59df3b4a7db2b7ecae166a609ddb69fe6fc15ea0030268606db8ef11b9a` | Each path matches the dispatch and creation receipts 0169/0172. A regular, single-link, 16 GiB file owned by UID 1000090 has the receipt 0180 modification time. | Change the recorded modification time by one nanosecond. Neither target is removed. |
| Toshiba folder ownership and inventory | `supp05_cleanup_rehearsal.py` `37d243031ede112e5431bf10b5b5d2eac74d492e46b004f6197c1959cab8a260` | The exact task folder is private, on `/mnt/toshiba`, and holds the single matching synthetic file. The rehearsal removes the file and empty folder. | Add one extra child. The initial preflight refuses before either target is removed. |
| Home output preservation and completed listings | `supp05_cleanup_rehearsal.py` `37d243031ede112e5431bf10b5b5d2eac74d492e46b004f6197c1959cab8a260` | The simulated operation list is the exact two files and Toshiba task folder. The home directory and eight staged entries remain present. A live successful apply records remaining entries, pre/post free bytes, and matching readbacks for the eight entries. | A changed staged artifact after the operations makes the postcheck fail. |
| Current GPU 1 process inventory | `supp05_gpu1_process_241.sh` `a048d061e2cd5160b735e7745568c5a90ab42518ba4f25c421fa5df0c1dc2aa3` | The fixed GPU 1 UUID is present, and the thsxw PID set and start ticks can be read consistently across the read-only sample. | An added thsxw compute PID between the two readings refuses a complete snapshot. |
