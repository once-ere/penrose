"""Two separate, complete guides per notebook. Shared rendering only.
The returned plain text is the source for comments, Markdown and typeset pages.
"""
from examples import HERE,examples,commands
import sys
sys.path.insert(0,str(HERE))
from lab import SOURCES

OS={"macos":"macOS on Apple Silicon","windows":"Windows 11 x86-64","ubuntu":"Ubuntu Linux"}
LEVEL=("Research physicist","High school student")
ENV={"macos":"build/m31-env/bin/python","ubuntu":"build/m31-env/bin/python",
     "windows":r".\build\m31-env\Scripts\python.exe"}
ORIGIN="https://github.com/once-ere/penrose.git"

def setup(osname,student):
    if osname=="macos":
        if student:
            return """Open Terminal from Applications > Utilities. A terminal reads written commands. Type one line at a time and press Return. First ask Apple to install the tools that include Git and link the Rust program. Finish the installer before continuing.
    xcode-select --install
If already installed, keep them. Install uv to obtain Python and rustup to obtain Rust. Read the installer prompts, choose the default stable Rust toolchain and reopen Terminal after both finish.
    curl -LsSf https://astral.sh/uv/install.sh | sh
    curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh"""
        return """In Terminal install Apple's Command Line Tools for Git and the linker. Complete the dialog or keep the existing tools. Install uv and the stable Rust toolchain from their official installers. Reopen Terminal to refresh the search path. Omit installers for working tools.
    xcode-select --install
    curl -LsSf https://astral.sh/uv/install.sh | sh
    curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh"""
    if osname=="ubuntu":
        if student:
            return """Open Terminal with Ctrl+Alt+T. Enter one line at a time. The first two commands update the package list and install Git, a downloader and tools for building programs. An administrator may need to enter a password. Install uv for Python and rustup for Rust. Choose stable defaults. Reopen Terminal.
    sudo apt update
    sudo apt install build-essential git curl ca-certificates
    curl -LsSf https://astral.sh/uv/install.sh | sh
    curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh"""
        return """Use an Ubuntu terminal. Install the linker, compiler tools, Git and trusted certificate bundle from the package manager. Use the official uv and rustup installers, accepting the stable host toolchain. Restart the shell. Omit installers for working tools.
    sudo apt update
    sudo apt install build-essential git curl ca-certificates
    curl -LsSf https://astral.sh/uv/install.sh | sh
    curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh"""
    if student:
        return """Open Windows Terminal and choose PowerShell. Use a computer with an x86-64 processor supporting fused multiply-add. Install Visual Studio Build Tools from https://visualstudio.microsoft.com/downloads/ with Desktop development with C++, the x64 compiler and Windows SDK. These let Rust link a program. Then run one line at a time. Accept prompts. Choose the default Rust installer settings and reopen PowerShell.
    winget install -e --id Git.Git
    winget install -e --id astral-sh.uv
    winget install -e --id Rustlang.Rustup"""
    return """Use native PowerShell and an x86-64 processor with fused multiply-add. Install Visual Studio Build Tools at https://visualstudio.microsoft.com/downloads/ with Desktop development with C++, x64 MSVC tools and Windows SDK. Install Git, uv and stable Rust with winget. Reopen PowerShell. Omit installed tools.
    winget install -e --id Git.Git
    winget install -e --id astral-sh.uv
    winget install -e --id Rustlang.Rustup
This sets the default Rust toolchain for your account. Run it in the reopened PowerShell only if the installed Rust toolchain is unsuitable.
    rustup default stable-x86_64-pc-windows-msvc"""

def guide(osname,key,student):
    windows=osname=="windows"
    py=ENV[osname]
    directory=r'"$HOME\Developer\github"' if windows else '"$HOME/Developer/github"'
    root=r'Set-Location "$HOME\Developer\github\penrose"' if windows else 'cd "$HOME/Developer/github/penrose"'
    make=('New-Item -ItemType Directory -Force '+directory+'\n    Set-Location '+directory if windows else
          'mkdir -p '+directory+'\n    cd '+directory)
    repo,sha=SOURCES[osname]
    path=f"notebooks/{osname}/{key}.ipynb"
    launch=f"{py} notebooks/lab.py {osname} {key}.ipynb"
    verify=launch+" --verify"
    first=examples[key]["cases"][0][-1]
    ex=examples[key]
    code=list(commands(ex))
    if student:
        start="This is the student route. You need an internet connection, permission to install programs and read access to both GitHub repositories. Use an existing tool if it already works."
        clone="Git copies the project onto your computer. In a new terminal check the tools. Each should print a version. For a first copy, make a folder, enter it and download the project. If this version of penrose already exists, skip the clone and use the last line."
        install="Run these lines inside penrose on first installation. If the environment already works, run just the last test. The first creates a separate home for Python 3.12. The next installs JupyterLab there. The final line downloads and builds the selected Rust program. The first build can take time."
        second="A notebook is a page of cells. A cell holds words or code. The kernel runs code and remembers definitions. JupyterLab is the application in your browser that displays these cells. Keep the terminal open. If the browser stays closed, use the local address the terminal prints. Keep the private login token to yourself."
        action="Choose posim (physical_object) if asked for a kernel. The top cell contains comments. In this cell each line begins with # and is a comment. The terminal commands in those comments belong in the terminal. Click a cell and press Shift+Enter to run it and move down. Read the question before running the next example. The first calculation defines a function and calls it in the same cell. If the top cell takes up the screen, click its left margin to collapse it."
        experiment="Predict the second answer. Run the second call and explain the difference. Make a copy with File > Save Notebook As before editing. Try replacing the first call with the second. The definition must run first. The pictures and saved movie show the original data and stay fixed when you edit numbers."
        end="To start over choose Kernel > Restart Kernel and Run All Cells. A result saved earlier can belong to older code. Save your own copy with Ctrl+S or Command+S. Close the tab and press Ctrl+C in the terminal, then confirm shutdown. For a fresh check of the distributed file run these lines."
    else:
        start="This is the research route. Use an internet connection and credentials with read access to both GitHub repositories. The launcher verifies the requested source revision before compilation."
        clone="Check the executables in a fresh shell. For a new checkout create the parent directory and clone the project. For an existing checkout use the final directory command alone."
        install="On first installation create an isolated Python 3.12 environment, install the pinned Jupyter packages and test the selected kernel. The launcher fetches a fixed source revision, builds posim with Cargo and writes a private kernelspec with explicit interpreter and binary paths."
        second="JupyterLab is the browser interface. The posim kernel forwards commands to a persistent Rust process. Leave the shell running. Open the private local URL printed by JupyterLab if no browser appears. Do not share its access token."
        action="Select posim (physical_object). Collapse the initial cell using its left margin to see the lesson. The initial code cell consists of # comments. Its shell commands are installation text only. Use Shift+Enter to execute each cell in order. The first computational cell defines the function and calls it. Compare its value with the prediction."
        experiment="Predict the second value and vary a single parameter in a copy saved with File > Save Notebook As. Record the changed input and compare with the stated model. The archived graph and movie use the original samples. Re-executing cells changes the numerical outputs only."
        end="Choose Kernel > Restart Kernel and Run All Cells to eliminate prior definitions. Save the copy with Ctrl+S or Command+S. Close the browser tab and interrupt the server with Ctrl+C in its terminal. Confirm shutdown. Check the original against its recorded predictions in a fresh kernel with these commands."
    end=end.replace("Ctrl+S or Command+S","Command+S" if osname=="macos" else "Ctrl+S")
    readiness=""
    if windows:
        identify=("After reopening PowerShell check the processor before building. The result must include both x86_64 and fma. If either is missing, stop before launching the program and use a supported computer." if student else "Check the native Rust configuration. Require x86_64 and fma before running the Windows build.")
        readiness=("\n"+identify+"\n    rustc --print cfg -C target-cpu=native | Select-String 'target_arch=|target_feature=\"fma\"'")
    setup_page=f"""{start}

1. Install the required tools
{setup(osname,student)}{readiness}

2. Obtain the project
{clone}
    git --version
    uv --version
    cargo --version
    {make}
    git clone {ORIGIN} penrose
    {root}

3. Prepare one private environment
{install}
    uv venv --python 3.12 build/m31-env
    uv pip install --python {py} -r notebooks/requirements.txt
    {py} notebooks/lab.py {osname} --check
Look for the posim test result 2 + 3 = 5. For a working installation keep the environment. Keep the build folder for later sessions.\nThe launcher uses Source Code Pro. In rustSolveIt the character after e is a capital I. Compare I, l and 1. The local profile keeps this setting on each launch.\nIf Git asks you to sign in, use the authentication window for an account with repository access. Never put a password or access token in a notebook."""
    run_page=f"""4. Open the notebook
{second}
    {root}
    {launch}
The file is {path}. If JupyterLab opens a file browser, double-click that file under notebooks and {osname}.

5. Make a prediction and run it
{action}
    {code[1]}
Expected first numerical value, rounded if necessary, is {first:.9g}. The next call is
    {code[2]}
{experiment}

6. Read the graph and play the video
Use the axis titles and fixed inputs printed on the graph. Follow the marker through the samples. Open notebooks/media/{key}.mp4 in the system video player. The adjacent file with extension .csv contains the plotted values.

7. Restart, check and close
{end}
    {root}
    {verify}
A successful check ends with PASS. If a name is unknown, run the definition cell again. A Python syntax error usually means the wrong kernel. Select posim. If it is missing, close the server and launch with the printed command. For a download error check GitHub access and the capital I in rustSolveIt. For a linker error finish the platform tools installation and reopen the terminal.

Rust source selected by the launcher
    https://github.com/once-ere/{repo}.git
    {sha}"""
    return setup_page,run_page
