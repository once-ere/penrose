---
title: "Run and verify all 27 notebooks on Windows 11"
author: "Penrose project   /   Local execution on the owner’s computer"
---

# What to copy

Use the two files Run-Windows.cmd and penrose-windows11.zip together in handoff. You can copy the whole project. You do not have to register a GitHub Actions runner or share credentials. Choose either the student or the research procedure. Both include installation, execution and recovery.

**W10 at f4e6980.** The release contains 27 Windows notebooks. The opening comments give the complete procedure twice, for students and for researchers. The remaining notebook data agree with Git revision 63749df. Two programs agreed on the 242 targets, comprising 138 examples and 104 counts of comparisons passed in finite checks.

**W03 at f4e6980.** The Windows edition ran on macOS with all 242 results verified. Native Windows execution remains NOT COMPUTED here. Only the run on your PC can provide that evidence.

## Check the copy before execution

In File Explorer open the copied handoff folder. Enter powershell in the address bar. Check both files after copying. Compare both 64-digit results with the second box in the same order, first the launcher and then the ZIP. Uppercase and lowercase letters are equivalent. Stop if either command fails or either result differs. The SHA-256 digest identifies the archive bytes. Obtain the launcher and ZIP from a trusted project copy. Matching a digest alone cannot authenticate their origin.

```powershell
(Get-FileHash -Algorithm SHA256 -LiteralPath .\Run-Windows.cmd).Hash.ToLowerInvariant()
(Get-FileHash -Algorithm SHA256 -LiteralPath .\penrose-windows11.zip).Hash.ToLowerInvariant()
```

```text
edf7210d0efa55f31d0d6bd2c9f19dd83f329ef1034e6be3f472aa3a800ad891
6ebc090169936afc456b26c2b941be010cce568992b853e0cf7444dba79aa5dd
```

**W12 at f4e6980.** PowerShell on macOS checked extraction into a directory with spaces, reuse and refusal of three damaged or mismatched inputs. The Windows command interpreter and the native Windows installation procedure were unavailable for testing here.

# Student 1. Install the programs

Your computer will do the calculations. A notebook contains cells. Each cell holds text or a small program. JupyterLab displays them in a browser. A kernel is the program that evaluates each code cell. Here the posim kernel sends expressions to the posim executable, a Rust program built from rustSolveIt. You can run every test without using the browser. A GitHub Actions runner would receive jobs from GitHub. This procedure starts the work locally.

1. Press Windows + I. In System, About, check for Windows 11 and an x64-based processor. Use a local disk and Internet access. The program checks whether the processor supports the required fused multiply-add operation. Use native Windows PowerShell. Do not use Linux, an ARM processor or a server edition.

2. At https://visualstudio.microsoft.com/downloads/ select Tools for Visual Studio and download Build Tools for Visual Studio. Run the installer, select Desktop development with C++, include the current x64 Microsoft C++ tools and Windows SDK (Software Development Kit), then Install. Restart if prompted. These tools link the compiled program. Omit components already installed.

3. Open Start, type Windows PowerShell and open it. Enter each command on its own line. Press Enter and wait for the prompt each time. Git downloads the Rust source. The program uv installs Python and the notebook software. Accept the installer terms if you agree. If winget is missing, install or update App Installer from Microsoft Store and reopen PowerShell.

```powershell
winget install --id Git.Git -e --source winget
winget install --id astral-sh.uv -e --source winget
```

4. At https://rust-lang.org/tools/install/ download the x64 Windows rustup-init.exe, run it and choose the default installation. If rustup is already installed, keep it. Close PowerShell. Open a new Windows PowerShell and run these commands. Require version output and the host x86_64-pc-windows-msvc.

```powershell
git --version
uv --version
rustup toolchain install stable-x86_64-pc-windows-msvc
rustup run stable-x86_64-pc-windows-msvc rustc -vV
rustup run stable-x86_64-pc-windows-msvc cargo --version
```

# Student 2. Copy and execute

5. Before copying, record both SHA-256 file digests on the trusted Mac. These strings identify the exact bytes. In Terminal run

```bash
cd /Users/nsh/Developer/github/penrose &&
shasum -a 256 handoff/Run-Windows.cmd handoff/penrose-windows11.zip
```

Copy the penrose folder or just its handoff folder to a local Windows folder you trust. Only Run-Windows.cmd and penrose-windows11.zip from the same handoff folder are needed together. Keep the ZIP closed. Ignore Mac environments and build directories. In File Explorer open handoff. Click the address bar, type powershell and press Enter. Use just one window. Check the final copy.

```powershell
(Get-FileHash -Algorithm SHA256 -LiteralPath .\Run-Windows.cmd).Hash.ToLowerInvariant()
(Get-FileHash -Algorithm SHA256 -LiteralPath .\penrose-windows11.zip).Hash.ToLowerInvariant()
```

Compare all 64 digits for each name with the Mac result. Uppercase and lowercase letters are equivalent. Stop on any error or difference. Keep the checked files unchanged. Only after both match run

```powershell
.\Run-Windows.cmd check
$LASTEXITCODE
```

6. After each launcher command, enter $LASTEXITCODE immediately. Continue only with 0. The launcher checks the ZIP, extracts it once into M31-Windows11 in your user folder, checks the files, installs Python 3.12 and the required packages in a separate environment and checks Windows and Rust. Require “Windows and input checks passed”. If a file is missing, open the correct folder and copy both files again.

7. Choose exactly one method. For automatic execution, run these commands. Wait for the prompt.

```powershell
.\Run-Windows.cmd resume
$LASTEXITCODE
```

For manual execution of a new session, run one line at a time. Check $LASTEXITCODE after each line. Use prepare only to start a new session. It moves earlier records aside. The program downloads the specified rustSolveIt source and compiles it before the kernel test.

```powershell
.\Run-Windows.cmd prepare
.\Run-Windows.cmd 1
.\Run-Windows.cmd 2
.\Run-Windows.cmd 3
.\Run-Windows.cmd 4
.\Run-Windows.cmd 5
.\Run-Windows.cmd 6
.\Run-Windows.cmd 7
.\Run-Windows.cmd 8
.\Run-Windows.cmd 9
.\Run-Windows.cmd collect
```

Each numbered command runs three notebooks. Group 1 runs files 01 through 03. Group 9 runs files 25 through 27. The program saves each completed group. A number printed in an old notebook is insufficient evidence. The computer has to produce the number again.

# Student 3. Verify and preserve the results

8. Require “PASS. Preserve” followed by a path and exit code 0 from resume or collect. Check the archive again and locate it. Require “Consistent Windows evidence for 27 notebooks and 242 values.” and exit code 0. Copy Windows-evidence.zip to a separate folder or the Mac. Keep it private. It contains numerical results, times, system and compiler information and file identifiers.

```powershell
.\Run-Windows.cmd review
$LASTEXITCODE
Get-Item -LiteralPath "$HOME\M31-Windows11\build\Windows-evidence.zip"
```

9. After an interruption, reopen the copied handoff folder in File Explorer. Type powershell in its address bar and press Enter. Save the first error. Check the Internet connection and free space. The status command lists records without checking the results. Resume runs missing groups and repeats collection. Require a new success message and check the archive.

```powershell
.\Run-Windows.cmd status
$LASTEXITCODE
.\Run-Windows.cmd resume
$LASTEXITCODE
.\Run-Windows.cmd review
$LASTEXITCODE
```

10. A separate process prepares the kernel, runs one group or collects the results. Each such process has 270 seconds. If it times out, close other applications and retry resume. If the compiler, release, files or records changed, close JupyterLab, preserve the entire M31-Windows11 folder under a new name and start a fresh check and resume. For a missing linker, repair the C++ workload. For an unsupported processor use a compatible PC. Keep the first error if the problem persists. Never report a failed run as successful.

11. Optional interactive work after verification uses practice copies. Run this command, keep PowerShell open and use the local browser address printed there. Keep its access token private.

```powershell
.\Run-Windows.cmd open
```

Menu names may vary by version. In JupyterLab open a file in notebooks/practice. Choose posim if prompted. Read the first cell. Use Shift + Enter to execute one cell or Run, Run All Cells to execute in order. Save only practice copies. Close JupyterLab with File, Shut Down or press Ctrl + C in PowerShell and confirm shutdown.

# Researcher 1. Install the programs

Run the Windows edition locally on the workstation. The controller starts a separate Jupyter kernel for each of 27 temporary notebook copies and evaluates the cells in order. The posim kernel sends expressions to the posim executable built from the rustSolveIt Rust source. No GitHub Actions runner, personal access token, remote login or background service is required.

1. Press Windows + I. In System, About, check for Windows 11 and an x64-based processor. Use a local disk and Internet access. The program checks whether the processor supports the required fused multiply-add operation. Use native Windows PowerShell. Do not use Linux, an ARM processor or a server edition.

2. At https://visualstudio.microsoft.com/downloads/ select Tools for Visual Studio and download Build Tools for Visual Studio. Run the installer, select Desktop development with C++, include the current x64 Microsoft C++ tools and Windows SDK (Software Development Kit), then Install. Restart if prompted. These tools link the compiled program. Omit components already installed.

3. Open Start, type Windows PowerShell and open it. Enter each command on its own line. Press Enter and wait for the prompt each time. Git downloads the Rust source. The program uv installs Python and the notebook software. Accept the installer terms if you agree. If winget is missing, install or update App Installer from Microsoft Store and reopen PowerShell.

```powershell
winget install --id Git.Git -e --source winget
winget install --id astral-sh.uv -e --source winget
```

4. At https://rust-lang.org/tools/install/ download the x64 Windows rustup-init.exe, run it and choose the default installation. If rustup is already installed, keep it. Close PowerShell. Open a new Windows PowerShell and run these commands. Require version output and the host x86_64-pc-windows-msvc.

```powershell
git --version
uv --version
rustup toolchain install stable-x86_64-pc-windows-msvc
rustup run stable-x86_64-pc-windows-msvc rustc -vV
rustup run stable-x86_64-pc-windows-msvc cargo --version
```

# Researcher 2. Copy and execute

5. Before copying, record both SHA-256 file digests on the trusted Mac. These strings identify the exact bytes. In Terminal run

```bash
cd /Users/nsh/Developer/github/penrose &&
shasum -a 256 handoff/Run-Windows.cmd handoff/penrose-windows11.zip
```

Copy the penrose folder or just its handoff folder to a local Windows folder you trust. Only Run-Windows.cmd and penrose-windows11.zip from the same handoff folder are needed together. Keep the ZIP closed. Ignore Mac environments and build directories. In File Explorer open handoff. Click the address bar, type powershell and press Enter. Use just one window. Check the final copy.

```powershell
(Get-FileHash -Algorithm SHA256 -LiteralPath .\Run-Windows.cmd).Hash.ToLowerInvariant()
(Get-FileHash -Algorithm SHA256 -LiteralPath .\penrose-windows11.zip).Hash.ToLowerInvariant()
```

Compare all 64 digits for each name with the Mac result. Uppercase and lowercase letters are equivalent. Stop on any error or difference. Keep the checked files unchanged. Only after both match run

```powershell
.\Run-Windows.cmd check
$LASTEXITCODE
```

6. After each launcher command, enter $LASTEXITCODE immediately. Continue only with 0. The launcher checks the ZIP, extracts it once into M31-Windows11 in your user folder, checks the files, installs Python 3.12 and the required packages in a separate environment and checks Windows and Rust. Require “Windows and input checks passed”. If a file is missing, open the correct folder and copy both files again.

7. Choose exactly one method. For automatic execution, run these commands. Wait for the prompt.

```powershell
.\Run-Windows.cmd resume
$LASTEXITCODE
```

For manual execution of a new session, run one line at a time. Check $LASTEXITCODE after each line. Use prepare only to start a new session. It moves earlier records aside. The program downloads the specified rustSolveIt source and compiles it before the kernel test.

```powershell
.\Run-Windows.cmd prepare
.\Run-Windows.cmd 1
.\Run-Windows.cmd 2
.\Run-Windows.cmd 3
.\Run-Windows.cmd 4
.\Run-Windows.cmd 5
.\Run-Windows.cmd 6
.\Run-Windows.cmd 7
.\Run-Windows.cmd 8
.\Run-Windows.cmd 9
.\Run-Windows.cmd collect
```

Group number n selects positions 3n minus 2 through 3n inclusive in filename order. The program clears stored outputs. It compares the computed values with the examples and the expected counts of comparisons in the finite checks. A second program checks the notebook metadata, the complete group records and the assembled archive.

# Researcher 3. Verify and preserve the results

8. Require “PASS. Preserve” followed by a path and exit code 0 from resume or collect. Check the archive again and locate it. Require “Consistent Windows evidence for 27 notebooks and 242 values.” and exit code 0. Copy Windows-evidence.zip to a separate folder or the Mac. Keep it private. It contains numerical results, times, system and compiler information and file identifiers.

```powershell
.\Run-Windows.cmd review
$LASTEXITCODE
Get-Item -LiteralPath "$HOME\M31-Windows11\build\Windows-evidence.zip"
```

9. After an interruption, reopen the copied handoff folder in File Explorer. Type powershell in its address bar and press Enter. Save the first error. Check the Internet connection and free space. The status command lists records without checking the results. Resume runs missing groups and repeats collection. Require a new success message and check the archive.

```powershell
.\Run-Windows.cmd status
$LASTEXITCODE
.\Run-Windows.cmd resume
$LASTEXITCODE
.\Run-Windows.cmd review
$LASTEXITCODE
```

10. A separate process prepares the kernel, runs one group or collects the results. Each such process has 270 seconds. If it times out, close other applications and retry resume. If the compiler, release, files or records changed, close JupyterLab, preserve the entire M31-Windows11 folder under a new name and start a fresh check and resume. For a missing linker, repair the C++ workload. For an unsupported processor use a compatible PC. Keep the first error if the problem persists. Never report a failed run as successful.

11. Optional interactive work after verification uses practice copies. Run this command, keep PowerShell open and use the local browser address printed there. Keep its access token private.

```powershell
.\Run-Windows.cmd open
```

Menu names may vary by version. In JupyterLab open a file in notebooks/practice. Choose posim if prompted. Read the first cell. Use Shift + Enter to execute one cell or Run, Run All Cells to execute in order. Save only practice copies. Close JupyterLab with File, Shut Down or press Ctrl + C in PowerShell and confirm shutdown.
