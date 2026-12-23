"""Mechanical comparison of all 81 books, their two comment guides and printed pages.
Requires the authoring environment with pypdf, Poppler, ffprobe and PowerShell.
Replays are separate. This script never accepts saved values as fresh runs.
"""
from manual import check,assemble,ROOT,HERE,RESULTS,pages,examples,OS,subprocess,instructions,nb
import math
from pypdf import PdfReader

def compact(t):
    # Prose apostrophes can be curly. Commands are checked literally below.
    return "".join(t.replace("’","'").split())

def compare():
    check()
    assemble(False)
    path=ROOT/"instructions.pdf"
    pdf=PdfReader(path)
    destinations=pdf.named_destinations
    text=subprocess.check_output(["pdftotext","-raw",str(path),"-"],text=True).split("\f")
    assert len(pdf.pages)==327
    p=3
    lines=0
    scripts=set()
    outputs=0
    for j,osname in enumerate(OS):
        links=[x.get_object()["/A"]["/D"] for x in pdf.pages[j]["/Annots"]]
        assert len(links)==54
        for key in examples:
            book=nb.read(HERE/osname/(key+".ipynb"),as_version=4)
            assert book.cells[0].source==instructions(osname,key)
            assert not book.cells[0].outputs and book.cells[0].execution_count==1
            for c in book.cells[1:]:
                if c.cell_type!="code":continue
                goal,=c.metadata.expected
                actual=float(c.outputs[-1].data["text/plain"])
                assert math.isclose(actual,goal,rel_tol=2e-9,abs_tol=2e-9)
                outputs+=1
            for i,(level,title,source) in enumerate(pages(osname,key)):
                anchor=f"{osname}-{key}-{i}"
                if i%2==0:
                    assert anchor in links
                    assert pdf.get_destination_page_number(destinations[anchor])==p
                assert key+".ipynb" in text[p] and level in text[p]
                assert compact(source) in compact(text[p]),(p,osname,key)
                for line in source.splitlines():
                    if not line.startswith("    "):continue
                    cmd=line.strip()
                    assert cmd in text[p].splitlines(),(p,cmd)
                    lines+=1
                    if osname=="windows" and cmd.startswith(("winget ","rustc ","rustup ","git ","uv ","New-Item ","Set-Location ",r".\build")):
                        scripts.add(cmd)
                p+=1
    assert p==327 and outputs==726
    # Use the native PowerShell parser. Never execute a student's install commands.
    sample=ROOT/"build"/"manual"/"parse.ps1"
    sample.write_text("\n".join(sorted(scripts))+"\n")
    ps=("$t=$null; $e=$null; [void][System.Management.Automation.Language.Parser]::"
        "ParseFile((Resolve-Path 'build/manual/parse.ps1'),[ref]$t,[ref]$e); "
        "if ($e.Count -gt 0) { Write-Output $e; exit 1 }")
    subprocess.run(["pwsh","-NoProfile","-NonInteractive","-Command",ps],check=True,timeout=25)
    return (f"N07  {p} pages, 162 correct index destinations, 324 complete page texts\n"
            f"{lines} verbatim command, value and source lines. {len(scripts)} distinct PowerShell commands parsed\n"
            f"81 complete comment cells. {outputs} saved values agree with registered predictions\n")

if __name__=="__main__":
    summary=compare()
    print(summary)
    (RESULTS/"manual.txt").write_text(summary)
