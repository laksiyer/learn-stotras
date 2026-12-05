@echo off
cd /d "%~dp0"
python tools\import_gita_reader.py
if errorlevel 1 (
  echo Import failed. Existing practice and reading files are unchanged.
  echo See the error above.
) else (
  echo Import complete. Refresh the local Gita reader with Ctrl+F5.
)
pause
