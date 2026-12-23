"""Execute a verified transfer on a native Windows 11 workstation.

Only the file inventory and comparison routines are platform independent.
The operating system and CPU tests apply even when resuming a session.
"""

import hashlib
import json
import os
import subprocess
import sys
import zipfile

import lab

ROOT = lab.ROOT
OUT = lab.CACHE / "windows11"


def require(test, message):
    if not test:
        raise ValueError(message)


def verify_inputs(root):
    """Reject changed, missing and surplus notebooks even without Git metadata."""
    raw = (root / "windows-inputs.json").read_bytes()
    files = json.loads(raw)["files"]
    paths = {
        p.relative_to(root).as_posix()
        for p in (root / "notebooks/windows").glob("*.ipynb")
    }
    require(
        len(paths) == 27 and paths == {p for p in files if p.endswith(".ipynb")},
        "Notebook membership changed",
    )
    for name, digest in files.items():
        path = root / name
        require(path.resolve().is_relative_to(root.resolve()) and path.is_file(), name)
        require(
            hashlib.sha256(path.read_bytes()).hexdigest() == digest,
            "Changed input " + name,
        )
    return "transfer-sha256-" + hashlib.sha256(raw).hexdigest()


def engine():
    """Fetch outside the timed batches. An interrupted download can be retried."""
    name, ref = lab.SOURCES["windows"]
    source = lab.CACHE / "solveit-sources/windows"
    source.parent.mkdir(exist_ok=True, parents=True)
    if not source.exists():
        stage = source.with_name("transfer-download")
        url = "https://github.com/once-ere/" + name + ".git"
        if not stage.exists():
            subprocess.run(["git", "init", "--quiet", str(stage)], check=True)
            subprocess.run(
                ["git", "remote", "add", "origin", url], cwd=stage, check=True
            )

        def git(*args):
            return subprocess.check_output(
                [
                    "git",
                    "-c",
                    "core.longpaths=true",
                    "-c",
                    "core.autocrlf=false",
                    *args,
                ],
                cwd=stage,
                text=True,
            ).strip()

        require(git("remote", "get-url", "origin") == url, "Unexpected engine source")
        git("fetch", "--depth=1", "origin", ref)
        git("checkout", "--detach", ref)
        require(git("rev-parse", "HEAD") == ref, "Wrong revision")
        stage.rename(source)

    # Before launching Cargo, verify both tracked files and the revision.
    def installed(*args):
        return subprocess.check_output(["git", *args], cwd=source, text=True).strip()

    require(
        installed("rev-parse", "HEAD") == ref
        and not installed("status", "--porcelain", "--untracked-files=no"),
        "Use a fresh extraction for modified engine sources",
    )
    subprocess.run(
        ["cargo", "build", "--locked", "--offline", "-p", "posim"],
        cwd=source,
        check=True,
    )


def run(action):
    import windows11 as check

    require(sys.version_info[:2] == (3, 12), "Use Python 3.12")
    host = check.native()
    require(host["revision"] == verify_inputs(ROOT), "Release identity mismatch")
    check.expected()
    print("Windows and input checks passed", flush=True)
    if action == "check":
        return

    def step(*args):
        print("Running", *args, flush=True)
        subprocess.run(
            [sys.executable, "-X", "utf8", str(ROOT / "notebooks/windows11.py"), *args],
            check=True,
        )

    if action == "prepare" or (
        action == "resume" and not (OUT / "host.json").is_file()
    ):
        engine()
        step("prepare")
        if action == "prepare":
            return
    if action.isdigit():
        step("batch", action)
        return
    if action == "resume":
        for n in range(1, 10):
            if not (OUT / f"batch-{n}.json").exists():
                step("batch", str(n))
    step("collect")
    # Only after successful native collection, independently compare all stored
    # measurements against the expected notebook metadata and the reference files.
    import review_windows

    review_windows.review(OUT)
    dest = lab.CACHE / "Windows-evidence.zip"
    temp = dest.with_suffix(".tmp")
    with zipfile.ZipFile(temp, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for name in [
            "host.json",
            "verified.json",
            *(f"batch-{n}.json" for n in range(1, 10)),
        ]:
            z.write(OUT / name, name)
        z.write(ROOT / "windows-inputs.json", "windows-inputs.json")
    os.replace(temp, dest)
    print("PASS. Preserve", dest, flush=True)


if __name__ == "__main__":
    action = sys.argv[1:] or ["resume"]
    if len(action) != 1 or action[0] not in [
        "check",
        "prepare",
        "resume",
        "collect",
        *list("123456789"),
    ]:
        raise SystemExit("Use check, prepare, 1 through 9, collect or resume")
    run(action[0])
