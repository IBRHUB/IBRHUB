@echo off
title clean
echo cleaning temp files...
del /q /f /s "%temp%\*" >nul 2>&1
del /q /f /s "%windir%\Temp\*" >nul 2>&1
echo done
pause
