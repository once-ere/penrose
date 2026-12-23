"""Native Windows 11 x64 test. Run with the project's Python 3.12 environment.

'prepare' builds the pinned engine and tests the Jupyter bridge.
'batch 1' through 'batch 9' run three files each. 'collect' checks the
complete ordered record. Each invocation has a 270 second worker limit.
No result from another host OS can satisfy the local preflight.
"""

import csv
import ctypes
import hashlib
import json
import math
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from datetime import UTC, datetime
from pathlib import Path

import lab

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
OUT = lab.CACHE / "windows11"


def require(condition, reason):
    if not condition:
        raise RuntimeError(str(reason))


def run_text(*cmd):
    return subprocess.check_output(
        cmd, text=True, encoding="utf8", cwd=lab.ROOT, timeout=25
    ).strip()


def native():
    require(
        sys.platform == "win32" and os.name == "nt",
        "Windows 11 required. Native test did not run.",
    )
    # IsWow64Process2 identifies the actual kernel machine and guest process mode.
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    process = ctypes.c_ushort()
    machine = ctypes.c_ushort()
    kernel.GetCurrentProcess.restype = ctypes.c_void_p
    detect = kernel.IsWow64Process2
    detect.argtypes = [
        ctypes.c_void_p,
        ctypes.POINTER(ctypes.c_ushort),
        ctypes.POINTER(ctypes.c_ushort),
    ]
    require(
        detect(
            kernel.GetCurrentProcess(), ctypes.byref(process), ctypes.byref(machine)
        ),
        "Could not identify native processor",
    )
    require(
        process.value == 0 and machine.value == 0x8664 and struct.calcsize("P") == 8,
        "Native x86-64 Windows and Python required",
    )
    cmd = "[Console]::OutputEncoding=[Text.Encoding]::UTF8; Get-CimInstance Win32_OperatingSystem | Select-Object Caption,BuildNumber,ProductType | ConvertTo-Json -Compress"
    osinfo = json.loads(
        run_text("powershell.exe", "-NoProfile", "-NonInteractive", "-Command", cmd)
    )
    require(
        re.search(r"\bWindows 11\b", osinfo["Caption"])
        and osinfo["ProductType"] == 1
        and int(osinfo["BuildNumber"]) >= 22000,
        "Windows 11 client required",
    )
    rust = run_text("rustc", "-vV")
    require(
        "host: x86_64-pc-windows-msvc" in rust,
        "Expected native x64 Microsoft Rust toolchain",
    )
    require(
        'target_feature="fma"'
        in run_text("rustc", "--print", "cfg", "-C", "target-cpu=native"),
        "Fused multiply-add is required by the pinned source tree",
    )
    # A transferred release has no .git directory. Bind each worker to the
    # verified bytes of all packaged files. Keep the checkout rule otherwise.
    if (lab.ROOT / "windows-inputs.json").is_file():
        from transfer import verify_inputs

        revision = verify_inputs(lab.ROOT)
    else:
        require(
            not run_text("git", "status", "--porcelain", "--", "notebooks"),
            "Use a clean notebook tree",
        )
        revision = run_text("git", "rev-parse", "HEAD")
    return {
        "system": osinfo,
        "host": "x86_64-pc-windows-msvc",
        "rust": rust,
        "python": sys.version,
        "revision": revision,
        "engine": lab.SOURCES["windows"][1],
    }


def expected():
    # Secondary check uses reference data outside the notebooks. Retain the original
    # order of the finite identifiers, including those with identical answers.
    ex = {}
    with (RESULTS / "examples.csv").open(encoding="utf8") as f:
        for row in csv.DictReader(f):
            if row["source"] == "windows":
                ex.setdefault(row["lesson"], []).append(float(row["expected"]))
    names = list(ex)
    finite = json.loads((RESULTS / "finite.json").read_text(encoding="utf8"))
    require(
        len(ex) == 27 and len(finite) == 104 and sum(map(len, ex.values())) == 138,
        "Reference count",
    )
    for record in finite.values():
        ex[names[record["lesson"] - 1]].append(record["count"])
    require(
        sorted(p.stem for p in (HERE / "windows").glob("*.ipynb")) == names,
        "Edition mismatch",
    )
    return ex


def compare(values, ref):
    require(len(values) == len(ref), "Unexpected result count")
    for x, y in zip(values, ref, strict=True):
        require(
            type(x) in (int, float)
            and math.isfinite(x)
            and math.isclose(x, y, abs_tol=2e-9, rel_tol=2e-9),
            (x, y),
        )


def replay(path, ref):
    import nbformat
    import verify

    with tempfile.TemporaryDirectory(dir=lab.CACHE) as d:
        copy = Path(d) / path.name
        shutil.copyfile(path, copy)
        # replay clears every stored output before creating a fresh kernel.
        print(verify.replay(copy, save=True), flush=True)
        book = nbformat.read(copy, as_version=4)
        values = []
        for cell in book.cells[1:]:
            if cell.cell_type == "code":
                values.append(float(cell.outputs[-1].data["text/plain"]))
        compare(values, ref)
        return values


def identity(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save_record(path, data):
    """A partial file must never cause resume to skip a group."""
    temporary = path.with_suffix(".pending")
    temporary.write_text(json.dumps(data, indent=2, allow_nan=False), encoding="utf8")
    os.replace(temporary, path)


def start_session():
    """Keep prior evidence with its own records, including interrupted sets."""
    archive = lab.CACHE / "Windows-evidence.zip"
    if any(OUT.iterdir()) or archive.exists():
        old = OUT.with_name(
            "windows11-previous-" + datetime.now(UTC).strftime("%Y%m%dT%H%M%S%f")
        )
        OUT.rename(old)
        OUT.mkdir()
        if archive.exists():
            archive.rename(old / archive.name)


def worker(action):
    meta = native()
    refs = expected()
    OUT.mkdir(exist_ok=True, parents=True)
    if action == "prepare":
        # Older successful reports stay available only in their own session.
        # A fresh preparation may never inherit any completed batch files.
        start_session()
        lab.prepare("windows")
        lab.test_bridge()
        # An independent preparation starts a new set of batch records.
        meta["prepared"] = datetime.now(UTC).isoformat()
        meta["binary"] = identity(
            lab.CACHE / "solveit-sources/windows/target/debug/posim.exe"
        )
        save_record(OUT / "host.json", meta)
        print("Windows 11 host and posim verified")
        return
    base = json.loads((OUT / "host.json").read_text(encoding="utf8"))
    require(all(base.get(k) == v for k, v in meta.items()), "Host or checkout changed")
    require(
        identity(lab.CACHE / "solveit-sources/windows/target/debug/posim.exe")
        == base["binary"],
        "Different executable",
    )
    if action == "collect":
        records = {}
        for batch in range(1, 10):
            data = json.loads((OUT / f"batch-{batch}.json").read_text(encoding="utf8"))
            require(
                data["host"] == base and data["batch"] == batch,
                "Stale or misplaced batch",
            )
            require(
                list(data["files"]) == list(refs)[3 * batch - 3 : 3 * batch],
                "Wrong batch membership",
            )
            for key, v in data["files"].items():
                require(
                    v["sha256"] == identity(HERE / "windows" / (key + ".ipynb")),
                    "Changed file",
                )
                compare(v["values"], refs[key])
                records[key] = v
        require(list(records) == list(refs), "Partial results")
        save_record(OUT / "verified.json", {"host": base, "files": records})
        print(
            "Collected 27 native Windows 11 notebooks and 242 results. Independent review follows."
        )
        return
    batch = int(action)
    require(1 <= batch <= 9, "Choose a batch from 1 to 9")
    require(
        not (OUT / "verified.json").exists(),
        "Already collected. Use prepare for a new session.",
    )
    require(
        not (OUT / f"batch-{batch}.json").exists(),
        "Batch already recorded for this session",
    )
    lab.prepare("windows")
    require(
        identity(lab.CACHE / "solveit-sources/windows/target/debug/posim.exe")
        == base["binary"],
        "Rebuilt executable differs, prepare again",
    )
    files = {}
    for key in list(refs)[3 * batch - 3 : 3 * batch]:
        path = HERE / "windows" / (key + ".ipynb")
        files[key] = {"sha256": identity(path), "values": replay(path, refs[key])}
    record = {"host": base, "batch": batch, "files": files}
    save_record(OUT / f"batch-{batch}.json", record)
    print(f"Recorded group {batch} of 9.", flush=True)


def main():
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--worker":
        worker(args[1])
        return
    if args in (["prepare"], ["collect"]):
        action = args[0]
    elif len(args) == 2 and args[0] == "batch" and args[1] in list("123456789"):
        action = args[1]
    else:
        raise SystemExit("Use prepare, batch 1 through batch 9, or collect")
    child = subprocess.Popen(
        [sys.executable, str(Path(__file__).resolve()), "--worker", action],
        cwd=lab.ROOT,
    )
    try:
        status = child.wait(timeout=270)
    except subprocess.TimeoutExpired:
        # Stop only this worker and the kernels that belong to its process tree.
        if os.name == "nt":
            subprocess.run(
                ["taskkill.exe", "/PID", str(child.pid), "/T", "/F"],
                timeout=12,
                check=True,
            )
        else:
            child.kill()
        raise SystemExit("Time limit reached. Do not count this stage.")
    raise SystemExit(status)


if __name__ == "__main__":
    main()
