@echo off
setlocal EnableExtensions DisableDelayedExpansion
rem Entry point in the copied handoff directory. The original ZIP stays unchanged.
pushd "%~dp0" || exit /b 1
set "M31_HOME=%USERPROFILE%\M31-Windows11"
set "M31_ZIP_SHA=13a3cb9537694ddee97a9c7b8ff57c312879dfd6f069eeeb630014f434a477be"
set "M31_INDEX_SHA=699ef058282b08e843d4e7cb0e4eafea4cd160c566d0d4446057694b22bcf4f1"
powershell.exe -NoLogo -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; $zip=Join-Path (Get-Location) 'penrose-windows11.zip'; $out=$env:M31_HOME; if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $env:M31_ZIP_SHA) {throw 'Archive mismatch. Copy the matching launcher and ZIP again.'}; if (!(Test-Path -LiteralPath $out)) {$tmp=$out+'-'+[guid]::NewGuid().ToString('N'); Expand-Archive -LiteralPath $zip -DestinationPath $tmp -ErrorAction Stop; [IO.Directory]::Move($tmp,$out)}; $idx=Join-Path $out 'windows-inputs.json'; if ((Get-FileHash -LiteralPath $idx -Algorithm SHA256).Hash -ne $env:M31_INDEX_SHA) {throw 'Different release. Preserve the old M31-Windows11 directory under a new name.'}; $inventory=Get-Content -LiteralPath $idx -Raw -Encoding UTF8 | ConvertFrom-Json; foreach ($f in $inventory.files.PSObject.Properties) { $p=Join-Path $out $f.Name; if ((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash -ne $f.Value) {throw ('Changed input '+$f.Name)} }; Write-Host ('Verified local release in '+$out)"
if errorlevel 1 goto failed
popd
rem Transfer control without CALL, which would expand the command line twice.
"%M31_HOME%\Run-Windows.cmd" %*
:failed
popd
echo Release check failed. Preserve any old directory and read the first error.
exit /b 1
