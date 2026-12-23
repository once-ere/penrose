@echo off
setlocal EnableExtensions DisableDelayedExpansion
rem Entry point in the copied handoff directory. The original ZIP stays unchanged.
pushd "%~dp0" || exit /b 1
set "M31_HOME=%USERPROFILE%\M31-Windows11"
set "M31_ZIP_SHA=6ebc090169936afc456b26c2b941be010cce568992b853e0cf7444dba79aa5dd"
set "M31_INDEX_SHA=9f5fd3f88cd610b4638e7bb2c0d9327a46814e32f61e8ccd48376e28d19f4a69"
powershell.exe -NoLogo -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; $zip=Join-Path (Get-Location) 'penrose-windows11.zip'; $out=$env:M31_HOME; if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $env:M31_ZIP_SHA) {throw 'Archive mismatch. Copy the matching launcher and ZIP again.'}; if (!(Test-Path -LiteralPath $out)) {$tmp=$out+'-'+[guid]::NewGuid().ToString('N'); Expand-Archive -LiteralPath $zip -DestinationPath $tmp -ErrorAction Stop; [IO.Directory]::Move($tmp,$out)}; $idx=Join-Path $out 'windows-inputs.json'; if ((Get-FileHash -LiteralPath $idx -Algorithm SHA256).Hash -ne $env:M31_INDEX_SHA) {throw 'Different release. Preserve the old M31-Windows11 directory under a new name.'}; $inventory=Get-Content -LiteralPath $idx -Raw -Encoding UTF8 | ConvertFrom-Json; foreach ($f in $inventory.files.PSObject.Properties) { $p=Join-Path $out $f.Name; if ((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash -ne $f.Value) {throw ('Changed input '+$f.Name)} }; Write-Host ('Verified local release in '+$out)"
if errorlevel 1 goto failed
popd
rem Transfer control without CALL, which would expand the command line twice.
"%M31_HOME%\Run-Windows.cmd" %*
:failed
popd
echo Release check failed. Preserve any old directory and read the first error.
exit /b 1
