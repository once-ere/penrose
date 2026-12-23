from pathlib import Path
import sys
import nbformat as nb
sys.path.insert(0,"notebooks")
import lab,verify
for edition in lab.SOURCES:
    print(edition,lab.prepare(edition),flush=True)
    cells=[nb.v4.new_code_cell("# Verify the Jupyter bridge"),nb.v4.new_code_cell("def square(t) { t*t }\nsquare(3)\nsquare(4)",metadata={"expected":[9,16]})]
    nbk=nb.v4.new_notebook(cells=cells,metadata={"kernelspec":{"name":"posim","display_name":"posim","language":"posim"}})
    p=Path("build")/f"test-{edition}.ipynb"
    nb.write(nbk,p)
    print(verify.replay(p,True))
