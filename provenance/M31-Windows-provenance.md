# M31  /  Windows verification

## Windows 11 execution status

### Native execution remains pending

*Cited / Local and GitHub inventories and project owner authorization in this session, 23 December 2026 / NOT COMPUTED*

The working computer runs macOS on Apple Silicon. Two checks of the penrose repository reported zero self-hosted runners. The owner authorized a separate Windows 11 runner as an exception to the local machine rule. The identity and connection for that runner have not yet been supplied. The requested native Windows 11 execution is NOT COMPUTED. None of the 27 files has a native pass recorded in this release.

### What failed deliberately

*Computed / W01 and W02 at e8b6a29*

On the Mac, the operating system check rejected the native preparation command. The comparison code also rejected an empty result, an extra result, a nonfinite number and an altered result. These are negative tests of the verification software. Windows-specific operating system and toolchain checks still require real Windows execution.

### A completed compatibility test

*Computed / W03 at e8b6a29. N06 at 17e1267*

The Windows source revision 266393f94aeae2f2bdc30c1062e0d3b69052a5ae was built locally for macOS. The 27 Windows edition files ran with fresh Jupyter kernels in nine groups of three. Each run discarded saved outputs before execution. The verifier compared 242 results to the notebook predictions and separately to the example table and finite comparison counts. All passed on macOS. The external comparison uses the same mathematical inputs.

### Repeat the macOS control

*Cited / Instructions. W03 result at e8b6a29*

```bash
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
gtimeout 250 python notebooks/author/windows_control.py
```

### Independent review of terminology

*Cited / Activity history, 23 December 2026 / NOT COMPUTED*

The reviewer /root/continuum_language required a distinction between a local build of the Windows source and execution under Windows 11. Compare the creation and follow-up events with the named reviewer. The separate reviewer /root/windows_record_text checked the wording against the ledger and identified the command language. Review activity is visible in the session and is not an execution certificate. A local arithmetic success cannot satisfy a native operating system requirement.

## Native test procedure and handoff

### Required environment

*Cited / Controller at e8b6a29 and platform prerequisites at 17e1267, Windows guide pp. 184 to 187 / NOT COMPUTED*

Use an authorized x64 Windows 11 workstation with native x64 Python, a processor supporting fused multiply-add, Git, uv, stable Microsoft-target Rust and Visual Studio C++ Build Tools with the Windows development kit. Work in a clean checkout of the requested revision. Use PowerShell in the project root. The controller queries [Win32_OperatingSystem](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-operatingsystem) and [IsWow64Process2](https://learn.microsoft.com/en-us/windows/win32/api/wow64apiset/nf-wow64apiset-iswow64process2) before launching kernels. Native results are NOT COMPUTED.

### Run each line as a separate stage and stop on any error

*Cited / PowerShell launcher and Python controller at e8b6a29 / Instructions. NOT COMPUTED*

```powershell
uv venv --python 3.12 build/m31-env
uv pip install --python .\build\m31-env\Scripts\python.exe -r notebooks/requirements.txt
.\notebooks\verify-windows11.ps1 prepare
.\notebooks\verify-windows11.ps1 1
.\notebooks\verify-windows11.ps1 2
.\notebooks\verify-windows11.ps1 3
.\notebooks\verify-windows11.ps1 4
.\notebooks\verify-windows11.ps1 5
.\notebooks\verify-windows11.ps1 6
.\notebooks\verify-windows11.ps1 7
.\notebooks\verify-windows11.ps1 8
.\notebooks\verify-windows11.ps1 9
.\notebooks\verify-windows11.ps1 collect
```

### What counts as a pass

*Cited / Verification procedure at e8b6a29 / NOT COMPUTED*

Each controlled invocation has a 270-second worker deadline. Preparation checks the engine and creates a dated session. A batch executes three temporary notebook copies. Collection checks complete membership, file digests, one consistent session and all reference values. A fresh preparation starts a separate session. A timeout or a missing batch must not be counted as a pass.

### Record to retain

*Cited / Verification procedure at e8b6a29 / NOT COMPUTED*

A successful collection should produce build/windows11/verified.json with operating system build, program versions, source revisions, file digests and values. Preserve that record with the runner log and review it before publishing any success. The generated build directory is excluded from Git. No native record has been generated here.
