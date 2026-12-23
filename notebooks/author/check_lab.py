"""Start a private loopback server briefly. Verify kernel and local font delivery."""
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import time
from urllib.request import Request, urlopen
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import lab
from PIL import ImageFont

if __name__=="__main__":
    lab.prepare("macos")
    token=secrets.token_hex(24)
    server=subprocess.Popen([sys.executable,"-m","jupyterlab","--custom-css","--no-browser",
        "--ServerApp.ip=127.0.0.1","--ServerApp.port=8907"],cwd=lab.ROOT,
        env=dict(os.environ,JUPYTER_TOKEN=token),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        for _ in range(80):
            record=Path(os.environ["JUPYTER_RUNTIME_DIR"])/f"jpserver-{server.pid}.json"
            if record.exists():
                break
            time.sleep(.25)
        base=json.loads(record.read_text())["url"]
        def read(path):
            with urlopen(Request(base+path,headers={"Authorization":"token "+token}),timeout=10) as response:
                return response.read()
        assert "posim" in json.loads(read("api/kernelspecs"))["kernelspecs"]
        assert b"custom/custom.css" in read("lab")
        assert b"Source Code Pro" in read("custom/custom.css")
        for item in (lab.ROOT/"notebooks/fonts").glob("*.otf"):
            font=ImageFont.truetype(str(item),26)
            assert read("custom/"+item.name)==item.read_bytes()
            assert bytes(font.getmask("I"))!=bytes(font.getmask("l"))
            print("N03",item.name,"local font delivered, uppercase I differs from lowercase l")
    finally:
        server.terminate()
        server.wait(timeout=20)
