@echo off
cd /d "%~dp0"
set "SZI_DATA_DIR=%~dp0data"
"%~dp0szi\szi.exe" %*
if errorlevel 1 pause
