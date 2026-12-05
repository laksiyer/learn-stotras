@echo off
setlocal
cd /d "%~dp0"
if not exist "library.html" goto missing
if not exist "index.html" goto missing
if exist "practice.html" goto existing
copy /b "index.html" "practice.html" >nul || goto failed
copy /y /b "library.html" "index.html" >nul || goto failed
echo Library is now the homepage. Your former index is preserved as practice.html.
goto done
:existing
 echo practice.html already exists. No files changed. Review it before replacing index.html.
 goto done
:missing
 echo Missing index.html or library.html. Place this BAT inside the repository.
 goto done
:failed
 echo Copy failed. Check the files before retrying.
:done
pause
