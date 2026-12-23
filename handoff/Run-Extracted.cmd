@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0" || exit /b 1
if not exist windows-inputs.json (
  echo Missing windows-inputs.json. Use the launcher in the copied handoff folder.
  exit /b 1
)
set "PYTHONUTF8=1"
set "PYTHONPATH="
set "PYTHONHOME="
set "VIRTUAL_ENV="
set "CARGO_TARGET_DIR="
set "CARGO_BUILD_TARGET="
set "RUSTFLAGS="
set "CARGO_ENCODED_RUSTFLAGS="
set "RUSTUP_TOOLCHAIN=stable-x86_64-pc-windows-msvc"
set "PY=build\m31-env\Scripts\python.exe"
for %%G in (uv.exe git.exe rustup.exe rustc.exe cargo.exe powershell.exe) do (
  where %%G >nul 2>&1
  if errorlevel 1 (
    echo Cannot find %%G. Complete installation and reopen PowerShell.
    exit /b 1
  )
)
if not exist "%PY%" (
  uv venv --python 3.12 build\m31-env
  if errorlevel 1 exit /b 1
)
uv pip install --python "%PY%" -r notebooks\requirements.txt
if errorlevel 1 exit /b 1
"%PY%" -X utf8 notebooks\transfer.py %*
exit /b %ERRORLEVEL%
