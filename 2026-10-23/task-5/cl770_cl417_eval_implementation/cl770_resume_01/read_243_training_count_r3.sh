nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(id -u)" = 1000090
exec /usr/bin/timeout 5400s nice -n 19 env CUDA_VISIBLE_DEVICES= /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - "eyJtYW5pZmVzdF9waW5zIjp7InRyYWluLXMwMi1iYXRjaC0wMDAxLWF1dG9ib3QtZnVsbCI6eyJiYXRjaF9pZCI6InRyYWluLXMwMi1iYXRjaC0wMDAxIiwicGF0aCI6Ii9tbnQvZGlzazEvdGhzeHcvdW5pdHJhal9hdjJfdjEvY29kZS90YXNrX0NMNzVfaDVfc2VyaWFsX3Y0L2lucHV0cy9iYXRjaDFfc2NlbmVfbWFuaWZlc3QuanNvbiIsInNoYTI1NiI6ImNkYzg5M2Q4ZDg2MmUwYzAyMjQ5OTNlYTY5MDYwZTlkNzA3ZjE2MjE5MTdlOTBjYjg3OGYxNTI3YmM3NjY1NmQifSwidHJhaW4tczAyLWJhdGNoLTAwMDItYXV0b2JvdC1mdWxsIjp7ImJhdGNoX2lkIjoidHJhaW4tczAyLWJhdGNoLTAwMDIiLCJwYXRoIjoiL21udC9kaXNrMS90aHN4dy91bml0cmFqX2F2Ml92MS9ydW50aW1lL3Rhc2tfRF90cmFpbl9zMDJfY29udGludWF0aW9uX3YwXzI3L3RyYWluLXMwMi1iYXRjaC0wMDAyL3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiOTM0YWVlOWEwNGU3NDNlOWI4Y2M3MWQyNzEyNGMzOGJkMjhmMDAxMDRkZjY2YzY2OTc4MzUzOTI4MTAyN2YzNCJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAwMy1hdXRvYm90LWZ1bGwtcjIiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAwMyIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX3RyYWluX3MwMl9jb250aW51YXRpb25fdjBfMjcvdHJhaW4tczAyLWJhdGNoLTAwMDMvc2NlbmVzL2luZGV4L3NjZW5lX21hbmlmZXN0Lmpzb24iLCJzaGEyNTYiOiJlNjg3NzA0YTc2MjljYTg5YmU1ZjgzNjkzYTlmMWVmYjg0ODc1MjJmMGQwNjIxMTM5YjJhN2NmNmI4YjRiZmYxIn0sInRyYWluLXMwMi1iYXRjaC0wMDA0LWF1dG9ib3QtZnVsbCI6eyJiYXRjaF9pZCI6InRyYWluLXMwMi1iYXRjaC0wMDA0IiwicGF0aCI6Ii9tbnQvZGlzazEvdGhzeHcvdW5pdHJhal9hdjJfdjEvcnVudGltZS90YXNrX0RfdHJhaW5fczAyX2NvbnRpbnVhdGlvbl92MF8yNy90cmFpbi1zMDItYmF0Y2gtMDAwNC9zY2VuZXMvaW5kZXgvc2NlbmVfbWFuaWZlc3QuanNvbiIsInNoYTI1NiI6IjQ5NDU4Y2Y3YjAxYTM4MTAxZTZjMzdkMTc0OWEwMDVjOGI2NjRkNzQ3ZTYxZjYzMDE5M2NlOGNhMjI4ZDhjODYifSwidHJhaW4tczAyLWJhdGNoLTAwMDUtYXV0b2JvdC1mdWxsIjp7ImJhdGNoX2lkIjoidHJhaW4tczAyLWJhdGNoLTAwMDUiLCJwYXRoIjoiL21udC9kaXNrMS90aHN4dy91bml0cmFqX2F2Ml92MS9ydW50aW1lL3Rhc2tfRF90cmFpbl9zMDJfY29udGludWF0aW9uX3YwXzI3L3RyYWluLXMwMi1iYXRjaC0wMDA1L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiMTdlNzE2MGMwZWI2NjEzNDdhN2QyZjZiNTY1YjYyYjgwMjNhNThkODM4ZDhkMjVkMzY5MjQ2NGIyMmRmYWM0MyJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAwNi1hdXRvYm90LWZ1bGwtcjIiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAwNiIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDA2L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiY2VmN2ExMDkxMmVjY2RhN2I5NTgwNTMyYWFlMTdiOTVhNjY0ZDkzMDVjODczNDAyYTBmMjFjZTdmNDQ1MTM2MCJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAwNy1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAwNyIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDA3L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiNzcwYmUxZTU1ZjU2NmJiZmU3MmQ4Njg5ODQ0OGNlMDNmMjIzOWYwMTQxZjViNzJmZGYzMzNkODllMzk0ZTgyMyJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAwOC1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAwOCIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDA4L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiOWY3YzlhYzNiODQxYjM2ZWFmNGE2YWIyNzFlZjVjNmFiMDA4Y2YxNjllMzE2NzJlMGY5YjBkOTc5MjIwMzQ5MyJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAwOS1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAwOSIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDA5L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiZWZmNWNkYTM4YTEwYmJlZDFjNWNmMzM5NTFkYzY1OWIxYmI4YjkyZWRmZWJhZTQxZjQwZTRmZDU5ZTUzMGIwNyJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMC1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxMCIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDEwL3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiNGJmZjRiMjg2MTc4NWYyNjZjYmJlMDNkZDRmNjU5MTRiOWQ0MjRiZTUwZWU4MjkzOTY2ZTBiNjBkNzQ1MTMwMCJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMS1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxMSIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDExL3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiMzQ0Mjk0OTc4Yzg0ZDhlYzkwOTIwMTQwNTVlZGY4N2FhNmIxM2VjMWZmZDc5NzNhN2Q3MWFmOWYzZWUxNGRkNiJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMi1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxMiIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDEyL3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiYjlhNzFiZjZhYWU5YzY0ZDNiMTY0NTk0NWJlMWJmZWEzOGFkZTk4NjAxNDNkZGJiNzliZjJmNzQ2MjZkOTFlZiJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMy1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxMyIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDEzL3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiYTgxZGE0MzZkMDY2MzI3NGUxMjFiNGJmYWRjYjdjYWRlZDNlNjAwYTFjMTM4YjU1ZDU0NjBlNDE3OWM0YmQ2YiJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxNC1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxNCIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE0L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiOTlhY2Y1ZWRjNmUzOTFmNzY0ZDFkNmYxZmVlODAwMjZkYmE5MWQxMzEyYjUyYTg2Yjc3OWJhM2M1M2YyN2JhNiJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxNS1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxNSIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE1L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiYjc3NmExZjRiMjJlMTY1ZDQ2ZmUzOWMwMzkxNTEyYmYxMjlkNDZmZDY0ZjEwMzhmMjA2OGFjZGZkNmEzZDAzMyJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxNi1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxNiIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE2L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiMzM3ZmRiZDcyYzJlOTcyMzZlM2MxZjU2NTk0M2Y3ZmMwODY0NmJlN2NlZTBiYTJjYjMyZDBmYzAxODA0ZDdhYiJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxNy1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxNyIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE3L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiOTYyZWMxODlkN2EzMjQ2NTk3Zjc3MDZiODYyYTM3N2FkZWMwMDY3MzRkYzYwZTEwMzc4MGU4MzMxODI0NmYyMCJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxOC1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxOCIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE4L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiNmY2Mzg0NmRhNDgzMzcxMjY2YTgwYjg5Njk5NTBhNzAwZmRlZTMzZDIzNmE3MzJkMjlmMTQwMTY5ZTUwNTgwMCJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxOS1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAxOSIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE5L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiNWFjNGJmNDI2NTdkZDJlMDZmMjFmOGE1MDFhNzljNmRjYzlmNTE1ZTMyZGNhYWViMGE2ZjMyZGI0MTQ5OWRkYSJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAyMC1hdXRvYm90LWZ1bGwiOnsiYmF0Y2hfaWQiOiJ0cmFpbi1zMDItYmF0Y2gtMDAyMCIsInBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDIwL3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiNGQyMjZlYThiOTg3NTkzNWE1MWQwOTA0NGZhNDUzZTg0YTYzMzM5ZDNhMzM4NWEzNjY1ODQ4M2Y5NmI5ZWQxNiJ9fSwicmVtb3ZlZCI6eyJYIjpbIjIwMjEuMDYuMDcuMTIuNDIuMTFfdmVoLTM4IiwiMjAyMS4wNi4wNy4xNy40OC4wMl92ZWgtMzgiLCIyMDIxLjA2LjA3LjE4LjI5LjAzX3ZlaC0xNiIsIjIwMjEuMDYuMDcuMTguNTMuMjZfdmVoLTI2IiwiMjAyMS4wNi4wNy4xOS4yOS41OV92ZWgtMzgiLCIyMDIxLjA2LjA4LjEyLjEwLjIyX3ZlaC0zOCIsIjIwMjEuMDYuMDguMTIuMTEuMzNfdmVoLTE2IiwiMjAyMS4wNi4wOC4xMi41NC41NF92ZWgtMjYiLCIyMDIxLjA2LjA4LjEzLjIzLjMwX3ZlaC0xNiIsIjIwMjEuMDYuMDguMTQuMzUuMjRfdmVoLTI2IiwiMjAyMS4wNi4wOC4xNC4zNi40OV92ZWgtMzgiLCIyMDIxLjA2LjA4LjE2LjMxLjMzX3ZlaC0zOCIsIjIwMjEuMDYuMDguMTcuMjkuNTRfdmVoLTE2IiwiMjAyMS4wNi4wOC4xNy4zNi41MF92ZWgtMjYiLCIyMDIxLjA2LjA4LjE4LjE4LjMwX3ZlaC0zOCIsIjIwMjEuMDYuMDguMTguNTkuNDhfdmVoLTEyIiwiMjAyMS4wNi4wOC4xOS4xNi4yM192ZWgtMjYiLCIyMDIxLjA2LjA5LjExLjU0LjE1X3ZlaC0xMiIsIjIwMjEuMDYuMDkuMTIuMjcuMTNfdmVoLTM4IiwiMjAyMS4wNi4wOS4xMi4zOS41MV92ZWgtMjYiLCIyMDIxLjA2LjA5LjE0LjAzLjE3X3ZlaC0xMiIsIjIwMjEuMDYuMDkuMTQuMTUuMzJfdmVoLTM4IiwiMjAyMS4wNi4wOS4xNC41MC4zNl92ZWgtMjYiLCIyMDIxLjA2LjA5LjE3LjIzLjE4X3ZlaC0zOCIsIjIwMjEuMDYuMDkuMTcuMzcuMDlfdmVoLTEyIiwiMjAyMS4wNi4wOS4xOC4xOS4wMF92ZWgtMjYiLCIyMDIxLjA2LjA5LjE5LjQwLjI2X3ZlaC0xMiIsIjIwMjEuMDYuMDkuMjAuMTMuMzFfdmVoLTI2IiwiMjAyMS4wNi4xNC4xMS40NC41Nl92ZWgtMzUiLCIyMDIxLjA2LjE0LjEzLjI3LjQyX3ZlaC0zNSIsIjIwMjEuMDYuMTQuMTMuMjguNDFfdmVoLTEyIiwiMjAyMS4wNi4xNC4xNC4wMy40NV92ZWgtMzgiLCIyMDIxLjA2LjE0LjE2LjMyLjA5X3ZlaC0zNSIsIjIwMjEuMDYuMTQuMTYuNDguMDJfdmVoLTEyIiwiMjAyMS4wNi4xNC4xNy4yNi4yNl92ZWgtMzgiLCIyMDIxLjA2LjE0LjE4LjMzLjQxX3ZlaC0zNSIsIjIwMjEuMDYuMTQuMTguNDIuNDVfdmVoLTEyIiwiMjAyMS4wNi4xNC4xOS4yMi4xMV92ZWgtMzgiLCIyMDIxLjA2LjIzLjE0LjU0LjMyX3ZlaC0xNiIsIjIwMjEuMDYuMjMuMTUuNTYuMTJfdmVoLTE2IiwiMjAyMS4wNi4yMy4xNy4zMS4zNl92ZWgtMTYiLCIyMDIxLjA2LjIzLjIwLjQzLjMxX3ZlaC0xNiIsIjIwMjEuMDYuMjMuMjIuMDUuNDhfdmVoLTE2IiwiMjAyMS4wNi4yOC4xMy41My4yNl92ZWgtMjYiLCIyMDIxLjA2LjI4LjEzLjU5LjMyX3ZlaC0zOCIsIjIwMjEuMDYuMjguMTQuNTEuMjhfdmVoLTI2IiwiMjAyMS4wNi4yOC4xNS4wMi4wMl92ZWgtMzgiLCIyMDIxLjA2LjI4LjE2LjI5LjExX3ZlaC0zOCIsIjIwMjEuMDYuMjguMTYuNTcuNTlfdmVoLTI2IiwiMjAyMS4wNi4yOC4yMC4yNC40M192ZWgtMzgiLCIyMDIxLjA2LjI4LjIwLjQ3LjEzX3ZlaC0yNiIsIjIwMjEuMDcuMDkuMTUuNTMuMjhfdmVoLTM4IiwiMjAyMS4wNy4wOS4xNy40OC4yNl92ZWgtMzgiLCIyMDIxLjA3LjA5LjIwLjU5LjEyX3ZlaC0zOCIsIjIwMjEuMDcuMTYuMDAuMjQuMTRfdmVoLTM4IiwiMjAyMS4wNy4xNi4wMC41MS4wNV92ZWgtMTciLCIyMDIxLjA3LjE2LjAyLjUzLjQwX3ZlaC0xNyIsIjIwMjEuMDcuMTYuMTYuMDEuMzBfdmVoLTM4IiwiMjAyMS4wNy4xNi4xOC4wNi4yMV92ZWgtMzgiLCIyMDIxLjA3LjE2LjIyLjQwLjIzX3ZlaC0zOCIsIjIwMjEuMDcuMjQuMDAuNTguMDJfdmVoLTEyIiwiMjAyMS4wNy4yNC4xNi40MS4xMF92ZWgtMTIiLCIyMDIxLjA3LjI0LjE2LjQ4LjUxX3ZlaC0xNyIsIjIwMjEuMDcuMjQuMTYuNTEuMTNfdmVoLTI2IiwiMjAyMS4wNy4yNC4xOS4yNC4xNV92ZWgtMjYiLCIyMDIxLjA3LjI0LjIwLjM3LjQ1X3ZlaC0xNyIsIjIwMjEuMDcuMjQuMjIuNDUuMzBfdmVoLTI2IiwiMjAyMS4wNy4yNC4yMy41MC4xNl92ZWgtMTciLCIyMDIxLjA3LjI0LjIzLjU5LjUyX3ZlaC0xMiJdLCJZIjpbIjIwMjEuMDUuMTIuMTkuMzYuMTJfdmVoLTM1IiwiMjAyMS4wNS4xMi4yMi4wMC4zOF92ZWgtMzUiLCIyMDIxLjA1LjEyLjIyLjI4LjM1X3ZlaC0zNSIsIjIwMjEuMDUuMTIuMjMuMzYuNDRfdmVoLTM1IiwiMjAyMS4wNS4xNC4xNi4yNy4xN192ZWgtMzUiLCIyMDIxLjA1LjE0LjE2LjQ0LjQyX3ZlaC0zNSIsIjIwMjEuMDUuMTQuMTguMTUuMTlfdmVoLTM1IiwiMjAyMS4wNS4yMC4xNi41Mi4wN192ZWgtMzUiLCIyMDIxLjA1LjIwLjE5LjA4LjMwX3ZlaC0zNSIsIjIwMjEuMDUuMjEuMTIuNDIuMDRfdmVoLTM1IiwiMjAyMS4wNS4yMS4xNC4zOC4xMF92ZWgtMzUiLCIyMDIxLjA1LjIxLjE3LjQ3LjM1X3ZlaC0zNSIsIjIwMjEuMDUuMjQuMTIuMjIuMTNfdmVoLTQ3IiwiMjAyMS4wNS4yNC4xNC4yNS4wMl92ZWgtNDciLCIyMDIxLjA1LjI0LjE2LjAyLjQ3X3ZlaC0zNSIsIjIwMjEuMDUuMjQuMTcuNTcuMTFfdmVoLTM1IiwiMjAyMS4wNS4yNS4xNC4xNi4xMF92ZWgtMzUiLCIyMDIxLjA1LjI1LjE3LjU0LjQxX3ZlaC0zNSIsIjIwMjEuMDUuMjUuMjAuMDIuMjhfdmVoLTM1IiwiMjAyMS4wNS4yNi4xMi4yOS41MF92ZWgtMzUiLCIyMDIxLjA1LjI2LjEyLjM4LjE1X3ZlaC00NyIsIjIwMjEuMDUuMjYuMTQuMjAuNThfdmVoLTM1IiwiMjAyMS4wNS4yNi4xNC4yNi4yOV92ZWgtNDciLCIyMDIxLjA1LjI2LjE3LjM4LjQ4X3ZlaC00NyIsIjIwMjEuMDUuMjYuMTcuNTYuMTVfdmVoLTM1IiwiMjAyMS4wNS4yNi4xOS4zMC4xOV92ZWgtNDciLCIyMDIxLjA2LjAzLjEyLjAyLjA2X3ZlaC0zNSIsIjIwMjEuMDYuMDMuMTMuNTUuMTdfdmVoLTM1IiwiMjAyMS4wNi4wMy4xNy4wNi41OF92ZWgtMzUiLCIyMDIxLjA2LjAzLjE4LjQ3LjM5X3ZlaC0zNSIsIjIwMjEuMDYuMDcuMTEuNTkuNTJfdmVoLTM1IiwiMjAyMS4wNi4wNy4xMi4wMS4xM192ZWgtNDciLCIyMDIxLjA2LjA3LjEyLjU0LjAwX3ZlaC0zNSIsIjIwMjEuMDYuMDcuMTMuNDIuMjdfdmVoLTQ3IiwiMjAyMS4wNi4wNy4xMy41My41N192ZWgtMzUiLCIyMDIxLjA2LjA3LjE3LjQ2LjQ5X3ZlaC0zNSIsIjIwMjEuMDYuMDcuMTcuNDkuMDRfdmVoLTQ3IiwiMjAyMS4wNi4wNy4xOS40My4wMF92ZWgtMzUiLCIyMDIxLjA2LjA3LjE5LjUxLjUyX3ZlaC00NyIsIjIwMjEuMDYuMDguMTIuMDAuMTlfdmVoLTM1IiwiMjAyMS4wNi4wOC4xMy4xNC40OV92ZWgtNDciLCIyMDIxLjA2LjA4LjE0LjE0LjUxX3ZlaC0zNSIsIjIwMjEuMDYuMDguMTQuNTcuMDdfdmVoLTQ3IiwiMjAyMS4wNi4wOC4xNy4yNS4wM192ZWgtMzUiLCIyMDIxLjA2LjA4LjE4LjE5LjE4X3ZlaC00NyIsIjIwMjEuMDYuMDkuMTIuMDYuMzVfdmVoLTM1IiwiMjAyMS4wNi4wOS4xMi41MS4zMV92ZWgtMzUiLCIyMDIxLjA2LjA5LjE0LjU4LjU1X3ZlaC0zNSIsIjIwMjEuMDYuMDkuMTguMjMuNDNfdmVoLTM1IiwiMjAyMS4wNi4wOS4yMC4yNi4xMV92ZWgtMzUiLCIyMDIxLjA2LjE0LjExLjQ0LjU2X3ZlaC0zNSIsIjIwMjEuMDYuMTQuMTMuMjcuNDJfdmVoLTM1IiwiMjAyMS4wNi4xNC4xNi4zMi4wOV92ZWgtMzUiLCIyMDIxLjA2LjE0LjE4LjMzLjQxX3ZlaC0zNSIsIjIwMjEuMDYuMjMuMTQuNTguMTNfdmVoLTM1IiwiMjAyMS4wNi4yMy4xNi41NC4xOV92ZWgtMzUiLCIyMDIxLjA2LjIzLjIwLjAwLjM1X3ZlaC0zNSIsIjIwMjEuMDYuMjMuMjEuNTYuMjlfdmVoLTM1IiwiMjAyMS4wNi4yOC4xMy41My4yNl92ZWgtMjYiLCIyMDIxLjA2LjI4LjEzLjU5LjMyX3ZlaC0zOCIsIjIwMjEuMDYuMjguMTQuNTEuMjhfdmVoLTI2IiwiMjAyMS4wNi4yOC4xNS4wMi4wMl92ZWgtMzgiLCIyMDIxLjA2LjI4LjE2LjI5LjExX3ZlaC0zOCIsIjIwMjEuMDYuMjguMTYuNTcuNTlfdmVoLTI2IiwiMjAyMS4wNi4yOC4yMC4yNC40M192ZWgtMzgiLCIyMDIxLjA2LjI4LjIwLjQ3LjEzX3ZlaC0yNiIsIjIwMjEuMDcuMDkuMDIuNDIuNTBfdmVoLTM1IiwiMjAyMS4wNy4wOS4xNy4wNi4zN192ZWgtMzUiLCIyMDIxLjA3LjA5LjIwLjI2LjA2X3ZlaC0zNSIsIjIwMjEuMDcuMTYuMTYuMDguMzVfdmVoLTM1IiwiMjAyMS4wNy4xNi4xOC4xOS4yMl92ZWgtMzUiLCIyMDIxLjA3LjE2LjIwLjQ1LjI5X3ZlaC0zNSIsIjIwMjEuMDcuMjQuMDAuMzYuNTlfdmVoLTQ3IiwiMjAyMS4wNy4yNC4wMy4wMS4zOV92ZWgtNDciLCIyMDIxLjA3LjI0LjE1LjU0LjIwX3ZlaC00NyIsIjIwMjEuMDcuMjQuMTYuMDcuMDNfdmVoLTM1IiwiMjAyMS4wNy4yNC4xOC4wNi4zNV92ZWgtMzUiLCIyMDIxLjA3LjI0LjIwLjAyLjIzX3ZlaC00NyIsIjIwMjEuMDcuMjQuMjAuNTguMDBfdmVoLTM1IiwiMjAyMS4wNy4yNC4yMi41Mi4xNl92ZWgtMzUiLCIyMDIxLjA3LjI0LjIyLjUzLjIxX3ZlaC00NyJdfX0=" <<'TRAIN_COUNT'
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


def count_root(root_id, root, items, pin):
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
    status, eligible = defaultdict(Counter), defaultdict(dict)
    with h5py.File(train_root(root), "r") as h5:
        for (scenario, recording, day, block), groups in by_record.items():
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
    return root_id, len(by_record), status, eligible


def main(plan):
    manifest_pins = plan["manifest_pins"]
    roots = selected_roots(manifest_pins)
    removed = {block: set(recs) for block, recs in plan["removed"].items()}
    index_sha = "ae1376b9022b8fb16c5f88a0a1a6e1bc9bef09f926b114e8478128ac379a26f1"
    parent = Path("/mnt/disk1/thsxw/cl417_exposure/p1")
    index = read_pinned(parent / "SAMPLE_PROVENANCE_INDEX.tsv.gz", index_sha, parent)
    scope = defaultdict(list)
    all_rows = 0
    candidate_recs = defaultdict(set)
    candidate_days = defaultdict(set)
    shared_days = defaultdict(set)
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
            scope[root].append((group, scenario, recording, day, block))
            candidate_recs[block].add(recording)
            candidate_days[block].add(day)
    require(all_rows == 705832 and set(scope) <= set(roots), "formal training index completeness")
    status = defaultdict(Counter)
    recs, days, windows = defaultdict(set), defaultdict(set), defaultdict(set)
    failed = []
    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs = {pool.submit(count_root, root_id, roots[root_id], items, manifest_pins[root_id]): root_id
                for root_id, items in sorted(scope.items(), key=lambda item: -len(item[1]))}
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
                  "status": root_status}, sort_keys=True), flush=True)
    require(not failed, "one or more training roots failed")
    for block in ("X", "Y"):
        count = len(windows[block])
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
