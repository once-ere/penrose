"""Install the selected rustSolveIt bridge privately, test it and open JupyterLab.

Run with the Python environment containing JupyterLab, ipykernel and nbclient.
Everything that this launcher generates is below the checkout's ignored build/.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "build"
SOURCES = {
    "macos": ("rustSolveIt_macos-silicon_SUNDIALS_7_8_0", "f656982a9eed262f5d99a7dba1753f3f19171f87"),
    "ubuntu": ("rustSolveIt_linux_SUNDIALS_7_8_0", "c5eb83d9e27a7b3c7fc98823a87686e001121b2c"),
    "windows": ("rustSolveIt_Win11_SUNDIALS_7_8_0", "266393f94aeae2f2bdc30c1062e0d3b69052a5ae"),
}


def checked(args, work, timeout=170):
    """Use argument arrays so platform-specific spaces never become shell syntax."""
    subprocess.run(args, check=True, cwd=work, timeout=timeout)


def prepare(platform):
    name, revision = SOURCES[platform]
    url = f"https://github.com/once-ere/{name}.git"
    source = CACHE / "solveit-sources" / platform
    source.parent.mkdir(parents=True, exist_ok=True)
    if not source.exists():
        # Fetch the specified revision. A failed transfer is never executed.
        temporary = source.with_name(platform+"-download")
        if temporary.exists():
            raise RuntimeError(f"Inspect the incomplete download and rename it before retrying: {temporary}")
        checked(["git","init","--quiet",str(temporary)], ROOT)
        checked(["git","remote","add","origin",url],temporary)
        checked(["git","fetch","--depth=1","origin",revision],temporary,240)
        checked(["git","checkout","--detach",revision],temporary)
        temporary.rename(source)
    def git(*args):
        return subprocess.check_output(["git",*args],cwd=source,text=True,timeout=30).strip()
    if git("rev-parse","HEAD") != revision or git("status","--porcelain","--untracked-files=no"):
        raise RuntimeError(f"Unexpected revision or edited tracked files in {source}. Preserve the directory under a different name and retry.")
    exe = ".exe" if os.name=="nt" else ""
    cargo = Path(os.environ.get("CARGO_HOME",Path.home()/".cargo"))/"bin"/("cargo"+exe)
    if not cargo.is_file():
        cargo = shutil.which("cargo")
    if not cargo:
        raise RuntimeError("Install Rust with rustup and reopen the terminal.")
    checked([str(cargo),"build","--offline","--locked","-p","posim"],source)
    binary = source/"target"/"debug"/("posim"+exe)
    if not binary.is_file():
        raise RuntimeError(f"Missing {binary}. Check whether CARGO_TARGET_DIR redirects Cargo.")
    # Bypass global kernelspecs, including environments that resolve python3
    # or python to a different interpreter. The wrapper is the upstream code.
    private = CACHE/"lab"/platform
    directory = private/"kernels"/"posim"
    directory.mkdir(parents=True,exist_ok=True)
    spec = json.loads((source/"jupyter/kernelspec/kernel.json").read_text(encoding="utf8"))
    spec["argv"][0] = sys.executable
    spec["env"] = {"POSIM_BIN":str(binary),"PYTHONPATH":str(source/"jupyter"),"PYTHONUTF8":"1"}
    (directory/"kernel.json").write_text(json.dumps(spec,indent=2),encoding="utf8")
    os.environ["JUPYTER_PATH"] = str(private)
    os.environ["JUPYTER_RUNTIME_DIR"] = str(private/"runtime")
    os.environ["JUPYTER_CONFIG_DIR"] = str(private/"config")
    os.environ["IPYTHONDIR"] = str(private/"ipython")
    # Keep the fonts local and persistent without changing other Jupyter profiles.
    custom = private/"config"/"custom"
    custom.mkdir(parents=True, exist_ok=True)
    for filename in ("SourceCodePro-Regular.otf","SourceCodePro-Bold.otf","custom.css"):
        shutil.copyfile(ROOT/"notebooks"/"fonts"/filename,custom/filename)
    return revision


def test_bridge():
    """An actual Jupyter session, including the text stream sent by Rust."""
    import nbformat as nb
    from nbclient import NotebookClient
    book = nb.v4.new_notebook(cells=[nb.v4.new_code_cell("# Check the selected kernel\n2 + 3")])
    NotebookClient(book,kernel_name="posim",timeout=45,startup_timeout=40).execute()
    if book.cells[0].outputs[-1]["data"]["text/plain"].strip()!="5":
        raise RuntimeError("Expected the Rust kernel to return 5.")
    print("posim passed the Jupyter test. 2 + 3 = 5",flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("platform",choices=list(SOURCES))
    parser.add_argument("lesson",nargs="?",help="Name of one .ipynb file from this edition")
    parser.add_argument("--check",action="store_true",help="Test one fresh kernel, then exit")
    parser.add_argument("--verify",action="store_true",help="Run the installed lessons and compare with saved outputs")
    args = parser.parse_args()
    print(args.platform,prepare(args.platform),flush=True)
    test_bridge()
    if args.check:
        return
    edition=ROOT/"notebooks"/args.platform
    path=edition
    if args.lesson:
        path=edition/args.lesson
        if path.resolve().parent!=edition or path.suffix!=".ipynb" or not path.is_file():
            parser.error("Choose a notebook filename from the selected edition.")
    if args.verify:
        from verify import verify
        verify([path] if args.lesson else sorted(edition.glob("*.ipynb")))
        return
    # The project root lets relative media links work even in subdirectories.
    subprocess.run([sys.executable,"-m","jupyterlab","--custom-css","--ServerApp.root_dir="+str(ROOT),
                    str(path.relative_to(ROOT))],cwd=ROOT,check=True)


if __name__=="__main__":
    main()
