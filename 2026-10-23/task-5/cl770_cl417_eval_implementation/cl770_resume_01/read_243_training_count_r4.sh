nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(id -u)" = 1000090
exec /usr/bin/timeout 5400s nice -n 19 env CUDA_VISIBLE_DEVICES= /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - "eyJtYW5pZmVzdF9waW5zIjp7InRyYWluLXMwMi1iYXRjaC0wMDAxLWF1dG9ib3QtZnVsbCI6eyJiYXRjaF9pZCI6InRyYWluLXMwMi1iYXRjaC0wMDAxIiwicGF0aCI6Ii9tbnQvZGlzazEvdGhzeHcvdW5pdHJhal9hdjJfdjEvY29kZS90YXNrX0NMNzVfaDVfc2VyaWFsX3Y0L2lucHV0cy9iYXRjaDFfc2NlbmVfbWFuaWZlc3QuanNvbiIsInNoYTI1NiI6ImNkYzg5M2Q4ZDg2MmUwYzAyMjQ5OTNlYTY5MDYwZTlkNzA3ZjE2MjE5MTdlOTBjYjg3OGYxNTI3YmM3NjY1NmQifSwidHJhaW4tczAyLWJhdGNoLTAwMDItYXV0b2JvdC1mdWxsIjp7ImJhdGNoX2lkIjoidHJhaW4tczAyLWJhdGNoLTAwMDIiLCJwYXRoIjoiL21udC9kaXNrMS90aHN4dy91bml0cmFqX2F2Ml92MS9ydW50aW1lL3Rhc2tfRF90cmFpbl9zMDJfY29udGludWF0aW9uX3YwXzI3L3RyYWluLXMwMi1iYXRjaC0wMDAyL3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiOTM0YWVlOWEwNGU3NDNlOWI4Y2M3MWQyNzEyNGMzOGJkMjhmMDAxMDRkZjY2YzY2OTc4MzUzOTI4MTAyN2YzNCJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAwMy1hdXRvYm90LWZ1bGwtcjIiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAwMyIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX3RyYWluX3MwMl9jb250aW51YXRpb25fdjBfMjcvdHJhaW4tczAyLWJhdGNoLTAwMDMvc2NlbmVzL2luZGV4L3NjZW5lX21hbmlmZXN0Lmpzb24iLCJzaGEyNTYiOiJlNjg3NzA0YTc2MjljYTg5YmU1ZjgzNjkzYTlmMWVmYjg0ODc1MjJmMGQwNjIxMTM5YjJhN2NmNmI4YjRiZmYxIn0sInRyYWluLXMwMi1iYXRjaC0wMDA0LWF1dG9ib3QtZnVsbCI6eyJiYXRjaF9pZCI6InRyYWluLXMwMi1iYXRjaC0wMDA0IiwicGF0aCI6Ii9tbnQvZGlzazEvdGhzeHcvdW5pdHJhal9hdjJfdjEvcnVudGltZS90YXNrX0RfdHJhaW5fczAyX2NvbnRpbnVhdGlvbl92MF8yNy90cmFpbi1zMDItYmF0Y2gtMDAwNC9zY2VuZXMvaW5kZXgvc2NlbmVfbWFuaWZlc3QuanNvbiIsInNoYTI1NiI6IjQ5NDU4Y2Y3YjAxYTM4MTAxZTZjMzdkMTc0OWEwMDVjOGI2NjRkNzQ3ZTYxZjYzMDE5M2NlOGNhMjI4ZDhjODYifSwidHJhaW4tczAyLWJhdGNoLTAwMDUtYXV0b2JvdC1mdWxsIjp7ImJhdGNoX2lkIjoidHJhaW4tczAyLWJhdGNoLTAwMDUiLCJwYXRoIjoiL21udC9kaXNrMS90aHN4dy91bml0cmFqX2F2Ml92MS9ydW50aW1lL3Rhc2tfRF90cmFpbl9zMDJfY29udGludWF0aW9uX3YwXzI3L3RyYWluLXMwMi1iYXRjaC0wMDA1L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiMTdlNzE2MGMwZWI2NjEzNDdhN2QyZjZiNTY1YjYyYjgwMjNhNThkODM4ZDhkMjVkMzY5MjQ2NGIyMmRmYWM0MyJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAwNi1hdXRvYm90LWZ1bGwtcjIiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAwNiIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDA2L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiY2VmN2ExMDkxMmVjY2RhN2I5NTgwNTMyYWFlMTdiOTVhNjY0ZDkzMDVjODczNDAyYTBmMjFjZTdmNDQ1MTM2MCJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAwNy1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAwNyIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDA3L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiNzcwYmUxZTU1ZjU2NmJiZmU3MmQ4Njg5ODQ0OGNlMDNmMjIzOWYwMTQxZjViNzJmZGYzMzNkODllMzk0ZTgyMyJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAwOC1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAwOCIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDA4L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiOWY3YzlhYzNiODQxYjM2ZWFmNGE2YWIyNzFlZjVjNmFiMDA4Y2YxNjllMzE2NzJlMGY5YjBkOTc5MjIwMzQ5MyJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAwOS1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAwOSIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDA5L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiZWZmNWNkYTM4YTEwYmJlZDFjNWNmMzM5NTFkYzY1OWIxYmI4YjkyZWRmZWJhZTQxZjQwZTRmZDU5ZTUzMGIwNyJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMC1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxMCIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDEwL3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiNGJmZjRiMjg2MTc4NWYyNjZjYmJlMDNkZDRmNjU5MTRiOWQ0MjRiZTUwZWU4MjkzOTY2ZTBiNjBkNzQ1MTMwMCJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMS1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxMSIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDExL3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiMzQ0Mjk0OTc4Yzg0ZDhlYzkwOTIwMTQwNTVlZGY4N2FhNmIxM2VjMWZmZDc5NzNhN2Q3MWFmOWYzZWUxNGRkNiJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMi1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxMiIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDEyL3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiYjlhNzFiZjZhYWU5YzY0ZDNiMTY0NTk0NWJlMWJmZWEzOGFkZTk4NjAxNDNkZGJiNzliZjJmNzQ2MjZkOTFlZiJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMy1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxMyIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDEzL3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiYTgxZGE0MzZkMDY2MzI3NGUxMjFiNGJmYWRjYjdjYWRlZDNlNjAwYTFjMTM4YjU1ZDU0NjBlNDE3OWM0YmQ2YiJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxNC1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxNCIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE0L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiOTlhY2Y1ZWRjNmUzOTFmNzY0ZDFkNmYxZmVlODAwMjZkYmE5MWQxMzEyYjUyYTg2Yjc3OWJhM2M1M2YyN2JhNiJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxNS1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxNSIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE1L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiYjc3NmExZjRiMjJlMTY1ZDQ2ZmUzOWMwMzkxNTEyYmYxMjlkNDZmZDY0ZjEwMzhmMjA2OGFjZGZkNmEzZDAzMyJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxNi1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxNiIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE2L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiMzM3ZmRiZDcyYzJlOTcyMzZlM2MxZjU2NTk0M2Y3ZmMwODY0NmJlN2NlZTBiYTJjYjMyZDBmYzAxODA0ZDdhYiJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxNy1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxNyIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE3L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiOTYyZWMxODlkN2EzMjQ2NTk3Zjc3MDZiODYyYTM3N2FkZWMwMDY3MzRkYzYwZTEwMzc4MGU4MzMxODI0NmYyMCJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxOC1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxOCIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE4L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiNmY2Mzg0NmRhNDgzMzcxMjY2YTgwYjg5Njk5NTBhNzAwZmRlZTMzZDIzNmE3MzJkMjlmMTQwMTY5ZTUwNTgwMCJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxOS1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxOSIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE5L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiNWFjNGJmNDI2NTdkZDJlMDZmMjFmOGE1MDFhNzljNmRjYzlmNTE1ZTMyZGNhYWViMGE2ZjMyZGI0MTQ5OWRkYSJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAyMC1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAyMCIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDIwL3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiNGQyMjZlYThiOTg3NTkzNWE1MWQwOTA0NGZhNDUzZTg0YTYzMzM5ZDNhMzM4NWEzNjY1ODQ4M2Y5NmI5ZWQxNiJ9fSwicHJldmlvdXMiOnsidHJhaW4tczAyLWJhdGNoLTAwMDktYXV0b2JvdC1mdWxsIjp7ImNhbmRpZGF0ZV93aW5kb3dzIjoxMjU4LCJyb290X2lkIjoidHJhaW4tczAyLWJhdGNoLTAwMDktYXV0b2JvdC1mdWxsIiwic3RhdHVzIjp7IlgiOnsibm9fZWdvX3RhcmdldCI6NjksInF1YWxpZmllZCI6MTU2fSwiWSI6eyJub19lZ29fdGFyZ2V0IjozMjcsInF1YWxpZmllZCI6NzA2fX19LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMC1hdXRvYm90LWZ1bGwiOnsiY2FuZGlkYXRlX3dpbmRvd3MiOjEyODIsInJvb3RfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxMC1hdXRvYm90LWZ1bGwiLCJzdGF0dXMiOnsiWCI6eyJub19lZ29fdGFyZ2V0IjoyMzIsInF1YWxpZmllZCI6NDM1fSwiWSI6eyJub19lZ29fdGFyZ2V0IjoxODcsInF1YWxpZmllZCI6NDI4fX19LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMS1hdXRvYm90LWZ1bGwiOnsiY2FuZGlkYXRlX3dpbmRvd3MiOjE3MDEsInJvb3RfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxMS1hdXRvYm90LWZ1bGwiLCJzdGF0dXMiOnsiWCI6eyJub19lZ29fdGFyZ2V0Ijo0NjEsInF1YWxpZmllZCI6NzU5fSwiWSI6eyJub19lZ29fdGFyZ2V0IjoxNzIsInF1YWxpZmllZCI6MzA5fX19LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMi1hdXRvYm90LWZ1bGwiOnsiY2FuZGlkYXRlX3dpbmRvd3MiOjEzMTQsInJvb3RfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxMi1hdXRvYm90LWZ1bGwiLCJzdGF0dXMiOnsiWCI6eyJub19lZ29fdGFyZ2V0IjoyNjIsInF1YWxpZmllZCI6NTY4fSwiWSI6eyJub19lZ29fdGFyZ2V0IjoxMzQsInF1YWxpZmllZCI6MzUwfX19LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMy1hdXRvYm90LWZ1bGwiOnsiY2FuZGlkYXRlX3dpbmRvd3MiOjEzODIsInJvb3RfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxMy1hdXRvYm90LWZ1bGwiLCJzdGF0dXMiOnsiWCI6eyJub19lZ29fdGFyZ2V0IjozMjAsInF1YWxpZmllZCI6NzEzfSwiWSI6eyJub19lZ29fdGFyZ2V0IjoxMDksInF1YWxpZmllZCI6MjQwfX19LCJ0cmFpbi1zMDItYmF0Y2gtMDAxNC1hdXRvYm90LWZ1bGwiOnsiY2FuZGlkYXRlX3dpbmRvd3MiOjEyMDUsInJvb3RfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxNC1hdXRvYm90LWZ1bGwiLCJzdGF0dXMiOnsiWCI6eyJub19lZ29fdGFyZ2V0IjozMTYsInF1YWxpZmllZCI6NzA5fSwiWSI6eyJub19lZ29fdGFyZ2V0Ijo3MiwicXVhbGlmaWVkIjoxMDh9fX0sInRyYWluLXMwMi1iYXRjaC0wMDE1LWF1dG9ib3QtZnVsbCI6eyJjYW5kaWRhdGVfd2luZG93cyI6MTI0OSwicm9vdF9pZCI6InRyYWluLXMwMi1iYXRjaC0wMDE1LWF1dG9ib3QtZnVsbCIsInN0YXR1cyI6eyJYIjp7Im5vX2Vnb190YXJnZXQiOjM2OSwicXVhbGlmaWVkIjo3MzJ9LCJZIjp7Im5vX2Vnb190YXJnZXQiOjU0LCJxdWFsaWZpZWQiOjk0fX19LCJ0cmFpbi1zMDItYmF0Y2gtMDAxNy1hdXRvYm90LWZ1bGwiOnsiY2FuZGlkYXRlX3dpbmRvd3MiOjE0MjcsInJvb3RfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxNy1hdXRvYm90LWZ1bGwiLCJzdGF0dXMiOnsiWCI6eyJub19lZ29fdGFyZ2V0IjozMjcsInF1YWxpZmllZCI6NjAwfSwiWSI6eyJub19lZ29fdGFyZ2V0IjoxNTAsInF1YWxpZmllZCI6MzUwfX19LCJ0cmFpbi1zMDItYmF0Y2gtMDAxOC1hdXRvYm90LWZ1bGwiOnsiY2FuZGlkYXRlX3dpbmRvd3MiOjEwNzMsInJvb3RfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxOC1hdXRvYm90LWZ1bGwiLCJzdGF0dXMiOnsiWCI6eyJub19lZ29fdGFyZ2V0IjoyMTUsInF1YWxpZmllZCI6MzU4fSwiWSI6eyJub19lZ29fdGFyZ2V0IjoxODIsInF1YWxpZmllZCI6MzE4fX19LCJ0cmFpbi1zMDItYmF0Y2gtMDAxOS1hdXRvYm90LWZ1bGwiOnsiY2FuZGlkYXRlX3dpbmRvd3MiOjEzNjcsInJvb3RfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxOS1hdXRvYm90LWZ1bGwiLCJzdGF0dXMiOnsiWCI6eyJub19lZ29fdGFyZ2V0IjoyNTgsInF1YWxpZmllZCI6NTA1fSwiWSI6eyJub19lZ29fdGFyZ2V0IjoyMDcsInF1YWxpZmllZCI6Mzk3fX19LCJ0cmFpbi1zMDItYmF0Y2gtMDAyMC1hdXRvYm90LWZ1bGwiOnsiY2FuZGlkYXRlX3dpbmRvd3MiOjg1OCwicm9vdF9pZCI6InRyYWluLXMwMi1iYXRjaC0wMDIwLWF1dG9ib3QtZnVsbCIsInN0YXR1cyI6eyJYIjp7Im5vX2Vnb190YXJnZXQiOjE2NiwicXVhbGlmaWVkIjoyOTZ9LCJZIjp7Im5vX2Vnb190YXJnZXQiOjEyOSwicXVhbGlmaWVkIjoyNjd9fX19LCJyZW1vdmVkIjp7IlgiOlsiMjAyMS4wNi4wNy4xMi40Mi4xMV92ZWgtMzgiLCIyMDIxLjA2LjA3LjE3LjQ4LjAyX3ZlaC0zOCIsIjIwMjEuMDYuMDcuMTguMjkuMDNfdmVoLTE2IiwiMjAyMS4wNi4wNy4xOC41My4yNl92ZWgtMjYiLCIyMDIxLjA2LjA3LjE5LjI5LjU5X3ZlaC0zOCIsIjIwMjEuMDYuMDguMTIuMTAuMjJfdmVoLTM4IiwiMjAyMS4wNi4wOC4xMi4xMS4zM192ZWgtMTYiLCIyMDIxLjA2LjA4LjEyLjU0LjU0X3ZlaC0yNiIsIjIwMjEuMDYuMDguMTMuMjMuMzBfdmVoLTE2IiwiMjAyMS4wNi4wOC4xNC4zNS4yNF92ZWgtMjYiLCIyMDIxLjA2LjA4LjE0LjM2LjQ5X3ZlaC0zOCIsIjIwMjEuMDYuMDguMTYuMzEuMzNfdmVoLTM4IiwiMjAyMS4wNi4wOC4xNy4yOS41NF92ZWgtMTYiLCIyMDIxLjA2LjA4LjE3LjM2LjUwX3ZlaC0yNiIsIjIwMjEuMDYuMDguMTguMTguMzBfdmVoLTM4IiwiMjAyMS4wNi4wOC4xOC41OS40OF92ZWgtMTIiLCIyMDIxLjA2LjA4LjE5LjE2LjIzX3ZlaC0yNiIsIjIwMjEuMDYuMDkuMTEuNTQuMTVfdmVoLTEyIiwiMjAyMS4wNi4wOS4xMi4yNy4xM192ZWgtMzgiLCIyMDIxLjA2LjA5LjEyLjM5LjUxX3ZlaC0yNiIsIjIwMjEuMDYuMDkuMTQuMDMuMTdfdmVoLTEyIiwiMjAyMS4wNi4wOS4xNC4xNS4zMl92ZWgtMzgiLCIyMDIxLjA2LjA5LjE0LjUwLjM2X3ZlaC0yNiIsIjIwMjEuMDYuMDkuMTcuMjMuMThfdmVoLTM4IiwiMjAyMS4wNi4wOS4xNy4zNy4wOV92ZWgtMTIiLCIyMDIxLjA2LjA5LjE4LjE5LjAwX3ZlaC0yNiIsIjIwMjEuMDYuMDkuMTkuNDAuMjZfdmVoLTEyIiwiMjAyMS4wNi4wOS4yMC4xMy4zMV92ZWgtMjYiLCIyMDIxLjA2LjE0LjExLjQ0LjU2X3ZlaC0zNSIsIjIwMjEuMDYuMTQuMTMuMjcuNDJfdmVoLTM1IiwiMjAyMS4wNi4xNC4xMy4yOC40MV92ZWgtMTIiLCIyMDIxLjA2LjE0LjE0LjAzLjQ1X3ZlaC0zOCIsIjIwMjEuMDYuMTQuMTYuMzIuMDlfdmVoLTM1IiwiMjAyMS4wNi4xNC4xNi40OC4wMl92ZWgtMTIiLCIyMDIxLjA2LjE0LjE3LjI2LjI2X3ZlaC0zOCIsIjIwMjEuMDYuMTQuMTguMzMuNDFfdmVoLTM1IiwiMjAyMS4wNi4xNC4xOC40Mi40NV92ZWgtMTIiLCIyMDIxLjA2LjE0LjE5LjIyLjExX3ZlaC0zOCIsIjIwMjEuMDYuMjMuMTQuNTQuMzJfdmVoLTE2IiwiMjAyMS4wNi4yMy4xNS41Ni4xMl92ZWgtMTYiLCIyMDIxLjA2LjIzLjE3LjMxLjM2X3ZlaC0xNiIsIjIwMjEuMDYuMjMuMjAuNDMuMzFfdmVoLTE2IiwiMjAyMS4wNi4yMy4yMi4wNS40OF92ZWgtMTYiLCIyMDIxLjA2LjI4LjEzLjUzLjI2X3ZlaC0yNiIsIjIwMjEuMDYuMjguMTMuNTkuMzJfdmVoLTM4IiwiMjAyMS4wNi4yOC4xNC41MS4yOF92ZWgtMjYiLCIyMDIxLjA2LjI4LjE1LjAyLjAyX3ZlaC0zOCIsIjIwMjEuMDYuMjguMTYuMjkuMTFfdmVoLTM4IiwiMjAyMS4wNi4yOC4xNi41Ny41OV92ZWgtMjYiLCIyMDIxLjA2LjI4LjIwLjI0LjQzX3ZlaC0zOCIsIjIwMjEuMDYuMjguMjAuNDcuMTNfdmVoLTI2IiwiMjAyMS4wNy4wOS4xNS41My4yOF92ZWgtMzgiLCIyMDIxLjA3LjA5LjE3LjQ4LjI2X3ZlaC0zOCIsIjIwMjEuMDcuMDkuMjAuNTkuMTJfdmVoLTM4IiwiMjAyMS4wNy4xNi4wMC4yNC4xNF92ZWgtMzgiLCIyMDIxLjA3LjE2LjAwLjUxLjA1X3ZlaC0xNyIsIjIwMjEuMDcuMTYuMDIuNTMuNDBfdmVoLTE3IiwiMjAyMS4wNy4xNi4xNi4wMS4zMF92ZWgtMzgiLCIyMDIxLjA3LjE2LjE4LjA2LjIxX3ZlaC0zOCIsIjIwMjEuMDcuMTYuMjIuNDAuMjNfdmVoLTM4IiwiMjAyMS4wNy4yNC4wMC41OC4wMl92ZWgtMTIiLCIyMDIxLjA3LjI0LjE2LjQxLjEwX3ZlaC0xMiIsIjIwMjEuMDcuMjQuMTYuNDguNTFfdmVoLTE3IiwiMjAyMS4wNy4yNC4xNi41MS4xM192ZWgtMjYiLCIyMDIxLjA3LjI0LjE5LjI0LjE1X3ZlaC0yNiIsIjIwMjEuMDcuMjQuMjAuMzcuNDVfdmVoLTE3IiwiMjAyMS4wNy4yNC4yMi40NS4zMF92ZWgtMjYiLCIyMDIxLjA3LjI0LjIzLjUwLjE2X3ZlaC0xNyIsIjIwMjEuMDcuMjQuMjMuNTkuNTJfdmVoLTEyIl0sIlkiOlsiMjAyMS4wNS4xMi4xOS4zNi4xMl92ZWgtMzUiLCIyMDIxLjA1LjEyLjIyLjAwLjM4X3ZlaC0zNSIsIjIwMjEuMDUuMTIuMjIuMjguMzVfdmVoLTM1IiwiMjAyMS4wNS4xMi4yMy4zNi40NF92ZWgtMzUiLCIyMDIxLjA1LjE0LjE2LjI3LjE3X3ZlaC0zNSIsIjIwMjEuMDUuMTQuMTYuNDQuNDJfdmVoLTM1IiwiMjAyMS4wNS4xNC4xOC4xNS4xOV92ZWgtMzUiLCIyMDIxLjA1LjIwLjE2LjUyLjA3X3ZlaC0zNSIsIjIwMjEuMDUuMjAuMTkuMDguMzBfdmVoLTM1IiwiMjAyMS4wNS4yMS4xMi40Mi4wNF92ZWgtMzUiLCIyMDIxLjA1LjIxLjE0LjM4LjEwX3ZlaC0zNSIsIjIwMjEuMDUuMjEuMTcuNDcuMzVfdmVoLTM1IiwiMjAyMS4wNS4yNC4xMi4yMi4xM192ZWgtNDciLCIyMDIxLjA1LjI0LjE0LjI1LjAyX3ZlaC00NyIsIjIwMjEuMDUuMjQuMTYuMDIuNDdfdmVoLTM1IiwiMjAyMS4wNS4yNC4xNy41Ny4xMV92ZWgtMzUiLCIyMDIxLjA1LjI1LjE0LjE2LjEwX3ZlaC0zNSIsIjIwMjEuMDUuMjUuMTcuNTQuNDFfdmVoLTM1IiwiMjAyMS4wNS4yNS4yMC4wMi4yOF92ZWgtMzUiLCIyMDIxLjA1LjI2LjEyLjI5LjUwX3ZlaC0zNSIsIjIwMjEuMDUuMjYuMTIuMzguMTVfdmVoLTQ3IiwiMjAyMS4wNS4yNi4xNC4yMC41OF92ZWgtMzUiLCIyMDIxLjA1LjI2LjE0LjI2LjI5X3ZlaC00NyIsIjIwMjEuMDUuMjYuMTcuMzguNDhfdmVoLTQ3IiwiMjAyMS4wNS4yNi4xNy41Ni4xNV92ZWgtMzUiLCIyMDIxLjA1LjI2LjE5LjMwLjE5X3ZlaC00NyIsIjIwMjEuMDYuMDMuMTIuMDIuMDZfdmVoLTM1IiwiMjAyMS4wNi4wMy4xMy41NS4xN192ZWgtMzUiLCIyMDIxLjA2LjAzLjE3LjA2LjU4X3ZlaC0zNSIsIjIwMjEuMDYuMDMuMTguNDcuMzlfdmVoLTM1IiwiMjAyMS4wNi4wNy4xMS41OS41Ml92ZWgtMzUiLCIyMDIxLjA2LjA3LjEyLjAxLjEzX3ZlaC00NyIsIjIwMjEuMDYuMDcuMTIuNTQuMDBfdmVoLTM1IiwiMjAyMS4wNi4wNy4xMy40Mi4yN192ZWgtNDciLCIyMDIxLjA2LjA3LjEzLjUzLjU3X3ZlaC0zNSIsIjIwMjEuMDYuMDcuMTcuNDYuNDlfdmVoLTM1IiwiMjAyMS4wNi4wNy4xNy40OS4wNF92ZWgtNDciLCIyMDIxLjA2LjA3LjE5LjQzLjAwX3ZlaC0zNSIsIjIwMjEuMDYuMDcuMTkuNTEuNTJfdmVoLTQ3IiwiMjAyMS4wNi4wOC4xMi4wMC4xOV92ZWgtMzUiLCIyMDIxLjA2LjA4LjEzLjE0LjQ5X3ZlaC00NyIsIjIwMjEuMDYuMDguMTQuMTQuNTFfdmVoLTM1IiwiMjAyMS4wNi4wOC4xNC41Ny4wN192ZWgtNDciLCIyMDIxLjA2LjA4LjE3LjI1LjAzX3ZlaC0zNSIsIjIwMjEuMDYuMDguMTguMTkuMThfdmVoLTQ3IiwiMjAyMS4wNi4wOS4xMi4wNi4zNV92ZWgtMzUiLCIyMDIxLjA2LjA5LjEyLjUxLjMxX3ZlaC0zNSIsIjIwMjEuMDYuMDkuMTQuNTguNTVfdmVoLTM1IiwiMjAyMS4wNi4wOS4xOC4yMy40M192ZWgtMzUiLCIyMDIxLjA2LjA5LjIwLjI2LjExX3ZlaC0zNSIsIjIwMjEuMDYuMTQuMTEuNDQuNTZfdmVoLTM1IiwiMjAyMS4wNi4xNC4xMy4yNy40Ml92ZWgtMzUiLCIyMDIxLjA2LjE0LjE2LjMyLjA5X3ZlaC0zNSIsIjIwMjEuMDYuMTQuMTguMzMuNDFfdmVoLTM1IiwiMjAyMS4wNi4yMy4xNC41OC4xM192ZWgtMzUiLCIyMDIxLjA2LjIzLjE2LjU0LjE5X3ZlaC0zNSIsIjIwMjEuMDYuMjMuMjAuMDAuMzVfdmVoLTM1IiwiMjAyMS4wNi4yMy4yMS41Ni4yOV92ZWgtMzUiLCIyMDIxLjA2LjI4LjEzLjUzLjI2X3ZlaC0yNiIsIjIwMjEuMDYuMjguMTMuNTkuMzJfdmVoLTM4IiwiMjAyMS4wNi4yOC4xNC41MS4yOF92ZWgtMjYiLCIyMDIxLjA2LjI4LjE1LjAyLjAyX3ZlaC0zOCIsIjIwMjEuMDYuMjguMTYuMjkuMTFfdmVoLTM4IiwiMjAyMS4wNi4yOC4xNi41Ny41OV92ZWgtMjYiLCIyMDIxLjA2LjI4LjIwLjI0LjQzX3ZlaC0zOCIsIjIwMjEuMDYuMjguMjAuNDcuMTNfdmVoLTI2IiwiMjAyMS4wNy4wOS4wMi40Mi41MF92ZWgtMzUiLCIyMDIxLjA3LjA5LjE3LjA2LjM3X3ZlaC0zNSIsIjIwMjEuMDcuMDkuMjAuMjYuMDZfdmVoLTM1IiwiMjAyMS4wNy4xNi4xNi4wOC4zNV92ZWgtMzUiLCIyMDIxLjA3LjE2LjE4LjE5LjIyX3ZlaC0zNSIsIjIwMjEuMDcuMTYuMjAuNDUuMjlfdmVoLTM1IiwiMjAyMS4wNy4yNC4wMC4zNi41OV92ZWgtNDciLCIyMDIxLjA3LjI0LjAzLjAxLjM5X3ZlaC00NyIsIjIwMjEuMDcuMjQuMTUuNTQuMjBfdmVoLTQ3IiwiMjAyMS4wNy4yNC4xNi4wNy4wM192ZWgtMzUiLCIyMDIxLjA3LjI0LjE4LjA2LjM1X3ZlaC0zNSIsIjIwMjEuMDcuMjQuMjAuMDIuMjNfdmVoLTQ3IiwiMjAyMS4wNy4yNC4yMC41OC4wMF92ZWgtMzUiLCIyMDIxLjA3LjI0LjIyLjUyLjE2X3ZlaC0zNSIsIjIwMjEuMDcuMjQuMjIuNTMuMjFfdmVoLTQ3Il19fQ==" <<'TRAIN_COUNT'
"""Count registered train-only ego windows on 243. No model/cache/ledger output."""
import base64
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
from datetime import datetime, timedelta, timezone
import gzip
import hashlib
import io
import json
from pathlib import Path
import pickle
import sys

import numpy as np


BASE = Path("/mnt/disk1/thsxw/unitraj_av2_v1")
TRAIN_H5 = BASE / "data/h5_trainorder"
ENROLL = (12, 16, 17, 26, 38), (35, 47)
ALLOWED_NUMPY = {"ndarray", "dtype", "_reconstruct", "scalar", "_frombuffer"}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def read_pinned(path, expected, parent):
    require(path.is_absolute() and parent in path.parents and path.resolve(strict=True) == path,
            "unbound training path")
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == expected, "training source digest differs")
    return raw


class Reader(pickle.Unpickler):
    def find_class(self, module, name):
        if module == "builtins" and name in {"list", "dict", "tuple", "str", "float", "int", "bool", "bytes", "set",
                                              "frozenset", "complex"}:
            return super().find_class(module, name)
        if module == "collections" and name in {"defaultdict", "OrderedDict"}:
            return super().find_class(module, name)
        if module in {"numpy", "numpy.core.multiarray", "numpy._core.multiarray", "numpy.core.numeric",
                      "numpy._core.numeric"} and name in ALLOWED_NUMPY:
            return super().find_class(module, name)
        raise ValueError(f"unexpected training pickle class {module}.{name}")


def decode(raw):
    return Reader(io.BytesIO(raw)).load()


def text_scalar(dataset):
    value = np.asarray(dataset[()]).reshape(())
    scalar = value.item()
    return scalar.decode("utf-8") if isinstance(scalar, bytes) else str(scalar)


def valid_window(scene, ego_masks, anchor):
    sdc = str(scene["metadata"]["sdc_id"])
    track = scene["tracks"][sdc]
    state_valid = np.asarray(track["state"]["valid"]).reshape(-1)
    timestamps = np.asarray(scene["metadata"]["ts"], dtype=np.float64).reshape(-1)
    if len(state_valid) < 51 or len(timestamps) < 51 or not np.isfinite(timestamps[:51]).all():
        return "short_or_nonfinite"
    values = np.rint((timestamps[:51] - timestamps[20]) * 1e6)
    require(np.max(np.abs(values)) < 1e9, "unregistered timestamp units")
    stamps = values.astype(np.int64) + anchor
    if stamps[20] != anchor or not (np.diff(stamps) > 0).all():
        return "anchor_times"
    past, future = ego_masks
    if past.shape != (21,) or future.ndim != 1 or len(future) < 30:
        return "mask_shape"
    if not np.array_equal(past.astype(bool), state_valid[:21].astype(bool)) or not np.array_equal(
            future[:30].astype(bool), state_valid[21:51].astype(bool)):
        return "mask_disagrees"
    if not state_valid[:21].all():
        return "invalid_history"
    if not state_valid[21:51].all():
        return "invalid_future"
    return "qualified"


def train_root(root):
    path = Path(root["h5_dir"]) / "0.h5"
    require(path.parent.parent == TRAIN_H5 and path.parent.name == root["root_id"]
            and path.resolve(strict=True) == path and root["acceptance_state"] == "COMMITTED",
            "training H5 root is outside the formal training set")
    return path


def selected_roots(inputs):
    digest = "384d90ef237ee84729d2ea2f7c5faf86c9f1e8ebf4cbd5774e6e93cd7f8e5363"
    job = json.loads(read_pinned(BASE / "code/task_CL107_formal_v3/job_payload.json", digest, BASE))
    frozen = json.loads(read_pinned(BASE / "code/task_CL107_formal_v3/frozen/frozen_roots.json",
                                    "8eeb9cdb413f206086e7b5a681dd414cc342c02ffc466cc01e44a1aab8beb668", BASE))
    job_roots = job["roots"]
    if isinstance(job_roots, dict):
        job_roots = job_roots.values()
    by_id = {root["root_id"]: root for root in job_roots}
    enrolled = {root["root_id"]: root for root in frozen["roots"]}
    require(by_id.keys() == enrolled.keys() == inputs.keys(), "formal root set differs")
    for root_id, root in by_id.items():
        require(root["artifact_sha256"] == enrolled[root_id]["artifact_sha256"]
                and root["file_list_sha256"] == enrolled[root_id]["file_list_sha256"],
                "formal training H5 or index identity changed")
    return by_id


def count_root(root_id, root, items, pin, prior=None):
    import h5py

    manifest = json.loads(read_pinned(Path(pin["path"]), pin["sha256"], BASE))
    batch = pin["batch_id"]
    require(manifest["batch_id"] == batch and batch.startswith("train-"), "training batch identity differs")
    ids = {}
    for row in manifest["scenes"]:
        key = (str(row["scenario_id"]), row["recording_id"])
        require(key not in ids or ids[key] == row, "conflicting training scene identity")
        ids[key] = row
    by_record = defaultdict(list)
    for group, scenario, recording, day, block in items:
        by_record[scenario, recording, day, block].append(group)
    require(len({group for group, *_ in items}) == len(items), "duplicate training provenance group")
    if prior is not None:
        require(prior["candidate_windows"] == len(by_record), "saved completed root coverage changed")
        for block in ("X", "Y"):
            require(sum(prior["status"].get(block, {}).values()) == sum(key[-1] == block for key in by_record),
                    "saved completed root block coverage changed")
    status, eligible = defaultdict(Counter), defaultdict(dict)
    found_recordings = set()
    with h5py.File(train_root(root), "r") as h5:
        for (scenario, recording, day, block), groups in by_record.items():
            if prior is not None and (recording in found_recordings or not prior["status"].get(block, {}).get("qualified", 0)):
                continue
            entry = ids[scenario, recording]
            path = Path(entry["path"])
            relative = path.relative_to(BASE)
            require(relative.parts[0] in {"data", "runtime"} and batch in relative.parts
                    and path.parent.name == "scenarios" and path.name == f"sd_nuplan_v1.1_{scenario}.pkl",
                    "scene not in the pinned training batch")
            scene = decode(read_pinned(path, entry["sha256"], BASE))
            ego = str(scene["metadata"]["sdc_id"])
            center_rows = [h5[group] for group in groups if text_scalar(h5[group]["center_objects_id"]) == ego]
            if not center_rows:
                status[block]["no_ego_target"] += 1
                continue
            require(len(center_rows) == 1, "multiple enrolled ego targets for a single training anchor")
            group = center_rows[0]
            require(text_scalar(group["scenario_id"]) == scenario, "training H5 scenario binding differs")
            target = int(text_scalar(group["track_index_to_predict"]))
            masks = group["obj_trajs_mask"]
            require(0 <= target < masks.shape[0] and masks.ndim == 2, "ego index outside training H5 history")
            anchor = int(entry["actual_anchor_timestamp_us"])
            outcome = valid_window(scene, (np.asarray(masks[target]), np.asarray(group["center_gt_trajs_mask"][()])), anchor)
            status[block][outcome] += 1
            if outcome == "qualified":
                key = (recording, anchor)
                require(key not in eligible[block], "duplicate eligible training anchor in one root")
                eligible[block][key] = day
                found_recordings.add(recording)
    if prior is not None:
        for block in ("X", "Y"):
            prior_status = Counter(prior["status"].get(block, {}))
            require(len(eligible[block]) <= prior_status["qualified"] and
                    bool(eligible[block]) == bool(prior_status["qualified"]), "saved root has inconsistent eligibility witnesses")
            status[block] = prior_status
    return root_id, len(by_record), status, eligible


def main(plan):
    manifest_pins = plan["manifest_pins"]
    roots = selected_roots(manifest_pins)
    previous = plan.get("previous", {})
    removed = {block: set(recs) for block, recs in plan["removed"].items()}
    index_sha = "ae1376b9022b8fb16c5f88a0a1a6e1bc9bef09f926b114e8478128ac379a26f1"
    parent = Path("/mnt/disk1/thsxw/cl417_exposure/p1")
    index = read_pinned(parent / "SAMPLE_PROVENANCE_INDEX.tsv.gz", index_sha, parent)
    scope = defaultdict(list)
    all_rows = 0
    candidate_recs = defaultdict(set)
    candidate_days = defaultdict(set)
    shared_days = defaultdict(set)
    recording_roots = {}
    numbers = {"X": set(ENROLL[0]), "Y": set(ENROLL[1])}
    for row in csv.reader(io.StringIO(gzip.decompress(index).decode("utf-8")), delimiter="\t"):
        root, group, scenario, recording, day = row
        all_rows += 1
        vehicle = int(recording.rsplit("_veh-", 1)[1])
        for block, other in (("X", "Y"), ("Y", "X")):
            if vehicle not in numbers[block]:
                continue
            require(recording in removed[block], "registered block recording retained in own exclusion arm")
            if recording in removed[other]:
                shared_days[block].add(day)
                continue
            require(recording not in recording_roots or recording_roots[recording] == root,
                    "recording split between enrolled roots")
            recording_roots[recording] = root
            scope[root].append((group, scenario, recording, day, block))
            candidate_recs[block].add(recording)
            candidate_days[block].add(day)
    require(all_rows == 705832 and set(previous) <= set(scope) <= set(roots), "formal training index completeness")
    print("TRAIN_PLAN " + json.dumps({"registered_candidate_roots": len(scope), "reusing_completed_roots": len(previous),
                                    "need_full_root_count": len(scope) - len(previous)}, sort_keys=True), flush=True)
    status = defaultdict(Counter)
    recs, days, windows = defaultdict(set), defaultdict(set), defaultdict(set)
    failed = []
    with ThreadPoolExecutor(max_workers=1) as pool:
        ordered = sorted(scope.items(), key=lambda item: (item[0] not in previous, len(item[1])))
        jobs = {pool.submit(count_root, root_id, roots[root_id], items, manifest_pins[root_id], previous.get(root_id)): root_id
                for root_id, items in ordered}
        for job in as_completed(jobs):
            try:
                root_id, root_windows, root_status, root_eligible = job.result()
            except (KeyError, ValueError, OSError) as error:
                failed.append(jobs[job])
                print("TRAIN_ROOT_FAILED", jobs[job], type(error).__name__, str(error), flush=True)
                continue
            for block in ("X", "Y"):
                status[block].update(root_status[block])
                for key, day in root_eligible[block].items():
                    require(key not in windows[block], "duplicate eligible training anchor")
                    windows[block].add(key)
                    recs[block].add(key[0])
                    days[block].add(day)
            print("TRAIN_ROOT_DONE " + json.dumps({"root_id": root_id, "candidate_windows": root_windows,
                  "source": "bound_prior_counts_with_fresh_recording_witnesses" if root_id in previous else "live_full",
                  "eligible_recordings": {block: len({rec for rec, _ in root_eligible[block]}) for block in ("X", "Y")},
                  "eligible_day_hashes": {block: sorted({hashlib.sha256(day.encode()).hexdigest()
                                                        for day in root_eligible[block].values()}) for block in ("X", "Y")},
                  "status": root_status}, sort_keys=True), flush=True)
    require(not failed, "one or more training roots failed")
    for block in ("X", "Y"):
        count = status[block]["qualified"]
        scale = count / 2915
        result = {"block": block, "eligible_vehicle_days": len(days[block]), "eligible_recordings": len(recs[block]),
                  "eligible_windows": count, "candidate_days": len(candidate_days[block]),
                  "candidate_recordings": len(candidate_recs[block]), "days_excluded_by_other_arm": len(shared_days[block]),
                  "statuses": status[block], "estimated_actions_per_arm": round(scale * 1688922),
                  "dual_arm_estimated_disk_bytes": round(2 * scale * 12452154388),
                  "dual_arm_estimated_gpu_minutes_historical": round(2 * scale * (35 + 47 / 60), 2)}
        print("C_COVERAGE " + json.dumps(result, sort_keys=True), flush=True)
    print("RESULT COUNT_ONLY_PASS", datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"), flush=True)


if __name__ == "__main__":
    main(json.loads(base64.b64decode(sys.argv[1], validate=True)))
TRAIN_COUNT
