---
title: "Run all 27 Penrose notebooks on Windows 11"
author: "Local handoff for the Windows x64 edition"
---

# What you will run

This procedure uses your Windows computer directly. You do not need a GitHub Actions runner, remote access, a GitHub token or a Mac environment. Copy the archive penrose-windows11.zip from the handoff folder. It contains the 27 Windows notebooks, reference values, local figures, movies, fonts and verification programs. The installer downloads the Python packages and the fixed Rust source revision. Use an Internet connection and a trusted local folder.

**W10 at 8a9f1e4.** Two programs read the same reference data and agreed on all 242 expected values. Native Windows execution is NOT COMPUTED until the workstation completes the procedure.

## Choose a procedure

The student procedure and the research procedure are complete alternatives. Each includes the installation steps, the execution commands, the test for success and recovery from failure. You can run all nine groups automatically or enter one command per group. The verification procedure is designed to use temporary notebook copies.

## Before starting

Use an x64 Windows 11 PC with a processor that supports fused multiply-add. The check command tests this requirement. Use native Windows PowerShell. ARM emulation, Windows Subsystem for Linux, Windows Server and macOS are outside the supported configuration. Install software only on a computer where you have permission.

Keep the original ZIP file. Windows Explorer can display a ZIP like a folder. Verify the archive digest before extracting it. Run the launcher only in the extracted folder. Keep the folder name short. Do not copy a Mac virtual environment, a Mac build folder, Git credentials or private project notes.

## What to bring back

After success, copy build\Windows-evidence.zip to the Mac. It holds numerical results, the software versions, Windows build, input and executable digests and preparation time. Review the contents before sharing them. Keep this archive private until you decide to share it.

# Student procedure 1. Prepare Windows

A notebook is a document with text and instructions that a program runs. Rust builds the program called posim. Jupyter starts a new copy of that program for every notebook. The verification program compares its answers with the expected answers.

**1. Check the computer.** Open Start, Settings, System, About. Under Windows specifications check Windows 11. Under System type check for an x64-based processor and a 64-bit operating system. Keep an Internet connection. Use an account authorized to install development tools.

**2. Install the linker.** Visit https://visualstudio.microsoft.com/downloads/ and choose Build Tools for Visual Studio under Tools for Visual Studio. Run the installer. Select Desktop development with C++, the x64/x86 Microsoft C++ build tools and a Windows SDK. Choose Install. For an existing installation use Modify. Restart if requested.

**3. Install Git and uv.** Open Start, type PowerShell and open Windows PowerShell. Enter each command and press Enter. If winget is missing, install or update App Installer from Microsoft Store and reopen PowerShell. Skip a package already installed and working.

```powershell
winget install --id Git.Git -e --source winget
winget install --id astral-sh.uv -e
```

**4. Install Rust.** Visit https://rust-lang.org/tools/install/ and select the x64 rustup-init.exe installer. Run it and accept the standard installation. If rustup already works you can omit this installer. Close all terminal windows. Open a new Windows PowerShell and run these lines one at a time. A missing command means the installation needs attention before continuing.

```powershell
git --version
uv --version
rustup toolchain install stable-x86_64-pc-windows-msvc
rustup run stable-x86_64-pc-windows-msvc rustc -vV
rustup run stable-x86_64-pc-windows-msvc cargo --version
```

**5. Copy and check the archive.** Copy handoff\penrose-windows11.zip from the project to Downloads on the PC. Give it the exact filename shown. Open PowerShell. If your Downloads folder is elsewhere, use its actual location in each command. Run the first two lines. Compare the output with the 64 characters on the last line, ignoring letter case. Stop and recopy if they differ.

```powershell
Set-Location "$HOME\Downloads"
(Get-FileHash -Algorithm SHA256 .\penrose-windows11.zip).Hash
  # 2db5477af8736b25f133214cba96d859252f101542592eed69e743b7b9b8cec9
```

# Student procedure 2. Execute and verify

**6. Extract the archive.** In Windows PowerShell use an unused folder. If M31 already exists, replace M31 with M31new in every folder command. Use a local path. Stop if extraction fails. The extracted folder should contain Run-Windows.cmd.

```powershell
Set-Location "$HOME\Downloads"
Expand-Archive -LiteralPath .\penrose-windows11.zip -DestinationPath "$HOME\M31"
Set-Location "$HOME\M31"
.\Run-Windows.cmd check
$LASTEXITCODE
```

Wait for the Windows and input checks to pass and the number 0. A nonzero exit code means failure. The first run installs Python 3.12 and the pinned Jupyter packages in build\m31-env. This step checks the Windows build, x64 processor, Rust configuration and transfer contents. It does not run the notebooks.

**7. Run automatically.** In a new PowerShell window or the one already open, use the following commands. Leave the window open. The first preparation downloads rustSolveIt and builds posim. Expect nine groups of three notebooks. The computer runs the cells in order. There is no need to click them yourself.

```powershell
Set-Location "$HOME\M31"
.\Run-Windows.cmd resume
$LASTEXITCODE
Test-Path .\build\Windows-evidence.zip
```

**8. Confirm success.** Require a final PASS line naming Windows-evidence.zip, exit code 0 and True. The first PASS line about 27 notebooks and 242 results precedes a second reading of the results. Wait for the final archive. An old archive alone proves nothing about a later command.

**9. Save the evidence.** Open File Explorer. Enter the following command in PowerShell to display the result folder. Copy Windows-evidence.zip to removable storage or your chosen transfer location. Preserve the entire extracted directory until the evidence has been reviewed.

```powershell
explorer.exe "$HOME\M31\build"
```

For a separate verification from the extracted directory, run the commands below. They should report consistent evidence for 27 notebooks and 242 values. Keep the original ZIP and evidence together. The evidence describes a local run. Its contents do not authenticate a remote sender.

```powershell
Set-Location "$HOME\M31"
.\build\m31-env\Scripts\python.exe notebooks\review_windows.py build\Windows-evidence.zip
$LASTEXITCODE
```

# Student procedure 3. Individual stages and recovery

**Manual execution.** After installing the tools and extracting the ZIP into an unused M31 directory, open Windows PowerShell. Enter one line at a time. Each launcher command includes an exit code test. If you see an error, stop and keep the message. Use the numbered commands in place of an automatic run. Use prepare only to start a new session. It moves an existing session into a separate folder.

```powershell
Set-Location "$HOME\M31"
.\Run-Windows.cmd check; if ($LASTEXITCODE -ne 0) { throw "Stage check failed" }
.\Run-Windows.cmd prepare; if ($LASTEXITCODE -ne 0) { throw "Stage prepare failed" }
.\Run-Windows.cmd 1; if ($LASTEXITCODE -ne 0) { throw "Stage 1 failed" }
.\Run-Windows.cmd 2; if ($LASTEXITCODE -ne 0) { throw "Stage 2 failed" }
.\Run-Windows.cmd 3; if ($LASTEXITCODE -ne 0) { throw "Stage 3 failed" }
.\Run-Windows.cmd 4; if ($LASTEXITCODE -ne 0) { throw "Stage 4 failed" }
.\Run-Windows.cmd 5; if ($LASTEXITCODE -ne 0) { throw "Stage 5 failed" }
.\Run-Windows.cmd 6; if ($LASTEXITCODE -ne 0) { throw "Stage 6 failed" }
.\Run-Windows.cmd 7; if ($LASTEXITCODE -ne 0) { throw "Stage 7 failed" }
.\Run-Windows.cmd 8; if ($LASTEXITCODE -ne 0) { throw "Stage 8 failed" }
.\Run-Windows.cmd 9; if ($LASTEXITCODE -ne 0) { throw "Stage 9 failed" }
.\Run-Windows.cmd collect; if ($LASTEXITCODE -ne 0) { throw "Stage collect failed" }
$LASTEXITCODE
Test-Path .\build\Windows-evidence.zip
```

**Interrupted run.** Keep the same computer and extracted folder. Close any old instance of the launcher before continuing. Run these lines. The program skips recorded groups. Collection rechecks their membership, session, file digests and values. The controller starts a separate Python process for each preparation check, each group of three notebooks and final collection. It waits up to 270 seconds for each process. Initial installation, downloading and the first Rust compilation occur outside these limits. An incomplete group has no successful status.

```powershell
Set-Location "$HOME\M31"
.\Run-Windows.cmd resume
$LASTEXITCODE
Test-Path .\build\Windows-evidence.zip
```

**Failure.** Keep the command, the first error, the last lines of output and any numbered records. A linker error calls for the x64 C++ tools and Windows SDK. For download errors check Internet access and retry resume. For a changed notebook, corrupted record, changed compiler or mixed sessions, keep the old folder and extract the original ZIP into a new folder. Repeat the check and resume there. If the processor check fails, use a compatible Windows PC. Never edit an answer or a digest to obtain a pass.

**Optional viewing.** After collecting evidence, launch JupyterLab from the extracted folder. Select posim if prompted. Use Shift+Enter to run a cell. Make a separate copy before editing. Stop JupyterLab with Ctrl+C in PowerShell and confirm shutdown. Keep the displayed access token private.

```powershell
Set-Location "$HOME\M31"
.\build\m31-env\Scripts\python.exe notebooks\lab.py windows 01-evidence.ipynb
```

# Research procedure 1. Prepare Windows

The release uses a native x86-64 Microsoft Rust target with fused multiply-add, a private Python 3.12 environment and a posim kernel. The controller launches one kernel per notebook, discards saved output and compares finite numerical values to two sets of targets.

**1. Check the computer.** Open Start, Settings, System, About. Under Windows specifications check Windows 11. Under System type check for an x64-based processor and a 64-bit operating system. Keep an Internet connection. Use an account authorized to install development tools.

**2. Install the linker.** Visit https://visualstudio.microsoft.com/downloads/ and choose Build Tools for Visual Studio under Tools for Visual Studio. Run the installer. Select Desktop development with C++, the x64/x86 Microsoft C++ build tools and a Windows SDK. Choose Install. For an existing installation use Modify. Restart if requested.

**3. Install Git and uv.** Open Start, type PowerShell and open Windows PowerShell. Enter each command and press Enter. If winget is missing, install or update App Installer from Microsoft Store and reopen PowerShell. Skip a package already installed and working.

```powershell
winget install --id Git.Git -e --source winget
winget install --id astral-sh.uv -e
```

**4. Install Rust.** Visit https://rust-lang.org/tools/install/ and select the x64 rustup-init.exe installer. Run it and accept the standard installation. If rustup already works you can omit this installer. Close all terminal windows. Open a new Windows PowerShell and run these lines one at a time. A missing command means the installation needs attention before continuing.

```powershell
git --version
uv --version
rustup toolchain install stable-x86_64-pc-windows-msvc
rustup run stable-x86_64-pc-windows-msvc rustc -vV
rustup run stable-x86_64-pc-windows-msvc cargo --version
```

**5. Copy and check the archive.** Copy handoff\penrose-windows11.zip from the project to Downloads on the PC. Give it the exact filename shown. Open PowerShell. If your Downloads folder is elsewhere, use its actual location in each command. Run the first two lines. Compare the output with the 64 characters on the last line, ignoring letter case. Stop and recopy if they differ.

```powershell
Set-Location "$HOME\Downloads"
(Get-FileHash -Algorithm SHA256 .\penrose-windows11.zip).Hash
  # 2db5477af8736b25f133214cba96d859252f101542592eed69e743b7b9b8cec9
```

# Research procedure 2. Execute and verify

**6. Extract the archive.** In Windows PowerShell use an unused folder. If M31 already exists, replace M31 with M31new in every folder command. Use a local path. Stop if extraction fails. The extracted folder should contain Run-Windows.cmd.

```powershell
Set-Location "$HOME\Downloads"
Expand-Archive -LiteralPath .\penrose-windows11.zip -DestinationPath "$HOME\M31"
Set-Location "$HOME\M31"
.\Run-Windows.cmd check
$LASTEXITCODE
```

Wait for the Windows and input checks to pass and the number 0. A nonzero exit code means failure. The first run installs Python 3.12 and the pinned Jupyter packages in build\m31-env. This step checks the Windows build, x64 processor, Rust configuration and transfer contents. It does not run the notebooks.

**7. Run automatically.** In a new PowerShell window or the one already open, use the following commands. Leave the window open. The first preparation downloads rustSolveIt and builds posim. Expect nine groups of three notebooks. Each group runs in a separate worker process. Only successful groups produce a numbered result record.

```powershell
Set-Location "$HOME\M31"
.\Run-Windows.cmd resume
$LASTEXITCODE
Test-Path .\build\Windows-evidence.zip
```

**8. Confirm success.** Require a final PASS line naming Windows-evidence.zip, exit code 0 and True. The first PASS line about 27 notebooks and 242 results precedes a second reading of the results. Wait for the final archive. An old archive alone proves nothing about a later command.

**9. Save the evidence.** Open File Explorer. Enter the following command in PowerShell to display the result folder. Copy Windows-evidence.zip to removable storage or your chosen transfer location. Preserve the entire extracted directory until the evidence has been reviewed.

```powershell
explorer.exe "$HOME\M31\build"
```

For a separate verification from the extracted directory, run the commands below. They should report consistent evidence for 27 notebooks and 242 values. Keep the original ZIP and evidence together. The evidence describes a local run. Its contents do not authenticate a remote sender.

```powershell
Set-Location "$HOME\M31"
.\build\m31-env\Scripts\python.exe notebooks\review_windows.py build\Windows-evidence.zip
$LASTEXITCODE
```

# Research procedure 3. Individual stages and recovery

**Manual execution.** After installing the tools and extracting the ZIP into an unused M31 directory, open Windows PowerShell. Enter one line at a time. Each launcher command includes an exit code test. If you see an error, stop and keep the message. Use the numbered commands in place of an automatic run. Use prepare only to start a new session. It moves an existing session into a separate folder.

```powershell
Set-Location "$HOME\M31"
.\Run-Windows.cmd check; if ($LASTEXITCODE -ne 0) { throw "Stage check failed" }
.\Run-Windows.cmd prepare; if ($LASTEXITCODE -ne 0) { throw "Stage prepare failed" }
.\Run-Windows.cmd 1; if ($LASTEXITCODE -ne 0) { throw "Stage 1 failed" }
.\Run-Windows.cmd 2; if ($LASTEXITCODE -ne 0) { throw "Stage 2 failed" }
.\Run-Windows.cmd 3; if ($LASTEXITCODE -ne 0) { throw "Stage 3 failed" }
.\Run-Windows.cmd 4; if ($LASTEXITCODE -ne 0) { throw "Stage 4 failed" }
.\Run-Windows.cmd 5; if ($LASTEXITCODE -ne 0) { throw "Stage 5 failed" }
.\Run-Windows.cmd 6; if ($LASTEXITCODE -ne 0) { throw "Stage 6 failed" }
.\Run-Windows.cmd 7; if ($LASTEXITCODE -ne 0) { throw "Stage 7 failed" }
.\Run-Windows.cmd 8; if ($LASTEXITCODE -ne 0) { throw "Stage 8 failed" }
.\Run-Windows.cmd 9; if ($LASTEXITCODE -ne 0) { throw "Stage 9 failed" }
.\Run-Windows.cmd collect; if ($LASTEXITCODE -ne 0) { throw "Stage collect failed" }
$LASTEXITCODE
Test-Path .\build\Windows-evidence.zip
```

**Interrupted run.** Keep the same computer and extracted folder. Close any old instance of the launcher before continuing. Run these lines. The program skips recorded groups. Collection rechecks their membership, session, file digests and values. The controller starts a separate Python process for each preparation check, each group of three notebooks and final collection. It waits up to 270 seconds for each process. Initial installation, downloading and the first Rust compilation occur outside these limits. An incomplete group has no successful status.

```powershell
Set-Location "$HOME\M31"
.\Run-Windows.cmd resume
$LASTEXITCODE
Test-Path .\build\Windows-evidence.zip
```

**Failure.** Keep the command, the first error, the last lines of output and any numbered records. A linker error calls for the x64 C++ tools and Windows SDK. For download errors check Internet access and retry resume. For a changed notebook, corrupted record, changed compiler or mixed sessions, keep the old folder and extract the original ZIP into a new folder. Repeat the check and resume there. If the processor check fails, use a compatible Windows PC. Never edit an answer or a digest to obtain a pass.

**Optional viewing.** After collecting evidence, launch JupyterLab from the extracted folder. Select posim if prompted. Use Shift+Enter to run a cell. Make a separate copy before editing. Stop JupyterLab with Ctrl+C in PowerShell and confirm shutdown. Keep the displayed access token private.

```powershell
Set-Location "$HOME\M31"
.\build\m31-env\Scripts\python.exe notebooks\lab.py windows 01-evidence.ipynb
```
