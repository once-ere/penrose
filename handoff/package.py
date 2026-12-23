"""Package only fixed notebook inputs. Exclude Git metadata and machine state."""

import hashlib
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from guide import comments
from verify_copy import test_release

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "handoff"
DEST = HERE / "penrose-windows11.zip"
BASE = "63749dfa5186b56c7ffa5fa737dd5a6e7f65c783"


def package():
    paths = subprocess.check_output(
        [
            "git",
            "ls-tree",
            "-r",
            "--name-only",
            BASE,
            "--",
            "notebooks/fonts",
            "notebooks/media",
            "notebooks/windows",
            "notebooks/results/finite.json",
            "notebooks/results/examples.csv",
            "notebooks/requirements.txt",
            "notebooks/lab.py",
            "notebooks/verify.py",
        ],
        cwd=ROOT,
        text=True,
    ).splitlines()
    files = {
        p: subprocess.check_output(["git", "show", BASE + ":" + p], cwd=ROOT)
        for p in paths
    }
    for path in paths:
        if path.endswith(".ipynb"):
            book = json.loads(files[path])
            assert all(line.startswith("#") for line in book["cells"][0]["source"])
            book["cells"][0]["source"] = comments(Path(path).name)
            files[path] = (
                json.dumps(book, ensure_ascii=False, indent=1).encode() + b"\n"
            )
    for name in ("windows11.py", "review_windows.py", "transfer.py"):
        files["notebooks/" + name] = (ROOT / "notebooks" / name).read_bytes()
    files["Run-Windows.cmd"] = (
        (HERE / "Run-Extracted.cmd")
        .read_bytes()
        .replace(b"\r\n", b"\n")
        .replace(b"\n", b"\r\n")
    )
    records = {p: hashlib.sha256(data).hexdigest() for p, data in files.items()}
    files["windows-inputs.json"] = json.dumps(
        {"source": BASE, "files": records}, sort_keys=True, indent=2
    ).encode()
    with zipfile.ZipFile(DEST, "w") as z:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(name)
            info.external_attr = 0o100644 << 16
            z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)

    outer = HERE / "Run-Windows.cmd"
    text = outer.read_text()
    for key, data in (
        ("ZIP", DEST.read_bytes()),
        ("INDEX", files["windows-inputs.json"]),
    ):
        text, n = re.subn(
            r"(M31_" + key + r'_SHA=)[^"\r\n]+',
            lambda m, data=data: m[1] + hashlib.sha256(data).hexdigest(),
            text,
        )
        if n != 1:
            raise ValueError("Outer digest")
    outer.write_text(text)


def check():
    """Exercise verification on a fresh copy with a space in its name."""
    with tempfile.TemporaryDirectory(prefix="penrose copy ") as tmp:
        root = Path(tmp).resolve()
        with zipfile.ZipFile(DEST) as z:
            if z.testzip() or len(z.namelist()) != len(set(z.namelist())):
                raise ValueError("Archive")
            z.extractall(root)
        sys.path.insert(0, str(root / "notebooks"))
        import review_windows
        import transfer
        import windows11

        print(transfer.verify_inputs(root))
        if review_windows.expected() != windows11.expected():
            raise ValueError("Reference disagreement")
        book = root / "notebooks/windows/01-evidence.ipynb"
        data = book.read_bytes()
        for change in ("changed", "missing", "extra"):
            if change == "changed":
                book.write_bytes(data + b" ")
            elif change == "missing":
                book.rename(root / "moved")
            else:
                book.write_bytes(data)
                (book.parent / "extra.ipynb").write_bytes(data)
            try:
                transfer.verify_inputs(root)
            except ValueError:
                print("Rejected", change)
            else:
                raise ValueError(change)
        for case in [[], [1, 2], [True], [float("nan")], [float("inf")], [1.1]]:
            try:
                review_windows.compare(case, [1])
            except ValueError:
                continue
            raise ValueError("Accepted invalid result")
        print(
            "Two readers agree on 242 expected values. Six invalid result sets rejected."
        )
        if sys.platform == "darwin":
            result = subprocess.run(
                [sys.executable, "notebooks/transfer.py", "check"],
                cwd=root,
                capture_output=True,
                text=True,
                check=False,
            )
            if result.returncode == 0 or "Native test did not run" not in result.stderr:
                raise ValueError(result.stderr)
            print("Windows preparation refused macOS.")
        test_release(DEST, BASE, root, transfer, windows11, review_windows)
        print("ZIP SHA256", hashlib.sha256(DEST.read_bytes()).hexdigest())


if __name__ == "__main__":
    if sys.argv[1:] == ["build"]:
        package()
    check()
