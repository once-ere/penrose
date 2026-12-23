"""Local negative host test and real replay on macOS. Never emit native evidence."""
from pathlib import Path
import sys
import subprocess
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import windows11 as check
import lab

def main():
    if sys.platform!="darwin":
        raise SystemExit("This is a macOS control only.")
    test=subprocess.run([sys.executable,"notebooks/windows11.py","prepare"],capture_output=True,text=True,timeout=20)
    check.require(test.returncode!=0 and "Native test did not run." in test.stderr,"Host restriction failed")
    print("W01  Native Windows 11 test refused macOS before preparing the kernel")
    for invalid in ([],[1,2],[float("nan")],[0.00001]):
        try:check.compare(invalid,[0])
        except RuntimeError:continue
        raise AssertionError("Invalid output accepted")
    print("W02  Empty, extra, nonfinite and altered results rejected")
    lab.prepare("windows")
    refs=check.expected()
    print("W03  Windows source tree on macOS. This is a compatibility test only.")
    total=0
    for batch in range(1,10):
        print("Batch",batch)
        for key in list(refs)[3*batch-3:3*batch]:
            actual=check.replay(check.HERE/"windows"/(key+".ipynb"),refs[key])
            total+=len(actual)
    check.require(total==242,total)
    print("W03  macOS compatibility test complete. 27 notebooks, 242 results. No native Windows run.")

if __name__=="__main__":main()
