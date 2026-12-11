@echo off
chcp 65001 >nul
setlocal

set "SOURCE=C:\Users\12254\Documents\Codex"
set "TARGET=D:\Codex"
set "BACKUP=C:\Users\12254\Documents\Codex-before-D-redirect"

echo 正在把 Codex 输出根目录重定向到 D 盘...

echo 正在结束仍占用目录的 Codex 后台进程...
taskkill /F /IM ChatGPT.exe /T >nul 2>&1
taskkill /F /IM codex.exe /T >nul 2>&1
taskkill /F /IM codex-code-mode-host.exe /T >nul 2>&1
taskkill /F /IM codex-computer-use-swift.exe /T >nul 2>&1
timeout /t 3 /nobreak >nul

if not exist "%TARGET%\" (
  echo [失败] 找不到 %TARGET%
  goto :fail
)

if exist "%BACKUP%\" (
  echo [失败] 备份目录已存在：%BACKUP%
  echo 请不要手工删除它；把这个提示发给 Codex 处理。
  goto :fail
)

move "%SOURCE%" "%BACKUP%" >nul
if errorlevel 1 (
  echo [失败] 无法移动原目录。请彻底退出 Codex 后再双击本文件。
  goto :fail
)

mklink /J "%SOURCE%" "%TARGET%" >nul
if errorlevel 1 (
  echo [失败] 无法建立目录联接，正在恢复原目录...
  move "%BACKUP%" "%SOURCE%" >nul
  goto :fail
)

echo [成功] %SOURCE%
echo        现在指向 %TARGET%
echo.
echo 原目录保留在：%BACKUP%
echo 请先保留该备份；确认新任务正常写入 D 盘后再考虑清理。
echo.
pause
exit /b 0

:fail
echo.
pause
exit /b 1
