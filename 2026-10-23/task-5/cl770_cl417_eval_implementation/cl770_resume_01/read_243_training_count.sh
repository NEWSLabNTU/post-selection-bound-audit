nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(id -u)" = 1000090
exec /usr/bin/timeout 1740s nice -n 19 env CUDA_VISIBLE_DEVICES= /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - "eyJtYW5pZmVzdF9waW5zIjp7InRyYWluLXMwMi1iYXRjaC0wMDAxLWF1dG9ib3QtZnVsbCI6eyJwYXRoIjoiL21udC9kaXNrMS90aHN4dy91bml0cmFqX2F2Ml92MS9jb2RlL3Rhc2tfQ0w3NV9oNV9zZXJpYWxfdjQvaW5wdXRzL2JhdGNoMV9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiY2RjODkzZDhkODYyZTBjMDIyNDk5M2VhNjkwNjBlOWQ3MDdmMTYyMTkxN2U5MGNiODc4ZjE1MjdiYzc2NjU2ZCJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAwMi1hdXRvYm90LWZ1bGwiOnsicGF0aCI6Ii9tbnQvZGlzazEvdGhzeHcvdW5pdHJhal9hdjJfdjEvcnVudGltZS90YXNrX0RfdHJhaW5fczAyX2NvbnRpbnVhdGlvbl92MF8yNy90cmFpbi1zMDItYmF0Y2gtMDAwMi9zY2VuZXMvaW5kZXgvc2NlbmVfbWFuaWZlc3QuanNvbiIsInNoYTI1NiI6IjkzNGFlZTlhMDRlNzQzZTliOGNjNzFkMjcxMjRjMzhiZDI4ZjAwMTA0ZGY2NmM2Njk3ODM1MzkyODEwMjdmMzQifSwidHJhaW4tczAyLWJhdGNoLTAwMDMtYXV0b2JvdC1mdWxsLXIyIjp7InBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX3RyYWluX3MwMl9jb250aW51YXRpb25fdjBfMjcvdHJhaW4tczAyLWJhdGNoLTAwMDMvc2NlbmVzL2luZGV4L3NjZW5lX21hbmlmZXN0Lmpzb24iLCJzaGEyNTYiOiJlNjg3NzA0YTc2MjljYTg5YmU1ZjgzNjkzYTlmMWVmYjg0ODc1MjJmMGQwNjIxMTM5YjJhN2NmNmI4YjRiZmYxIn0sInRyYWluLXMwMi1iYXRjaC0wMDA0LWF1dG9ib3QtZnVsbCI6eyJwYXRoIjoiL21udC9kaXNrMS90aHN4dy91bml0cmFqX2F2Ml92MS9ydW50aW1lL3Rhc2tfRF90cmFpbl9zMDJfY29udGludWF0aW9uX3YwXzI3L3RyYWluLXMwMi1iYXRjaC0wMDA0L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiNDk0NThjZjdiMDFhMzgxMDFlNmMzN2QxNzQ5YTAwNWM4YjY2NGQ3NDdlNjFmNjMwMTkzY2U4Y2EyMjhkOGM4NiJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAwNS1hdXRvYm90LWZ1bGwiOnsicGF0aCI6Ii9tbnQvZGlzazEvdGhzeHcvdW5pdHJhal9hdjJfdjEvcnVudGltZS90YXNrX0RfdHJhaW5fczAyX2NvbnRpbnVhdGlvbl92MF8yNy90cmFpbi1zMDItYmF0Y2gtMDAwNS9zY2VuZXMvaW5kZXgvc2NlbmVfbWFuaWZlc3QuanNvbiIsInNoYTI1NiI6IjE3ZTcxNjBjMGViNjYxMzQ3YTdkMmY2YjU2NWI2MmI4MDIzYTU4ZDgzOGQ4ZDI1ZDM2OTI0NjRiMjJkZmFjNDMifSwidHJhaW4tczAyLWJhdGNoLTAwMDYtYXV0b2JvdC1mdWxsLXIyIjp7InBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDA2L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiY2VmN2ExMDkxMmVjY2RhN2I5NTgwNTMyYWFlMTdiOTVhNjY0ZDkzMDVjODczNDAyYTBmMjFjZTdmNDQ1MTM2MCJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAwNy1hdXRvYm90LWZ1bGwiOnsicGF0aCI6Ii9tbnQvZGlzazEvdGhzeHcvdW5pdHJhal9hdjJfdjEvcnVudGltZS90YXNrX0RfYmF0Y2g2X3JlY292ZXJ5X3YwXzVfYXR0ZW1wdDEvdHJhaW4tczAyLWJhdGNoLTAwMDcvc2NlbmVzL2luZGV4L3NjZW5lX21hbmlmZXN0Lmpzb24iLCJzaGEyNTYiOiI3NzBiZTFlNTVmNTY2YmJmZTcyZDg2ODk4NDQ4Y2UwM2YyMjM5ZjAxNDFmNWI3MmZkZjMzM2Q4OWUzOTRlODIzIn0sInRyYWluLXMwMi1iYXRjaC0wMDA4LWF1dG9ib3QtZnVsbCI6eyJwYXRoIjoiL21udC9kaXNrMS90aHN4dy91bml0cmFqX2F2Ml92MS9ydW50aW1lL3Rhc2tfRF9iYXRjaDZfcmVjb3ZlcnlfdjBfNV9hdHRlbXB0MS90cmFpbi1zMDItYmF0Y2gtMDAwOC9zY2VuZXMvaW5kZXgvc2NlbmVfbWFuaWZlc3QuanNvbiIsInNoYTI1NiI6IjlmN2M5YWMzYjg0MWIzNmVhZjRhNmFiMjcxZWY1YzZhYjAwOGNmMTY5ZTMxNjcyZTBmOWIwZDk3OTIyMDM0OTMifSwidHJhaW4tczAyLWJhdGNoLTAwMDktYXV0b2JvdC1mdWxsIjp7InBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDA5L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiZWZmNWNkYTM4YTEwYmJlZDFjNWNmMzM5NTFkYzY1OWIxYmI4YjkyZWRmZWJhZTQxZjQwZTRmZDU5ZTUzMGIwNyJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMC1hdXRvYm90LWZ1bGwiOnsicGF0aCI6Ii9tbnQvZGlzazEvdGhzeHcvdW5pdHJhal9hdjJfdjEvcnVudGltZS90YXNrX0RfYmF0Y2g2X3JlY292ZXJ5X3YwXzVfYXR0ZW1wdDEvdHJhaW4tczAyLWJhdGNoLTAwMTAvc2NlbmVzL2luZGV4L3NjZW5lX21hbmlmZXN0Lmpzb24iLCJzaGEyNTYiOiI0YmZmNGIyODYxNzg1ZjI2NmNiYmUwM2RkNGY2NTkxNGI5ZDQyNGJlNTBlZTgyOTM5NjZlMGI2MGQ3NDUxMzAwIn0sInRyYWluLXMwMi1iYXRjaC0wMDExLWF1dG9ib3QtZnVsbCI6eyJwYXRoIjoiL21udC9kaXNrMS90aHN4dy91bml0cmFqX2F2Ml92MS9ydW50aW1lL3Rhc2tfRF9iYXRjaDZfcmVjb3ZlcnlfdjBfNV9hdHRlbXB0MS90cmFpbi1zMDItYmF0Y2gtMDAxMS9zY2VuZXMvaW5kZXgvc2NlbmVfbWFuaWZlc3QuanNvbiIsInNoYTI1NiI6IjM0NDI5NDk3OGM4NGQ4ZWM5MDkyMDE0MDU1ZWRmODdhYTZiMTNlYzFmZmQ3OTczYTdkNzFhZjlmM2VlMTRkZDYifSwidHJhaW4tczAyLWJhdGNoLTAwMTItYXV0b2JvdC1mdWxsIjp7InBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDEyL3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiYjlhNzFiZjZhYWU5YzY0ZDNiMTY0NTk0NWJlMWJmZWEzOGFkZTk4NjAxNDNkZGJiNzliZjJmNzQ2MjZkOTFlZiJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxMy1hdXRvYm90LWZ1bGwiOnsicGF0aCI6Ii9tbnQvZGlzazEvdGhzeHcvdW5pdHJhal9hdjJfdjEvcnVudGltZS90YXNrX0RfYmF0Y2g2X3JlY292ZXJ5X3YwXzVfYXR0ZW1wdDEvdHJhaW4tczAyLWJhdGNoLTAwMTMvc2NlbmVzL2luZGV4L3NjZW5lX21hbmlmZXN0Lmpzb24iLCJzaGEyNTYiOiJhODFkYTQzNmQwNjYzMjc0ZTEyMWI0YmZhZGNiN2NhZGVkM2U2MDBhMWMxMzhiNTVkNTQ2MGU0MTc5YzRiZDZiIn0sInRyYWluLXMwMi1iYXRjaC0wMDE0LWF1dG9ib3QtZnVsbCI6eyJwYXRoIjoiL21udC9kaXNrMS90aHN4dy91bml0cmFqX2F2Ml92MS9ydW50aW1lL3Rhc2tfRF9iYXRjaDZfcmVjb3ZlcnlfdjBfNV9hdHRlbXB0MS90cmFpbi1zMDItYmF0Y2gtMDAxNC9zY2VuZXMvaW5kZXgvc2NlbmVfbWFuaWZlc3QuanNvbiIsInNoYTI1NiI6Ijk5YWNmNWVkYzZlMzkxZjc2NGQxZDZmMWZlZTgwMDI2ZGJhOTFkMTMxMmI1MmE4NmI3NzliYTNjNTNmMjdiYTYifSwidHJhaW4tczAyLWJhdGNoLTAwMTUtYXV0b2JvdC1mdWxsIjp7InBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE1L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiYjc3NmExZjRiMjJlMTY1ZDQ2ZmUzOWMwMzkxNTEyYmYxMjlkNDZmZDY0ZjEwMzhmMjA2OGFjZGZkNmEzZDAzMyJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxNi1hdXRvYm90LWZ1bGwiOnsicGF0aCI6Ii9tbnQvZGlzazEvdGhzeHcvdW5pdHJhal9hdjJfdjEvcnVudGltZS90YXNrX0RfYmF0Y2g2X3JlY292ZXJ5X3YwXzVfYXR0ZW1wdDEvdHJhaW4tczAyLWJhdGNoLTAwMTYvc2NlbmVzL2luZGV4L3NjZW5lX21hbmlmZXN0Lmpzb24iLCJzaGEyNTYiOiIzMzdmZGJkNzJjMmU5NzIzNmUzYzFmNTY1OTQzZjdmYzA4NjQ2YmU3Y2VlMGJhMmNiMzJkMGZjMDE4MDRkN2FiIn0sInRyYWluLXMwMi1iYXRjaC0wMDE3LWF1dG9ib3QtZnVsbCI6eyJwYXRoIjoiL21udC9kaXNrMS90aHN4dy91bml0cmFqX2F2Ml92MS9ydW50aW1lL3Rhc2tfRF9iYXRjaDZfcmVjb3ZlcnlfdjBfNV9hdHRlbXB0MS90cmFpbi1zMDItYmF0Y2gtMDAxNy9zY2VuZXMvaW5kZXgvc2NlbmVfbWFuaWZlc3QuanNvbiIsInNoYTI1NiI6Ijk2MmVjMTg5ZDdhMzI0NjU5N2Y3NzA2Yjg2MmEzNzdhZGVjMDA2NzM0ZGM2MGUxMDM3ODBlODMzMTgyNDZmMjAifSwidHJhaW4tczAyLWJhdGNoLTAwMTgtYXV0b2JvdC1mdWxsIjp7InBhdGgiOiIvbW50L2Rpc2sxL3Roc3h3L3VuaXRyYWpfYXYyX3YxL3J1bnRpbWUvdGFza19EX2JhdGNoNl9yZWNvdmVyeV92MF81X2F0dGVtcHQxL3RyYWluLXMwMi1iYXRjaC0wMDE4L3NjZW5lcy9pbmRleC9zY2VuZV9tYW5pZmVzdC5qc29uIiwic2hhMjU2IjoiNmY2Mzg0NmRhNDgzMzcxMjY2YTgwYjg5Njk5NTBhNzAwZmRlZTMzZDIzNmE3MzJkMjlmMTQwMTY5ZTUwNTgwMCJ9LCJ0cmFpbi1zMDItYmF0Y2gtMDAxOS1hdXRvYm90LWZ1bGwiOnsicGF0aCI6Ii9tbnQvZGlzazEvdGhzeHcvdW5pdHJhal9hdjJfdjEvcnVudGltZS90YXNrX0RfYmF0Y2g2X3JlY292ZXJ5X3YwXzVfYXR0ZW1wdDEvdHJhaW4tczAyLWJhdGNoLTAwMTkvc2NlbmVzL2luZGV4L3NjZW5lX21hbmlmZXN0Lmpzb24iLCJzaGEyNTYiOiI1YWM0YmY0MjY1N2RkMmUwNmYyMWY4YTUwMWE3OWM2ZGNjOWY1MTVlMzJkY2FhZWIwYTZmMzJkYjQxNDk5ZGRhIn0sInRyYWluLXMwMi1iYXRjaC0wMDIwLWF1dG9ib3QtZnVsbCI6eyJwYXRoIjoiL21udC9kaXNrMS90aHN4dy91bml0cmFqX2F2Ml92MS9ydW50aW1lL3Rhc2tfRF9iYXRjaDZfcmVjb3ZlcnlfdjBfNV9hdHRlbXB0MS90cmFpbi1zMDItYmF0Y2gtMDAyMC9zY2VuZXMvaW5kZXgvc2NlbmVfbWFuaWZlc3QuanNvbiIsInNoYTI1NiI6IjRkMjI2ZWE4Yjk4NzU5MzVhNTFkMDkwNDRmYTQ1M2U4NGE2MzMzOWQzYTMzODVhMzY2NTg0ODNmOTZiOWVkMTYifX0sInJlbW92ZWQiOnsiWCI6WyIyMDIxLjA2LjA3LjEyLjQyLjExX3ZlaC0zOCIsIjIwMjEuMDYuMDcuMTcuNDguMDJfdmVoLTM4IiwiMjAyMS4wNi4wNy4xOC4yOS4wM192ZWgtMTYiLCIyMDIxLjA2LjA3LjE4LjUzLjI2X3ZlaC0yNiIsIjIwMjEuMDYuMDcuMTkuMjkuNTlfdmVoLTM4IiwiMjAyMS4wNi4wOC4xMi4xMC4yMl92ZWgtMzgiLCIyMDIxLjA2LjA4LjEyLjExLjMzX3ZlaC0xNiIsIjIwMjEuMDYuMDguMTIuNTQuNTRfdmVoLTI2IiwiMjAyMS4wNi4wOC4xMy4yMy4zMF92ZWgtMTYiLCIyMDIxLjA2LjA4LjE0LjM1LjI0X3ZlaC0yNiIsIjIwMjEuMDYuMDguMTQuMzYuNDlfdmVoLTM4IiwiMjAyMS4wNi4wOC4xNi4zMS4zM192ZWgtMzgiLCIyMDIxLjA2LjA4LjE3LjI5LjU0X3ZlaC0xNiIsIjIwMjEuMDYuMDguMTcuMzYuNTBfdmVoLTI2IiwiMjAyMS4wNi4wOC4xOC4xOC4zMF92ZWgtMzgiLCIyMDIxLjA2LjA4LjE4LjU5LjQ4X3ZlaC0xMiIsIjIwMjEuMDYuMDguMTkuMTYuMjNfdmVoLTI2IiwiMjAyMS4wNi4wOS4xMS41NC4xNV92ZWgtMTIiLCIyMDIxLjA2LjA5LjEyLjI3LjEzX3ZlaC0zOCIsIjIwMjEuMDYuMDkuMTIuMzkuNTFfdmVoLTI2IiwiMjAyMS4wNi4wOS4xNC4wMy4xN192ZWgtMTIiLCIyMDIxLjA2LjA5LjE0LjE1LjMyX3ZlaC0zOCIsIjIwMjEuMDYuMDkuMTQuNTAuMzZfdmVoLTI2IiwiMjAyMS4wNi4wOS4xNy4yMy4xOF92ZWgtMzgiLCIyMDIxLjA2LjA5LjE3LjM3LjA5X3ZlaC0xMiIsIjIwMjEuMDYuMDkuMTguMTkuMDBfdmVoLTI2IiwiMjAyMS4wNi4wOS4xOS40MC4yNl92ZWgtMTIiLCIyMDIxLjA2LjA5LjIwLjEzLjMxX3ZlaC0yNiIsIjIwMjEuMDYuMTQuMTEuNDQuNTZfdmVoLTM1IiwiMjAyMS4wNi4xNC4xMy4yNy40Ml92ZWgtMzUiLCIyMDIxLjA2LjE0LjEzLjI4LjQxX3ZlaC0xMiIsIjIwMjEuMDYuMTQuMTQuMDMuNDVfdmVoLTM4IiwiMjAyMS4wNi4xNC4xNi4zMi4wOV92ZWgtMzUiLCIyMDIxLjA2LjE0LjE2LjQ4LjAyX3ZlaC0xMiIsIjIwMjEuMDYuMTQuMTcuMjYuMjZfdmVoLTM4IiwiMjAyMS4wNi4xNC4xOC4zMy40MV92ZWgtMzUiLCIyMDIxLjA2LjE0LjE4LjQyLjQ1X3ZlaC0xMiIsIjIwMjEuMDYuMTQuMTkuMjIuMTFfdmVoLTM4IiwiMjAyMS4wNi4yMy4xNC41NC4zMl92ZWgtMTYiLCIyMDIxLjA2LjIzLjE1LjU2LjEyX3ZlaC0xNiIsIjIwMjEuMDYuMjMuMTcuMzEuMzZfdmVoLTE2IiwiMjAyMS4wNi4yMy4yMC40My4zMV92ZWgtMTYiLCIyMDIxLjA2LjIzLjIyLjA1LjQ4X3ZlaC0xNiIsIjIwMjEuMDYuMjguMTMuNTMuMjZfdmVoLTI2IiwiMjAyMS4wNi4yOC4xMy41OS4zMl92ZWgtMzgiLCIyMDIxLjA2LjI4LjE0LjUxLjI4X3ZlaC0yNiIsIjIwMjEuMDYuMjguMTUuMDIuMDJfdmVoLTM4IiwiMjAyMS4wNi4yOC4xNi4yOS4xMV92ZWgtMzgiLCIyMDIxLjA2LjI4LjE2LjU3LjU5X3ZlaC0yNiIsIjIwMjEuMDYuMjguMjAuMjQuNDNfdmVoLTM4IiwiMjAyMS4wNi4yOC4yMC40Ny4xM192ZWgtMjYiLCIyMDIxLjA3LjA5LjE1LjUzLjI4X3ZlaC0zOCIsIjIwMjEuMDcuMDkuMTcuNDguMjZfdmVoLTM4IiwiMjAyMS4wNy4wOS4yMC41OS4xMl92ZWgtMzgiLCIyMDIxLjA3LjE2LjAwLjI0LjE0X3ZlaC0zOCIsIjIwMjEuMDcuMTYuMDAuNTEuMDVfdmVoLTE3IiwiMjAyMS4wNy4xNi4wMi41My40MF92ZWgtMTciLCIyMDIxLjA3LjE2LjE2LjAxLjMwX3ZlaC0zOCIsIjIwMjEuMDcuMTYuMTguMDYuMjFfdmVoLTM4IiwiMjAyMS4wNy4xNi4yMi40MC4yM192ZWgtMzgiLCIyMDIxLjA3LjI0LjAwLjU4LjAyX3ZlaC0xMiIsIjIwMjEuMDcuMjQuMTYuNDEuMTBfdmVoLTEyIiwiMjAyMS4wNy4yNC4xNi40OC41MV92ZWgtMTciLCIyMDIxLjA3LjI0LjE2LjUxLjEzX3ZlaC0yNiIsIjIwMjEuMDcuMjQuMTkuMjQuMTVfdmVoLTI2IiwiMjAyMS4wNy4yNC4yMC4zNy40NV92ZWgtMTciLCIyMDIxLjA3LjI0LjIyLjQ1LjMwX3ZlaC0yNiIsIjIwMjEuMDcuMjQuMjMuNTAuMTZfdmVoLTE3IiwiMjAyMS4wNy4yNC4yMy41OS41Ml92ZWgtMTIiXSwiWSI6WyIyMDIxLjA1LjEyLjE5LjM2LjEyX3ZlaC0zNSIsIjIwMjEuMDUuMTIuMjIuMDAuMzhfdmVoLTM1IiwiMjAyMS4wNS4xMi4yMi4yOC4zNV92ZWgtMzUiLCIyMDIxLjA1LjEyLjIzLjM2LjQ0X3ZlaC0zNSIsIjIwMjEuMDUuMTQuMTYuMjcuMTdfdmVoLTM1IiwiMjAyMS4wNS4xNC4xNi40NC40Ml92ZWgtMzUiLCIyMDIxLjA1LjE0LjE4LjE1LjE5X3ZlaC0zNSIsIjIwMjEuMDUuMjAuMTYuNTIuMDdfdmVoLTM1IiwiMjAyMS4wNS4yMC4xOS4wOC4zMF92ZWgtMzUiLCIyMDIxLjA1LjIxLjEyLjQyLjA0X3ZlaC0zNSIsIjIwMjEuMDUuMjEuMTQuMzguMTBfdmVoLTM1IiwiMjAyMS4wNS4yMS4xNy40Ny4zNV92ZWgtMzUiLCIyMDIxLjA1LjI0LjEyLjIyLjEzX3ZlaC00NyIsIjIwMjEuMDUuMjQuMTQuMjUuMDJfdmVoLTQ3IiwiMjAyMS4wNS4yNC4xNi4wMi40N192ZWgtMzUiLCIyMDIxLjA1LjI0LjE3LjU3LjExX3ZlaC0zNSIsIjIwMjEuMDUuMjUuMTQuMTYuMTBfdmVoLTM1IiwiMjAyMS4wNS4yNS4xNy41NC40MV92ZWgtMzUiLCIyMDIxLjA1LjI1LjIwLjAyLjI4X3ZlaC0zNSIsIjIwMjEuMDUuMjYuMTIuMjkuNTBfdmVoLTM1IiwiMjAyMS4wNS4yNi4xMi4zOC4xNV92ZWgtNDciLCIyMDIxLjA1LjI2LjE0LjIwLjU4X3ZlaC0zNSIsIjIwMjEuMDUuMjYuMTQuMjYuMjlfdmVoLTQ3IiwiMjAyMS4wNS4yNi4xNy4zOC40OF92ZWgtNDciLCIyMDIxLjA1LjI2LjE3LjU2LjE1X3ZlaC0zNSIsIjIwMjEuMDUuMjYuMTkuMzAuMTlfdmVoLTQ3IiwiMjAyMS4wNi4wMy4xMi4wMi4wNl92ZWgtMzUiLCIyMDIxLjA2LjAzLjEzLjU1LjE3X3ZlaC0zNSIsIjIwMjEuMDYuMDMuMTcuMDYuNThfdmVoLTM1IiwiMjAyMS4wNi4wMy4xOC40Ny4zOV92ZWgtMzUiLCIyMDIxLjA2LjA3LjExLjU5LjUyX3ZlaC0zNSIsIjIwMjEuMDYuMDcuMTIuMDEuMTNfdmVoLTQ3IiwiMjAyMS4wNi4wNy4xMi41NC4wMF92ZWgtMzUiLCIyMDIxLjA2LjA3LjEzLjQyLjI3X3ZlaC00NyIsIjIwMjEuMDYuMDcuMTMuNTMuNTdfdmVoLTM1IiwiMjAyMS4wNi4wNy4xNy40Ni40OV92ZWgtMzUiLCIyMDIxLjA2LjA3LjE3LjQ5LjA0X3ZlaC00NyIsIjIwMjEuMDYuMDcuMTkuNDMuMDBfdmVoLTM1IiwiMjAyMS4wNi4wNy4xOS41MS41Ml92ZWgtNDciLCIyMDIxLjA2LjA4LjEyLjAwLjE5X3ZlaC0zNSIsIjIwMjEuMDYuMDguMTMuMTQuNDlfdmVoLTQ3IiwiMjAyMS4wNi4wOC4xNC4xNC41MV92ZWgtMzUiLCIyMDIxLjA2LjA4LjE0LjU3LjA3X3ZlaC00NyIsIjIwMjEuMDYuMDguMTcuMjUuMDNfdmVoLTM1IiwiMjAyMS4wNi4wOC4xOC4xOS4xOF92ZWgtNDciLCIyMDIxLjA2LjA5LjEyLjA2LjM1X3ZlaC0zNSIsIjIwMjEuMDYuMDkuMTIuNTEuMzFfdmVoLTM1IiwiMjAyMS4wNi4wOS4xNC41OC41NV92ZWgtMzUiLCIyMDIxLjA2LjA5LjE4LjIzLjQzX3ZlaC0zNSIsIjIwMjEuMDYuMDkuMjAuMjYuMTFfdmVoLTM1IiwiMjAyMS4wNi4xNC4xMS40NC41Nl92ZWgtMzUiLCIyMDIxLjA2LjE0LjEzLjI3LjQyX3ZlaC0zNSIsIjIwMjEuMDYuMTQuMTYuMzIuMDlfdmVoLTM1IiwiMjAyMS4wNi4xNC4xOC4zMy40MV92ZWgtMzUiLCIyMDIxLjA2LjIzLjE0LjU4LjEzX3ZlaC0zNSIsIjIwMjEuMDYuMjMuMTYuNTQuMTlfdmVoLTM1IiwiMjAyMS4wNi4yMy4yMC4wMC4zNV92ZWgtMzUiLCIyMDIxLjA2LjIzLjIxLjU2LjI5X3ZlaC0zNSIsIjIwMjEuMDYuMjguMTMuNTMuMjZfdmVoLTI2IiwiMjAyMS4wNi4yOC4xMy41OS4zMl92ZWgtMzgiLCIyMDIxLjA2LjI4LjE0LjUxLjI4X3ZlaC0yNiIsIjIwMjEuMDYuMjguMTUuMDIuMDJfdmVoLTM4IiwiMjAyMS4wNi4yOC4xNi4yOS4xMV92ZWgtMzgiLCIyMDIxLjA2LjI4LjE2LjU3LjU5X3ZlaC0yNiIsIjIwMjEuMDYuMjguMjAuMjQuNDNfdmVoLTM4IiwiMjAyMS4wNi4yOC4yMC40Ny4xM192ZWgtMjYiLCIyMDIxLjA3LjA5LjAyLjQyLjUwX3ZlaC0zNSIsIjIwMjEuMDcuMDkuMTcuMDYuMzdfdmVoLTM1IiwiMjAyMS4wNy4wOS4yMC4yNi4wNl92ZWgtMzUiLCIyMDIxLjA3LjE2LjE2LjA4LjM1X3ZlaC0zNSIsIjIwMjEuMDcuMTYuMTguMTkuMjJfdmVoLTM1IiwiMjAyMS4wNy4xNi4yMC40NS4yOV92ZWgtMzUiLCIyMDIxLjA3LjI0LjAwLjM2LjU5X3ZlaC00NyIsIjIwMjEuMDcuMjQuMDMuMDEuMzlfdmVoLTQ3IiwiMjAyMS4wNy4yNC4xNS41NC4yMF92ZWgtNDciLCIyMDIxLjA3LjI0LjE2LjA3LjAzX3ZlaC0zNSIsIjIwMjEuMDcuMjQuMTguMDYuMzVfdmVoLTM1IiwiMjAyMS4wNy4yNC4yMC4wMi4yM192ZWgtNDciLCIyMDIxLjA3LjI0LjIwLjU4LjAwX3ZlaC0zNSIsIjIwMjEuMDcuMjQuMjIuNTIuMTZfdmVoLTM1IiwiMjAyMS4wNy4yNC4yMi41My4yMV92ZWgtNDciXX19" <<'TRAIN_COUNT'
"""Count registered train-only ego windows on 243. No model/cache/ledger output."""
import base64
from collections import Counter, defaultdict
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
TRAIN_SCENES = BASE / "data/scenarionet"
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


def main(plan):
    import h5py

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
    for root_id, items in sorted(scope.items()):
        pin = manifest_pins[root_id]
        manifest = json.loads(read_pinned(Path(pin["path"]), pin["sha256"], BASE))
        ids = {}
        for row in manifest["scenes"]:
            key = (str(row["scenario_id"]), row["recording_id"])
            require(key not in ids or ids[key] == row, "conflicting training scene identity")
            ids[key] = row
        by_record = defaultdict(list)
        for group, scenario, recording, day, block in items:
            by_record[scenario, recording, day, block].append(group)
        require(len({group for group, *_ in items}) == len(items), "duplicate training provenance group")
        with h5py.File(train_root(roots[root_id]), "r") as h5:
            for (scenario, recording, day, block), groups in by_record.items():
                entry = ids[scenario, recording]
                path = Path(entry["path"])
                require(len(path.relative_to(TRAIN_SCENES).parts) == 3 and path.parent.parent.name.startswith("train-"),
                        "scene not in a training batch")
                scene = decode(read_pinned(path, entry["sha256"], TRAIN_SCENES))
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
                    require(key not in windows[block], "duplicate eligible training anchor")
                    windows[block].add(key)
                    days[block].add(day)
                    recs[block].add(recording)
        print("TRAIN_ROOT_DONE", root_id, len(by_record), flush=True)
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
