"""Exercise the exact PowerShell payload and test the evidence reader offline."""

import contextlib
import io
import json
import os
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path
from unittest.mock import patch

from guide import comments, procedure


def powershell(archive):
    outer = (archive.parent / "Run-Windows.cmd").read_text()
    settings = dict(re.findall(r'set "(M31_\w+_SHA)=([a-f0-9]{64})"', outer))
    program = next(x for x in outer.splitlines() if x.startswith("powershell.exe"))
    script = program.split('-Command "', 1)[1][:-1]
    with tempfile.TemporaryDirectory(prefix="launch copy ") as tmp:
        dest = Path(tmp) / "PC folder"

        def extract(ok):
            result = subprocess.run(
                ["pwsh", "-NoProfile", "-NonInteractive", "-Command", script],
                env={**os.environ, **settings, "M31_HOME": str(dest)},
                cwd=archive.parent,
                capture_output=True,
                text=True,
                check=False,
            )
            if (result.returncode == 0) != ok:
                raise ValueError(result.stderr)

        extract(True)
        extract(True)
        book = dest / "notebooks/windows/01-evidence.ipynb"
        original = book.read_bytes()
        book.write_bytes(original + b"x")
        extract(False)
        book.write_bytes(original)
        index = dest / "windows-inputs.json"
        original = index.read_bytes()
        index.write_bytes(original + b" ")
        extract(False)
        index.write_bytes(original)
        settings["M31_ZIP_SHA"] = "0" * 64
        extract(False)
        # Parse only. Windows installers and launcher commands must not run here.
        sample = dest / "commands.ps1"
        sample.write_text(
            "\n".join(
                re.findall(
                    r"~~~powershell\n(.*?)\n~~~".replace("~~~", chr(96) * 3),
                    procedure(True) + procedure(False),
                    re.DOTALL,
                )
            )
        )
        subprocess.run(
            [
                "pwsh",
                "-NoProfile",
                "-NonInteractive",
                "-Command",
                "$issues=$null; [void][System.Management.Automation.Language.Parser]::ParseFile($env:SAMPLE,[ref]$null,[ref]$issues); if($issues.Count){throw $issues}",
            ],
            env={**os.environ, "SAMPLE": str(sample)},
            check=True,
        )
    print(
        "W12 PowerShell on macOS. Extraction, reuse and command syntax checked. Changed input, index and wrong archive digest rejected."
    )


def test_release(archive, base, root, transfer, worker, reader):
    # Compare scientific cells with the immutable input revision, independently
    # of the digests computed by the packager.
    (root / "notebooks/windows/extra.ipynb").unlink()
    revision = transfer.verify_inputs(root)
    for path in sorted((root / "notebooks/windows").glob("*.ipynb")):
        old = json.loads(
            subprocess.check_output(
                ["git", "show", base + ":" + path.relative_to(root).as_posix()],
                cwd=archive.parent.parent,
            )
        )
        new = json.loads(path.read_bytes())
        assert new["cells"][0]["source"] == comments(path.name)
        new["cells"][0]["source"] = old["cells"][0]["source"]
        assert old == new
    print("W10 All 27 notebooks match the base data outside the opening instructions.")
    powershell(archive)
    lab = transfer.lab
    out = transfer.OUT
    out.mkdir(parents=True)
    meta = {
        "system": {
            "Caption": "Synthetic Windows 11 test",
            "BuildNumber": "22000",
            "ProductType": 1,
        },
        "revision": revision,
        "host": "x86_64-pc-windows-msvc",
        "rust": "host: x86_64-pc-windows-msvc",
        "python": "3.12.0 fixture",
        "binary": "0" * 64,
        "engine": lab.SOURCES["windows"][1],
        "prepared": "2026-01-01T00:00:00+00:00",
        "fixture": True,
    }
    files = {
        k: {
            "values": v,
            "sha256": worker.identity(root / f"notebooks/windows/{k}.ipynb"),
        }
        for k, v in worker.expected().items()
    }
    worker.save_record(out / "host.json", meta)
    groups = {
        i: {
            "batch": i,
            "host": meta,
            "files": dict(list(files.items())[3 * i - 3 : 3 * i]),
        }
        for i in range(1, 10)
    }

    def save(i):
        worker.save_record(out / f"batch-{i}.json", groups[i])

    for i in (1, 4, 8):
        save(i)
    (out / "batch-3.pending").write_bytes(b"incomplete")
    calls = []

    def step(args, **kwargs):
        if args[-1] == "collect":
            calls.append("collect")
            worker.save_record(out / "verified.json", {"host": meta, "files": files})
        else:
            calls.append(int(args[-1]))
            save(int(args[-1]))

    # Only artificial records under the temporary directory. Suppress any
    # status text which could be mistaken for a measurement on Windows.
    with (
        contextlib.redirect_stdout(io.StringIO()),
        patch.object(worker, "native", return_value=meta),
        patch.object(subprocess, "run", side_effect=step),
    ):
        transfer.run("resume")
    assert calls == [2, 3, 5, 6, 7, 9, "collect"]
    evidence = lab.CACHE / "Windows-evidence.zip"
    with zipfile.ZipFile(evidence) as z:
        original = {k: z.read(k) for k in z.namelist()}
    for problem in (
        "mixed",
        "bool",
        "modified",
        "missing",
        "extra",
        "stale",
        "duplicate field",
        "summary",
    ):
        data = original.copy()
        first = "batch-1.json"
        record = json.loads(data[first])
        values = next(iter(record["files"].values()))["values"]
        if problem == "mixed":
            record["host"]["binary"] = "1" * 64
        elif problem == "bool":
            record["batch"] = True
        elif problem == "modified":
            values[0] += 1
        elif problem == "missing":
            del data["batch-3.json"]
        elif problem == "extra":
            data["extra.json"] = b"{}"
        elif problem == "stale":
            data["windows-inputs.json"] += b" "
        elif problem == "summary":
            data["verified.json"] = b'{"files":{}}'
        data[first] = json.dumps(record).encode()
        if problem == "duplicate field":
            data[first] = b'{"batch":1,' + data[first][1:]
        invalid = lab.CACHE / "invalid.zip"
        with zipfile.ZipFile(invalid, "w") as z:
            for k, v in data.items():
                z.writestr(k, v)
        try:
            reader.review(invalid)
        except ValueError:
            continue
        raise ValueError(problem)
    worker.start_session()
    assert not list(out.iterdir()) and not evidence.exists()
    assert len(list(lab.CACHE.glob("windows11-previous-*/Windows-evidence.zip"))) == 1
    print(
        "W13 Artificial records only. Resume selected six missing groups including an interrupted write. Eight defective archives rejected. Previous session preserved."
    )
