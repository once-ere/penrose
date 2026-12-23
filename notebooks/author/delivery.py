"""N08. Local JupyterLab delivery and rejection of two controlled text changes.
Network requests go only to this process's loopback server. No student commands run.
"""
import os
import secrets
import time
import json
import subprocess
import sys
from pathlib import Path
from urllib.request import Request, urlopen
import manual
import books
import lab

# Propose changes in memory. Never edit a released file during a negative test.
def rejection():
    old=books.lessons[0]["question"]
    try:
        books.lessons[0]["question"]="Unregistered question"
        try:books.gate()
        except ValueError:pass
        else:raise AssertionError("Unregistered question passed")
    finally:books.lessons[0]["question"]=old
    original=manual.render
    def altered():
        text=original()
        text["tex"]+="Unregistered sentence\n"
        return text
    try:
        manual.render=altered
        try:manual.check()
        except ValueError:pass
        else:raise AssertionError("Unregistered statement passed")
    finally:manual.render=original
    manual.check()
    print("N08  Both deliberate text changes rejected. Unaltered sources accepted.")

def delivery():
    lab.prepare("macos")
    private=secrets.token_hex(32)
    args=[sys.executable,"-m","jupyterlab","--custom-css","--no-browser",
          "--ServerApp.ip=127.0.0.1","--ServerApp.port=8913","--ServerApp.root_dir="+str(lab.ROOT),
          "notebooks/macos/19-gauge.ipynb"]
    with (lab.CACHE/"lesson-server.log").open("w") as log:
        server=subprocess.Popen(args,cwd=lab.ROOT,env=dict(os.environ,JUPYTER_TOKEN=private),
                                stdout=log,stderr=log)
        try:
            record=Path(os.environ["JUPYTER_RUNTIME_DIR"])/f"jpserver-{server.pid}.json"
            for _ in range(100):
                if record.exists() or server.poll()!=None:break
                time.sleep(.2)
            base=json.loads(record.read_text())["url"]
            assert base.startswith("http://127.0.0.1:")
            def read(path):
                header={"Authorization":"token "+private}
                with urlopen(Request(base+path,headers=header),timeout=10) as obj:
                    return obj.read()
            assert b"custom/custom.css" in read("lab/tree/notebooks/macos/19-gauge.ipynb")
            assert "posim" in json.loads(read("api/kernelspecs"))["kernelspecs"]
            for key in books.examples:
                for platform in books.OS:
                    file=f"notebooks/{platform}/{key}.ipynb"
                    assert read("files/"+file)==(lab.ROOT/file).read_bytes()
                for suffix in ("csv","mp4"):
                    file=f"notebooks/media/{key}.{suffix}"
                    assert read("files/"+file)==(lab.ROOT/file).read_bytes()
            print("N08  JupyterLab served identical bytes for 81 notebooks, 27 videos and 27 data tables.")
        finally:
            server.terminate()
            server.wait(timeout=20)

if __name__=="__main__":
    rejection()
    delivery()
