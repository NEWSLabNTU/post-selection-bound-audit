$folder='cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29j/records'
Get-Content -LiteralPath "$folder/after.txt"
Get-Item -LiteralPath "$folder/before.txt","$folder/after.txt" | Select-Object Name,Length
