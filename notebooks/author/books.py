"""Assemble posim notebooks and retain a complete text ledger for independent review.
Run 'python notebooks/author/books.py freeze' only to propose a new text release.
The build and verification paths both require the registered text.
"""
import base64
from collections import defaultdict
import json
import sys
from pathlib import Path
import nbformat as nb
from examples import ROOT,HERE,examples,commands
from guides import OS,LEVEL,guide
from lessons import lessons
from finite import program

RESULTS=HERE/"results"
CLAIMS=RESULTS/"claims.json"
plots=json.loads((RESULTS/"media.json").read_text())
exact=json.loads((ROOT/"checks/results/exact.json").read_text())
finite=json.loads((RESULTS/"finite.json").read_text())
assert len(lessons)==len(examples)==len(plots)==27
assert set(exact)==set(finite) and len(finite)==104
assert sum(e["count"] for e in finite.values())==22013
diagrams=json.loads((RESULTS/"diagrams.json").read_text())
backing="N02 at f3a076a • N04 at 117a9c6 and 22cc703"
def reference(key):
    return backing+(" • Diagram at 0ce7e1d" if key in diagrams else "")
finite_source="N05 at 86aa73c • exact evaluation at b92385b"
teaching="""Run each cell in order. The first line defines the function. Its parameters follow the same order as the arguments in each call. Parentheses delimit a negative input. Change one input in a copy and predict the result before executing it."""
checking="""Each numbered experiment below reconstructs its arithmetic from the input constants. Expand a folded cell at its left edge to inspect the operations. A name beginning with r stores an intermediate real number. Each comparison contributes its multiplicity to the total when it passes. For equality the absolute difference must be smaller than 0.00000001. For inequality it must reach that threshold. Compare the returned integer with the stated count. A finite floating-point test can miss a small discrepancy. A separate rational calculation checks the same pairs exactly. Neither test alone establishes a universal identity."""
scope="""Model assumptions and interpretations beyond the named tests are NOT COMPUTED. Each numerical example checks the displayed function at the stated inputs. The figure and video retain their original samples when code is edited."""

def pages(osname,key):
    """The exact same paragraphs and commands are printed in all three locations."""
    for i,level in enumerate(LEVEL):
        for j,text in enumerate(guide(osname,key,bool(i))):
            yield level,("Installation" if j==0 else "Execution"),text

def instructions(osname,key):
    lines=[f"rustSolveIt   /   {OS[osname]}   /   {key}.ipynb"]
    for level,title,content in pages(osname,key):
        lines.extend(["",level+"   /   "+title,"",*content.splitlines()])
    return "\n".join(("# "+s) if s else "#" for s in lines)

def registry():
    """All narrative claims, including the repeated command text and exercise answers."""
    entries={}
    for key,l,p in zip(examples,lessons,plots,strict=True):
        assert p["key"]==key
        entries[key]={"status":"computed","evidence":l["evidence"]+" • "+reference(key),
                      "text":l,"diagram":diagrams.get(key),"graph":p,"examples":examples[key]}
    return json.loads(json.dumps(dict(
        science=entries,limits={"status":"assumed","text":scope},
        guidance={"status":"assumed","text":teaching},
        reconstruction={"status":"computed","evidence":finite_source,
          "text":checking,"identifiers":{k:dict(description=exact[k]["description"],**v) for k,v in finite.items()}},
        instructions={"status":"cited","reference":"N01 at 84e7b2e and N03 at 441b2b7, installation and execution pages for each named file",
          "platforms":{o:{k:list(pages(o,k)) for k in examples} for o in OS}})))

def gate():
    if registry()!=json.loads(CLAIMS.read_text(encoding="utf8")):
        raise ValueError("Unregistered lesson, media, check, command or instruction text")

def attachment(name,alt):
    data=base64.b64encode((HERE/"media"/name).read_bytes()).decode("ascii")
    return nb.v4.new_markdown_cell(f"![{alt}](attachment:{name})",
                          attachments={name:{"image/png":data}})

def construct(osname,key,index,tests):
    lesson=lessons[index-1]
    ex=examples[key]
    plot=plots[index-1]
    cells=[nb.v4.new_code_cell(instructions(osname,key))]
    def md(text):
        cells.append(nb.v4.new_markdown_cell(text))
    def code(text,value,fold=False):
        meta=dict(expected=[value])
        if fold:meta["jupyter"]={"source_hidden":True}
        cells.append(nb.v4.new_code_cell(text,metadata=meta))
    md(f"**M31   /   {index:02}   /   {OS[osname]}**\n\n# {lesson['question']}\n\n"
       f"{lesson['intuition']}\n\n**Evidence for this lesson**  \n{lesson['evidence']} • {reference(key)}\n\n{scope}")
    md("## Derivation and assumptions\n\n"+lesson["derivation"])
    if key in diagrams:
        cells.append(attachment(key+"-diagram.png",diagrams[key]))
    md("## Worked examples\n\n"+teaching)
    calls=list(commands(ex))
    for j,row in enumerate(ex["cases"],1):
        code((calls[0]+"\n" if j==1 else "")+calls[j],row[-1])
    md("## "+plot["title"]+"\n\n"+plot["condition"]+f" • {plot['samples']} samples")
    cells.append(attachment(key+".png",plot["title"]))
    md(lesson["plot"]+"\n\n"+f"[Play the ten-second video](../media/{key}.mp4)   •   "
       f"[Open the plotted values](../media/{key}.csv)\n\nThe movie advances through the plotted samples. Its playback speed is for viewing.")
    md("## Try it on paper\n\n"+lesson["challenge"])
    md("### Worked answer\n\n"+lesson["answer"])
    if tests:
        md(f"## Reconstructed program checks\n\n**{finite_source}**\n\n{checking}")
        for ident,body,call,n,pairs in tests:
            md(f"### {ident}  /  "+exact[ident]["description"]+
               f"\n\nExpected count **{n}**. Distinct comparisons **{pairs}**.")
            code(body+"\n"+call,n,True)
    for j,c in enumerate(cells):
        c.id=f"m31-{index:02}-{j:03}"
    return nb.v4.new_notebook(cells=cells,metadata=dict(kernelspec=dict(
        name="posim",display_name="posim (physical_object)",language="posim")))

def assemble(write,only=None):
    gate()
    groups=defaultdict(list)
    for ident,k,body,call,n,pairs in program():
        groups[k].append((ident,body,call,n,pairs))
    for osname in OS:
        if only and osname!=only:continue
        dest=HERE/osname
        dest.mkdir(exist_ok=True)
        for index,key in enumerate(examples,1):
            b=construct(osname,key,index,groups[index])
            path=dest/(key+".ipynb")
            nb.validate(b)
            if write:
                nb.write(b,path)
            else:
                saved=nb.read(path,as_version=4)
                nb.validate(saved)
                for c,v in zip(saved.cells,b.cells,strict=True):
                    assert c.source==v.source and c.get("attachments")==v.get("attachments"),path
                    assert c.metadata.get("expected")==v.metadata.get("expected"),path
        print(osname,len(examples),"notebooks",sum(map(len,groups.values())),"reconstructions")

if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="freeze":
        CLAIMS.write_text(json.dumps(registry(),indent=2,ensure_ascii=False)+"\n",encoding="utf8")
    elif mode in ("build","check"):
        assemble(mode=="build",sys.argv[2] if len(sys.argv)>2 else None)
    elif mode in OS:
        gate()
        import lab,verify
        lab.prepare(mode)
        verify.verify(sorted((HERE/mode).glob("*.ipynb")),save=True)
    else:raise ValueError(mode)
