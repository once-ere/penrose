# Penrose  /  M31 with rustSolveIt

Explore the M31 project with 27 executable lessons. Start with the geometry of space and time, test the proposed dark spinor model and examine how the evidence changes from a calculation with finitely many modes to a question about a quantum field.

Choose the operating system you are using and the explanation you prefer. Each route installs the software, opens a worked example and checks its result. The example uses 19-gauge.ipynb. Replace that filename with any entry in the catalogue to open a different lesson.

| Platform | Research physicist | High school student |
|---|---|---|
| macOS on Apple Silicon | [Install and run](#macos-research) | [Install and run](#macos-student) |
| Windows 11 x86-64 | [Install and run](#windows-research) | [Install and run](#windows-student) |
| Ubuntu Linux | [Install and run](#ubuntu-research) | [Install and run](#ubuntu-student) |

Each edition contains 138 worked evaluations and all 104 reconstructed program checks. Lessons 02 through 09 include the detailed arithmetic cells. Expand a folded cell to inspect the operations. A graph and its ten-second movie retain the original samples after an edit.

Python starts JupyterLab. Its posim kernel forwards cell commands to a persistent rustSolveIt process. Enter the demonstration expressions in notebook cells and installation commands in a terminal. All editions use the same mathematical inputs.

All editions ran on Apple Silicon using their own source trees. The Ubuntu edition also ran on Ubuntu Arm Linux. The Windows edition passed compilation checks for the Windows target.

A native Windows 11 run was outside the original verification. Its result is NOT COMPUTED here.

Treat model assumptions separately from measured properties of nature. A finite test establishes its stated case. A full interacting continuum vacuum is NOT COMPUTED by the lessons.

Verification records  /  N02 f3a076a, N04 117a9c6, N05 86aa73c, N06 and N07 17e1267

Guide sources  /  Installation and execution text N07 at 17e1267, pages 76 to 79, 184 to 187 and 292 to 295

Diagram evidence  /  DG05 6269e3f and diagram 0ce7e1d

![Six rotations of a dark spinor](notebooks/media/19-gauge-diagram.png)

## Lesson catalogue

| Filename | Experiment | Video |
|---|---|---|
| 01-evidence.ipynb | Testing a reported count | [Play](notebooks/media/01-evidence.mp4) |
| 02-events.ipynb | What can a light signal reach? | [Play](notebooks/media/02-events.mp4) |
| 03-quaternions.ipynb | A product in one quaternion plane | [Play](notebooks/media/03-quaternions.mp4) |
| 04-octonions.ipynb | Changing the parentheses | [Play](notebooks/media/04-octonions.mp4) |
| 05-division.ipynb | A component of the inverse | [Play](notebooks/media/05-division.mp4) |
| 06-rotations.ipynb | A spinor returns after two turns | [Play](notebooks/media/06-rotations.mp4) |
| 07-boosts.ipynb | Changing the observer | [Play](notebooks/media/07-boosts.mp4) |
| 08-spinors.ipynb | Two signs of the energy | [Play](notebooks/media/08-spinors.mp4) |
| 09-bosons.ipynb | The last state changes the trace | [Play](notebooks/media/09-bosons.mp4) |
| 10-dark-spinor.ipynb | Four occupations and one contact term | [Play](notebooks/media/10-dark-spinor.mp4) |
| 11-connection.ipynb | The sign in the connection law | [Play](notebooks/media/11-connection.mp4) |
| 12-collapse.ipynb | A marginal sphere during contraction | [Play](notebooks/media/12-collapse.mp4) |
| 13-twistors.ipynb | When do two incidence lines meet? | [Play](notebooks/media/13-twistors.mp4) |
| 14-curvature.ipynb | Tidal curvature near a mass | [Play](notebooks/media/14-curvature.mp4) |
| 15-trapping.ipynb | A change of sign at the horizon | [Play](notebooks/media/15-trapping.mp4) |
| 16-focusing.ipynb | Light rays approach a focal point | [Play](notebooks/media/16-focusing.mp4) |
| 17-kasner.ipynb | One direction expands as time decreases | [Play](notebooks/media/17-kasner.mp4) |
| 18-volume.ipynb | The homogeneous cell contracts | [Play](notebooks/media/18-volume.mp4) |
| 19-gauge.ipynb | Six rotations of a dark spinor | [Play](notebooks/media/19-gauge.mp4) |
| 20-exchange.ipynb | Exchange weakens with distance | [Play](notebooks/media/20-exchange.mp4) |
| 21-link.ipynb | The allowed flux on one link | [Play](notebooks/media/21-link.mp4) |
| 22-minimum.ipynb | A section through the two minima | [Play](notebooks/media/22-minimum.mp4) |
| 23-selection.ipynb | Does the second field lower the energy? | [Play](notebooks/media/23-selection.mp4) |
| 24-dynamics.ipynb | Damping removes mechanical energy | [Play](notebooks/media/24-dynamics.mp4) |
| 25-quantum.ipynb | A limit on radial fluctuations | [Play](notebooks/media/25-quantum.mp4) |
| 26-spectrum.ipynb | Where is the squared radius concentrated? | [Play](notebooks/media/26-spectrum.mp4) |
| 27-audit.ipynb | Energy balance is one accuracy test | [Play](notebooks/media/27-audit.mp4) |

Catalogue evidence  /  N04 117a9c6 and 22cc703, N06 17e1267

<a id="macos-research"></a>

## macOS on Apple Silicon for the research physicist

### Installation

This is the research route. Use an internet connection and credentials with read access to both GitHub repositories. The launcher verifies the requested source revision before compilation.

#### 1. Install the required tools

In Terminal install Apple's Command Line Tools for Git and the linker. Complete the dialog or keep the existing tools. Install uv and the stable Rust toolchain from their official installers. Reopen Terminal to refresh the search path. Omit installers for working tools.

```
xcode-select --install
curl -LsSf https://astral.sh/uv/install.sh | sh
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
```

#### 2. Obtain the project

Check the executables in a fresh shell. For a new checkout create the parent directory and clone the project. For an existing checkout use the final directory command alone.

```
git --version
uv --version
cargo --version
mkdir -p "$HOME/Developer/github"
cd "$HOME/Developer/github"
git clone https://github.com/once-ere/penrose.git penrose
cd "$HOME/Developer/github/penrose"
```

#### 3. Prepare one private environment

On first installation create an isolated Python 3.12 environment, install the pinned Jupyter packages and test the selected kernel. The launcher fetches a fixed source revision, builds posim with Cargo and writes a private kernelspec with explicit interpreter and binary paths.

```
uv venv --python 3.12 build/m31-env
uv pip install --python build/m31-env/bin/python -r notebooks/requirements.txt
build/m31-env/bin/python notebooks/lab.py macos --check
```

Look for the posim test result 2 + 3 = 5. For a working installation keep the environment. Keep the build folder for later sessions.

The launcher uses Source Code Pro. In rustSolveIt the character after e is a capital I. Compare I, l and 1. The local profile keeps this setting on each launch.

If Git asks you to sign in, use the authentication window for an account with repository access. Never put a password or access token in a notebook.

### Execution

#### 4. Open the notebook

JupyterLab is the browser interface. The posim kernel forwards commands to a persistent Rust process. Leave the shell running. Open the private local URL printed by JupyterLab if no browser appears. Do not share its access token.

```
cd "$HOME/Developer/github/penrose"
build/m31-env/bin/python notebooks/lab.py macos 19-gauge.ipynb
```

The file is notebooks/macos/19-gauge.ipynb. If JupyterLab opens a file browser, double-click that file under notebooks and macos.

#### 5. Make a prediction and run it

Select posim (physical_object). Collapse the initial cell using its left margin to see the lesson. The initial code cell consists of # comments. Its shell commands are installation text only. Use Shift+Enter to execute each cell in order. The first computational cell defines the function and calls it. Compare its value with the prediction.

```
exponentvalue(1,(-1),1)
```

Expected first numerical value, rounded if necessary, is 1. The next call is

```
exponentvalue((-1),1,1)
```

Predict the second value and vary a single parameter in a copy saved with File > Save Notebook As. Record the changed input and compare with the stated model. The archived graph and movie use the original samples. Re-executing cells changes the numerical outputs only.

#### 6. Read the graph and play the video

Use the axis titles and fixed inputs printed on the graph. Follow the marker through the samples. Open notebooks/media/19-gauge.mp4 in the system video player. The adjacent file with extension .csv contains the plotted values.

#### 7. Restart, check and close

Choose Kernel > Restart Kernel and Run All Cells to eliminate prior definitions. Save the copy with Command+S. Close the browser tab and interrupt the server with Ctrl+C in its terminal. Confirm shutdown. Check the original against its recorded predictions in a fresh kernel with these commands.

```
cd "$HOME/Developer/github/penrose"
build/m31-env/bin/python notebooks/lab.py macos 19-gauge.ipynb --verify
```

A successful check ends with PASS. If a name is unknown, run the definition cell again. A Python syntax error usually means the wrong kernel. Select posim. If it is missing, close the server and launch with the printed command. For a download error check GitHub access and the capital I in rustSolveIt. For a linker error finish the platform tools installation and reopen the terminal.

Rust source selected by the launcher

```
https://github.com/once-ere/rustSolveIt_macos-silicon_SUNDIALS_7_8_0.git
f656982a9eed262f5d99a7dba1753f3f19171f87
```

<a id="macos-student"></a>

## macOS on Apple Silicon for the high school student

### Installation

This is the student route. You need an internet connection, permission to install programs and read access to both GitHub repositories. Use an existing tool if it already works.

#### 1. Install the required tools

Open Terminal from Applications > Utilities. A terminal reads written commands. Type one line at a time and press Return. First ask Apple to install the tools that include Git and link the Rust program. Finish the installer before continuing.

```
xcode-select --install
```

If already installed, keep them. Install uv to obtain Python and rustup to obtain Rust. Read the installer prompts, choose the default stable Rust toolchain and reopen Terminal after both finish.

```
curl -LsSf https://astral.sh/uv/install.sh | sh
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
```

#### 2. Obtain the project

Git copies the project onto your computer. In a new terminal check the tools. Each should print a version. For a first copy, make a folder, enter it and download the project. If this version of penrose already exists, skip the clone and use the last line.

```
git --version
uv --version
cargo --version
mkdir -p "$HOME/Developer/github"
cd "$HOME/Developer/github"
git clone https://github.com/once-ere/penrose.git penrose
cd "$HOME/Developer/github/penrose"
```

#### 3. Prepare one private environment

Run these lines inside penrose on first installation. If the environment already works, run just the last test. The first creates a separate home for Python 3.12. The next installs JupyterLab there. The final line downloads and builds the selected Rust program. The first build can take time.

```
uv venv --python 3.12 build/m31-env
uv pip install --python build/m31-env/bin/python -r notebooks/requirements.txt
build/m31-env/bin/python notebooks/lab.py macos --check
```

Look for the posim test result 2 + 3 = 5. For a working installation keep the environment. Keep the build folder for later sessions.

The launcher uses Source Code Pro. In rustSolveIt the character after e is a capital I. Compare I, l and 1. The local profile keeps this setting on each launch.

If Git asks you to sign in, use the authentication window for an account with repository access. Never put a password or access token in a notebook.

### Execution

#### 4. Open the notebook

A notebook is a page of cells. A cell holds words or code. The kernel runs code and remembers definitions. JupyterLab is the application in your browser that displays these cells. Keep the terminal open. If the browser stays closed, use the local address the terminal prints. Keep the private login token to yourself.

```
cd "$HOME/Developer/github/penrose"
build/m31-env/bin/python notebooks/lab.py macos 19-gauge.ipynb
```

The file is notebooks/macos/19-gauge.ipynb. If JupyterLab opens a file browser, double-click that file under notebooks and macos.

#### 5. Make a prediction and run it

Choose posim (physical_object) if asked for a kernel. The top cell contains comments. In this cell each line begins with # and is a comment. The terminal commands in those comments belong in the terminal. Click a cell and press Shift+Enter to run it and move down. Read the question before running the next example. The first calculation defines a function and calls it in the same cell. If the top cell takes up the screen, click its left margin to collapse it.

```
exponentvalue(1,(-1),1)
```

Expected first numerical value, rounded if necessary, is 1. The next call is

```
exponentvalue((-1),1,1)
```

Predict the second answer. Run the second call and explain the difference. Make a copy with File > Save Notebook As before editing. Try replacing the first call with the second. The definition must run first. The pictures and saved movie show the original data and stay fixed when you edit numbers.

#### 6. Read the graph and play the video

Use the axis titles and fixed inputs printed on the graph. Follow the marker through the samples. Open notebooks/media/19-gauge.mp4 in the system video player. The adjacent file with extension .csv contains the plotted values.

#### 7. Restart, check and close

To start over choose Kernel > Restart Kernel and Run All Cells. A result saved earlier can belong to older code. Save your own copy with Command+S. Close the tab and press Ctrl+C in the terminal, then confirm shutdown. For a fresh check of the distributed file run these lines.

```
cd "$HOME/Developer/github/penrose"
build/m31-env/bin/python notebooks/lab.py macos 19-gauge.ipynb --verify
```

A successful check ends with PASS. If a name is unknown, run the definition cell again. A Python syntax error usually means the wrong kernel. Select posim. If it is missing, close the server and launch with the printed command. For a download error check GitHub access and the capital I in rustSolveIt. For a linker error finish the platform tools installation and reopen the terminal.

Rust source selected by the launcher

```
https://github.com/once-ere/rustSolveIt_macos-silicon_SUNDIALS_7_8_0.git
f656982a9eed262f5d99a7dba1753f3f19171f87
```

<a id="windows-research"></a>

## Windows 11 x86-64 for the research physicist

### Installation

This is the research route. Use an internet connection and credentials with read access to both GitHub repositories. The launcher verifies the requested source revision before compilation.

#### 1. Install the required tools

Use native PowerShell and an x86-64 processor with fused multiply-add. Install Visual Studio Build Tools at https://visualstudio.microsoft.com/downloads/ with Desktop development with C++, x64 MSVC tools and Windows SDK. Install Git, uv and stable Rust with winget. Reopen PowerShell. Omit installed tools.

```
winget install -e --id Git.Git
winget install -e --id astral-sh.uv
winget install -e --id Rustlang.Rustup
```

This sets the default Rust toolchain for your account. Run it in the reopened PowerShell only if the installed Rust toolchain is unsuitable.

```
rustup default stable-x86_64-pc-windows-msvc
```

Check the native Rust configuration. Require x86_64 and fma before running the Windows build.

```
rustc --print cfg -C target-cpu=native | Select-String 'target_arch=|target_feature="fma"'
```

#### 2. Obtain the project

Check the executables in a fresh shell. For a new checkout create the parent directory and clone the project. For an existing checkout use the final directory command alone.

```
git --version
uv --version
cargo --version
New-Item -ItemType Directory -Force "$HOME\Developer\github"
Set-Location "$HOME\Developer\github"
git clone https://github.com/once-ere/penrose.git penrose
Set-Location "$HOME\Developer\github\penrose"
```

#### 3. Prepare one private environment

On first installation create an isolated Python 3.12 environment, install the pinned Jupyter packages and test the selected kernel. The launcher fetches a fixed source revision, builds posim with Cargo and writes a private kernelspec with explicit interpreter and binary paths.

```
uv venv --python 3.12 build/m31-env
uv pip install --python .\build\m31-env\Scripts\python.exe -r notebooks/requirements.txt
.\build\m31-env\Scripts\python.exe notebooks/lab.py windows --check
```

Look for the posim test result 2 + 3 = 5. For a working installation keep the environment. Keep the build folder for later sessions.

The launcher uses Source Code Pro. In rustSolveIt the character after e is a capital I. Compare I, l and 1. The local profile keeps this setting on each launch.

If Git asks you to sign in, use the authentication window for an account with repository access. Never put a password or access token in a notebook.

### Execution

#### 4. Open the notebook

JupyterLab is the browser interface. The posim kernel forwards commands to a persistent Rust process. Leave the shell running. Open the private local URL printed by JupyterLab if no browser appears. Do not share its access token.

```
Set-Location "$HOME\Developer\github\penrose"
.\build\m31-env\Scripts\python.exe notebooks/lab.py windows 19-gauge.ipynb
```

The file is notebooks/windows/19-gauge.ipynb. If JupyterLab opens a file browser, double-click that file under notebooks and windows.

#### 5. Make a prediction and run it

Select posim (physical_object). Collapse the initial cell using its left margin to see the lesson. The initial code cell consists of # comments. Its shell commands are installation text only. Use Shift+Enter to execute each cell in order. The first computational cell defines the function and calls it. Compare its value with the prediction.

```
exponentvalue(1,(-1),1)
```

Expected first numerical value, rounded if necessary, is 1. The next call is

```
exponentvalue((-1),1,1)
```

Predict the second value and vary a single parameter in a copy saved with File > Save Notebook As. Record the changed input and compare with the stated model. The archived graph and movie use the original samples. Re-executing cells changes the numerical outputs only.

#### 6. Read the graph and play the video

Use the axis titles and fixed inputs printed on the graph. Follow the marker through the samples. Open notebooks/media/19-gauge.mp4 in the system video player. The adjacent file with extension .csv contains the plotted values.

#### 7. Restart, check and close

Choose Kernel > Restart Kernel and Run All Cells to eliminate prior definitions. Save the copy with Ctrl+S. Close the browser tab and interrupt the server with Ctrl+C in its terminal. Confirm shutdown. Check the original against its recorded predictions in a fresh kernel with these commands.

```
Set-Location "$HOME\Developer\github\penrose"
.\build\m31-env\Scripts\python.exe notebooks/lab.py windows 19-gauge.ipynb --verify
```

A successful check ends with PASS. If a name is unknown, run the definition cell again. A Python syntax error usually means the wrong kernel. Select posim. If it is missing, close the server and launch with the printed command. For a download error check GitHub access and the capital I in rustSolveIt. For a linker error finish the platform tools installation and reopen the terminal.

Rust source selected by the launcher

```
https://github.com/once-ere/rustSolveIt_Win11_SUNDIALS_7_8_0.git
266393f94aeae2f2bdc30c1062e0d3b69052a5ae
```

<a id="windows-student"></a>

## Windows 11 x86-64 for the high school student

### Installation

This is the student route. You need an internet connection, permission to install programs and read access to both GitHub repositories. Use an existing tool if it already works.

#### 1. Install the required tools

Open Windows Terminal and choose PowerShell. Use a computer with an x86-64 processor supporting fused multiply-add. Install Visual Studio Build Tools from https://visualstudio.microsoft.com/downloads/ with Desktop development with C++, the x64 compiler and Windows SDK. These let Rust link a program. Then run one line at a time. Accept prompts. Choose the default Rust installer settings and reopen PowerShell.

```
winget install -e --id Git.Git
winget install -e --id astral-sh.uv
winget install -e --id Rustlang.Rustup
```

After reopening PowerShell check the processor before building. The result must include both x86_64 and fma. If either is missing, stop before launching the program and use a supported computer.

```
rustc --print cfg -C target-cpu=native | Select-String 'target_arch=|target_feature="fma"'
```

#### 2. Obtain the project

Git copies the project onto your computer. In a new terminal check the tools. Each should print a version. For a first copy, make a folder, enter it and download the project. If this version of penrose already exists, skip the clone and use the last line.

```
git --version
uv --version
cargo --version
New-Item -ItemType Directory -Force "$HOME\Developer\github"
Set-Location "$HOME\Developer\github"
git clone https://github.com/once-ere/penrose.git penrose
Set-Location "$HOME\Developer\github\penrose"
```

#### 3. Prepare one private environment

Run these lines inside penrose on first installation. If the environment already works, run just the last test. The first creates a separate home for Python 3.12. The next installs JupyterLab there. The final line downloads and builds the selected Rust program. The first build can take time.

```
uv venv --python 3.12 build/m31-env
uv pip install --python .\build\m31-env\Scripts\python.exe -r notebooks/requirements.txt
.\build\m31-env\Scripts\python.exe notebooks/lab.py windows --check
```

Look for the posim test result 2 + 3 = 5. For a working installation keep the environment. Keep the build folder for later sessions.

The launcher uses Source Code Pro. In rustSolveIt the character after e is a capital I. Compare I, l and 1. The local profile keeps this setting on each launch.

If Git asks you to sign in, use the authentication window for an account with repository access. Never put a password or access token in a notebook.

### Execution

#### 4. Open the notebook

A notebook is a page of cells. A cell holds words or code. The kernel runs code and remembers definitions. JupyterLab is the application in your browser that displays these cells. Keep the terminal open. If the browser stays closed, use the local address the terminal prints. Keep the private login token to yourself.

```
Set-Location "$HOME\Developer\github\penrose"
.\build\m31-env\Scripts\python.exe notebooks/lab.py windows 19-gauge.ipynb
```

The file is notebooks/windows/19-gauge.ipynb. If JupyterLab opens a file browser, double-click that file under notebooks and windows.

#### 5. Make a prediction and run it

Choose posim (physical_object) if asked for a kernel. The top cell contains comments. In this cell each line begins with # and is a comment. The terminal commands in those comments belong in the terminal. Click a cell and press Shift+Enter to run it and move down. Read the question before running the next example. The first calculation defines a function and calls it in the same cell. If the top cell takes up the screen, click its left margin to collapse it.

```
exponentvalue(1,(-1),1)
```

Expected first numerical value, rounded if necessary, is 1. The next call is

```
exponentvalue((-1),1,1)
```

Predict the second answer. Run the second call and explain the difference. Make a copy with File > Save Notebook As before editing. Try replacing the first call with the second. The definition must run first. The pictures and saved movie show the original data and stay fixed when you edit numbers.

#### 6. Read the graph and play the video

Use the axis titles and fixed inputs printed on the graph. Follow the marker through the samples. Open notebooks/media/19-gauge.mp4 in the system video player. The adjacent file with extension .csv contains the plotted values.

#### 7. Restart, check and close

To start over choose Kernel > Restart Kernel and Run All Cells. A result saved earlier can belong to older code. Save your own copy with Ctrl+S. Close the tab and press Ctrl+C in the terminal, then confirm shutdown. For a fresh check of the distributed file run these lines.

```
Set-Location "$HOME\Developer\github\penrose"
.\build\m31-env\Scripts\python.exe notebooks/lab.py windows 19-gauge.ipynb --verify
```

A successful check ends with PASS. If a name is unknown, run the definition cell again. A Python syntax error usually means the wrong kernel. Select posim. If it is missing, close the server and launch with the printed command. For a download error check GitHub access and the capital I in rustSolveIt. For a linker error finish the platform tools installation and reopen the terminal.

Rust source selected by the launcher

```
https://github.com/once-ere/rustSolveIt_Win11_SUNDIALS_7_8_0.git
266393f94aeae2f2bdc30c1062e0d3b69052a5ae
```

<a id="ubuntu-research"></a>

## Ubuntu Linux for the research physicist

### Installation

This is the research route. Use an internet connection and credentials with read access to both GitHub repositories. The launcher verifies the requested source revision before compilation.

#### 1. Install the required tools

Use an Ubuntu terminal. Install the linker, compiler tools, Git and trusted certificate bundle from the package manager. Use the official uv and rustup installers, accepting the stable host toolchain. Restart the shell. Omit installers for working tools.

```
sudo apt update
sudo apt install build-essential git curl ca-certificates
curl -LsSf https://astral.sh/uv/install.sh | sh
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
```

#### 2. Obtain the project

Check the executables in a fresh shell. For a new checkout create the parent directory and clone the project. For an existing checkout use the final directory command alone.

```
git --version
uv --version
cargo --version
mkdir -p "$HOME/Developer/github"
cd "$HOME/Developer/github"
git clone https://github.com/once-ere/penrose.git penrose
cd "$HOME/Developer/github/penrose"
```

#### 3. Prepare one private environment

On first installation create an isolated Python 3.12 environment, install the pinned Jupyter packages and test the selected kernel. The launcher fetches a fixed source revision, builds posim with Cargo and writes a private kernelspec with explicit interpreter and binary paths.

```
uv venv --python 3.12 build/m31-env
uv pip install --python build/m31-env/bin/python -r notebooks/requirements.txt
build/m31-env/bin/python notebooks/lab.py ubuntu --check
```

Look for the posim test result 2 + 3 = 5. For a working installation keep the environment. Keep the build folder for later sessions.

The launcher uses Source Code Pro. In rustSolveIt the character after e is a capital I. Compare I, l and 1. The local profile keeps this setting on each launch.

If Git asks you to sign in, use the authentication window for an account with repository access. Never put a password or access token in a notebook.

### Execution

#### 4. Open the notebook

JupyterLab is the browser interface. The posim kernel forwards commands to a persistent Rust process. Leave the shell running. Open the private local URL printed by JupyterLab if no browser appears. Do not share its access token.

```
cd "$HOME/Developer/github/penrose"
build/m31-env/bin/python notebooks/lab.py ubuntu 19-gauge.ipynb
```

The file is notebooks/ubuntu/19-gauge.ipynb. If JupyterLab opens a file browser, double-click that file under notebooks and ubuntu.

#### 5. Make a prediction and run it

Select posim (physical_object). Collapse the initial cell using its left margin to see the lesson. The initial code cell consists of # comments. Its shell commands are installation text only. Use Shift+Enter to execute each cell in order. The first computational cell defines the function and calls it. Compare its value with the prediction.

```
exponentvalue(1,(-1),1)
```

Expected first numerical value, rounded if necessary, is 1. The next call is

```
exponentvalue((-1),1,1)
```

Predict the second value and vary a single parameter in a copy saved with File > Save Notebook As. Record the changed input and compare with the stated model. The archived graph and movie use the original samples. Re-executing cells changes the numerical outputs only.

#### 6. Read the graph and play the video

Use the axis titles and fixed inputs printed on the graph. Follow the marker through the samples. Open notebooks/media/19-gauge.mp4 in the system video player. The adjacent file with extension .csv contains the plotted values.

#### 7. Restart, check and close

Choose Kernel > Restart Kernel and Run All Cells to eliminate prior definitions. Save the copy with Ctrl+S. Close the browser tab and interrupt the server with Ctrl+C in its terminal. Confirm shutdown. Check the original against its recorded predictions in a fresh kernel with these commands.

```
cd "$HOME/Developer/github/penrose"
build/m31-env/bin/python notebooks/lab.py ubuntu 19-gauge.ipynb --verify
```

A successful check ends with PASS. If a name is unknown, run the definition cell again. A Python syntax error usually means the wrong kernel. Select posim. If it is missing, close the server and launch with the printed command. For a download error check GitHub access and the capital I in rustSolveIt. For a linker error finish the platform tools installation and reopen the terminal.

Rust source selected by the launcher

```
https://github.com/once-ere/rustSolveIt_linux_SUNDIALS_7_8_0.git
c5eb83d9e27a7b3c7fc98823a87686e001121b2c
```

<a id="ubuntu-student"></a>

## Ubuntu Linux for the high school student

### Installation

This is the student route. You need an internet connection, permission to install programs and read access to both GitHub repositories. Use an existing tool if it already works.

#### 1. Install the required tools

Open Terminal with Ctrl+Alt+T. Enter one line at a time. The first two commands update the package list and install Git, a downloader and tools for building programs. An administrator may need to enter a password. Install uv for Python and rustup for Rust. Choose stable defaults. Reopen Terminal.

```
sudo apt update
sudo apt install build-essential git curl ca-certificates
curl -LsSf https://astral.sh/uv/install.sh | sh
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
```

#### 2. Obtain the project

Git copies the project onto your computer. In a new terminal check the tools. Each should print a version. For a first copy, make a folder, enter it and download the project. If this version of penrose already exists, skip the clone and use the last line.

```
git --version
uv --version
cargo --version
mkdir -p "$HOME/Developer/github"
cd "$HOME/Developer/github"
git clone https://github.com/once-ere/penrose.git penrose
cd "$HOME/Developer/github/penrose"
```

#### 3. Prepare one private environment

Run these lines inside penrose on first installation. If the environment already works, run just the last test. The first creates a separate home for Python 3.12. The next installs JupyterLab there. The final line downloads and builds the selected Rust program. The first build can take time.

```
uv venv --python 3.12 build/m31-env
uv pip install --python build/m31-env/bin/python -r notebooks/requirements.txt
build/m31-env/bin/python notebooks/lab.py ubuntu --check
```

Look for the posim test result 2 + 3 = 5. For a working installation keep the environment. Keep the build folder for later sessions.

The launcher uses Source Code Pro. In rustSolveIt the character after e is a capital I. Compare I, l and 1. The local profile keeps this setting on each launch.

If Git asks you to sign in, use the authentication window for an account with repository access. Never put a password or access token in a notebook.

### Execution

#### 4. Open the notebook

A notebook is a page of cells. A cell holds words or code. The kernel runs code and remembers definitions. JupyterLab is the application in your browser that displays these cells. Keep the terminal open. If the browser stays closed, use the local address the terminal prints. Keep the private login token to yourself.

```
cd "$HOME/Developer/github/penrose"
build/m31-env/bin/python notebooks/lab.py ubuntu 19-gauge.ipynb
```

The file is notebooks/ubuntu/19-gauge.ipynb. If JupyterLab opens a file browser, double-click that file under notebooks and ubuntu.

#### 5. Make a prediction and run it

Choose posim (physical_object) if asked for a kernel. The top cell contains comments. In this cell each line begins with # and is a comment. The terminal commands in those comments belong in the terminal. Click a cell and press Shift+Enter to run it and move down. Read the question before running the next example. The first calculation defines a function and calls it in the same cell. If the top cell takes up the screen, click its left margin to collapse it.

```
exponentvalue(1,(-1),1)
```

Expected first numerical value, rounded if necessary, is 1. The next call is

```
exponentvalue((-1),1,1)
```

Predict the second answer. Run the second call and explain the difference. Make a copy with File > Save Notebook As before editing. Try replacing the first call with the second. The definition must run first. The pictures and saved movie show the original data and stay fixed when you edit numbers.

#### 6. Read the graph and play the video

Use the axis titles and fixed inputs printed on the graph. Follow the marker through the samples. Open notebooks/media/19-gauge.mp4 in the system video player. The adjacent file with extension .csv contains the plotted values.

#### 7. Restart, check and close

To start over choose Kernel > Restart Kernel and Run All Cells. A result saved earlier can belong to older code. Save your own copy with Ctrl+S. Close the tab and press Ctrl+C in the terminal, then confirm shutdown. For a fresh check of the distributed file run these lines.

```
cd "$HOME/Developer/github/penrose"
build/m31-env/bin/python notebooks/lab.py ubuntu 19-gauge.ipynb --verify
```

A successful check ends with PASS. If a name is unknown, run the definition cell again. A Python syntax error usually means the wrong kernel. Select posim. If it is missing, close the server and launch with the printed command. For a download error check GitHub access and the capital I in rustSolveIt. For a linker error finish the platform tools installation and reopen the terminal.

Rust source selected by the launcher

```
https://github.com/once-ere/rustSolveIt_linux_SUNDIALS_7_8_0.git
c5eb83d9e27a7b3c7fc98823a87686e001121b2c
```

## Check the entire edition

Use one command below in the project directory for your operating system after installation. It discards saved results in memory, starts a new kernel for each file and compares each answer with its registered prediction. It leaves the distributed files unchanged.

### macOS on Apple Silicon

```
build/m31-env/bin/python notebooks/lab.py macos --verify
```

### Windows 11 x86-64

```
.\build\m31-env\Scripts\python.exe notebooks/lab.py windows --verify
```

### Ubuntu Linux

```
build/m31-env/bin/python notebooks/lab.py ubuntu --verify
```

A complete pass prints 27 filenames and ends with PASS  27 notebooks. Each edition has 242 expected values. A failed or interrupted run is incomplete. Save the first error, filename, operating system and revision before repeating it.

The plotted values and movies are in notebooks/media. Each file uses the lesson name and the extension .csv or .mp4. The graph is embedded in the notebook. Keep the directory structure intact so that links continue to work.

The folders checks and physics contain the source of the mathematical and physical tests. The folder notebooks/author contains the generators. The folder notebooks/results holds the comparison counts and the stage history. Generated software and temporary build products stay under build.

The project installs fonts in its own JupyterLab profile. Use the project launcher for that profile and the matching Rust binary. Keep original notebooks unchanged by experimenting in a copy. To see your current Git revision run the command below.

```
git rev-parse HEAD
```

Verification records  /  N06 and N07 17e1267, N08 93582d6
