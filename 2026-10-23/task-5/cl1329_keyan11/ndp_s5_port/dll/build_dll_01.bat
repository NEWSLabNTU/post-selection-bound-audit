@echo off
rem PC only, research 11, 2026-12-22. Builds a Windows test stand-in of the compiled distance routine from the
rem unchanged source menu28.c (sha256 395f4d80...), for local invented-data checks only. It is never sent to a server.
rem No /openmp (every call in cl240_core passes threads=1), no fast-math, no FMA contraction (MSVC default /fp:precise).
setlocal
call "C:\Program Files\Microsoft Visual Studio\2022\Community\VC\Auxiliary\Build\vcvars64.bat" >nul
if errorlevel 1 exit /b 1
cd /d "%~dp0"
if exist menu28_win.dll (echo REFUSED: menu28_win.dll exists & exit /b 2)
copy /y "..\..\newnum\a03\r0\numeric_a03\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\menu28.c" menu28_src.c >nul
> menu28.def echo EXPORTS
>> menu28.def echo ade
cl /nologo /O2 /arch:AVX2 /fp:precise /LD menu28_src.c /Fe:menu28_win.dll /link /DEF:menu28.def
if errorlevel 1 exit /b 1
cl 2>&1 | findstr /i "version"
certutil -hashfile menu28_src.c SHA256
certutil -hashfile menu28_win.dll SHA256
dumpbin /nologo /exports menu28_win.dll | findstr /i " ade"
dumpbin /nologo /dependents menu28_win.dll | findstr /i ".dll"
