"""Replay native posim notebooks. Check every cell against independently specified values.

From penrose run the selected Python environment's python notebooks/lab.py
macos --verify (substitute ubuntu or windows for that edition).
"""

import math

from pathlib import Path

from concurrent.futures import ThreadPoolExecutor
import nbformat
from nbclient import NotebookClient

def require(condition, detail):
    if not condition:
        raise ValueError(str(detail))


def replay(path, save=False):
    book = nbformat.read(path, as_version=4)
    nbformat.validate(book)
    require(book.metadata.kernelspec.name=="posim",path)
    # Discard every saved output. Each file starts with an empty Rust process.
    for c in book.cells:
        if c.cell_type=="code":
            c.outputs=[]
            c.execution_count=None
    run=NotebookClient(book,kernel_name="posim",timeout=40,startup_timeout=40,
                       record_timing=False,allow_errors=False)
    run.execute(cwd=str(path.parent))
    checks=0
    for index,c in enumerate(book.cells):
        if c.cell_type!="code":
            continue
        tag=f"{path.name} cell {index+1}"
        require(not any(o.output_type=="error" or o.get("name")=="stderr" for o in c.outputs), (tag,c.outputs))
        require(c.execution_count is not None,tag)
        # A comment-only cell must be silent. DEF and LET may print a message
        # but final values for computational cells are compared as numbers.
        if index==0:
            require(not c.outputs and all(s.startswith("#") for s in c.source.splitlines()),tag)
            continue
        require("expected" in c.metadata,tag)
        answers = [o.data["text/plain"].strip() for o in c.outputs if o.output_type=="execute_result"]
        targets = c.metadata.expected
        require(len(answers)>=len(targets)>0,(tag,answers,targets))
        for printed,goal in zip(answers[-len(targets):],targets,strict=True):
            number=float(printed)
            require(math.isfinite(number) and math.isclose(number,goal,abs_tol=2e-9,rel_tol=2e-9),
                    (tag,printed,goal))
            checks+=1
    if save:
        nbformat.validate(book)
        nbformat.write(book,path)
    return f"{path.name}  {checks} verified values"


def verify(paths, save=False):
    require(paths,"No notebooks found")
    # Calls use one independent kernel per file and never share a simulator.
    with ThreadPoolExecutor(max_workers=3) as pool:
        records=list(pool.map(lambda p:replay(p,save),paths))
    print("\n".join(records))
    print(f"PASS  {len(records)} notebooks")
    return records
