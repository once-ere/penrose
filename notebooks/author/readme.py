"""Generate README from the registered guide text. Compare before both PDF passes.
Run from penrose with python notebooks/author/readme.py build or check.
"""
import json,sys,subprocess,shutil
from manual import prelude,blocks,escape,check as check_manual,ROOT,HERE,pages,OS,examples,plots
from guides import ENV
from books import RESULTS

file=RESULTS/"readme.json"
build=ROOT/"build"/"readme"
build.mkdir(exist_ok=True,parents=True)
key="19-gauge"

def registration():
    return dict(
        introduction=dict(status="computed",evidence="N02 f3a076a, N04 117a9c6, N05 86aa73c, N06 and N07 17e1267",
            paragraphs=[
            "Explore the M31 project with 27 executable lessons. Start with the geometry of space and time, test the proposed dark spinor model and examine how the evidence changes from a calculation with finitely many modes to a question about a quantum field.",
            "Choose the operating system you are using and the explanation you prefer. Each route installs the software, opens a worked example and checks its result. The example uses 19-gauge.ipynb. Replace that filename with any entry in the catalogue to open a different lesson.",
            "Each edition contains 138 worked evaluations and all 104 reconstructed program checks. Lessons 02 through 09 include the detailed arithmetic cells. Expand a folded cell to inspect the operations. A graph and its ten-second movie retain the original samples after an edit.",
            "Python starts JupyterLab. Its posim kernel forwards cell commands to a persistent rustSolveIt process. Enter the demonstration expressions in notebook cells and installation commands in a terminal. All editions use the same mathematical inputs.",
            "All editions ran on Apple Silicon using their own source trees. The Ubuntu edition also ran on Ubuntu Arm Linux. The Windows edition passed compilation checks for the Windows target."]),
        limits=dict(status="cited",reference="N06 at 17e1267 and verification record at 31e0fc2, pages 1 to 3",paragraphs=["A native Windows 11 run was outside the original verification. Its result is NOT COMPUTED here.",
            "Treat model assumptions separately from measured properties of nature. A finite test establishes its stated case. A full interacting continuum vacuum is NOT COMPUTED by the lessons."]),
        diagram=dict(status="computed",evidence="DG05 6269e3f and diagram 0ce7e1d",text="Six rotations of a dark spinor"),
        catalogue=dict(status="computed",evidence="N04 117a9c6 and 22cc703, N06 17e1267",titles=[(p["key"],p["title"]) for p in plots]),
        guides=dict(status="cited",reference="Installation and execution text N07 at 17e1267, pages 76 to 79, 184 to 187 and 292 to 295",
            text={o:list(pages(o,key)) for o in OS}),
        verify=dict(revision="git rev-parse HEAD",status="computed",evidence="N06 and N07 17e1267, N08 93582d6",
            text=["Use one command below in the project directory for your operating system after installation. It discards saved results in memory, starts a new kernel for each file and compares each answer with its registered prediction. It leaves the distributed files unchanged.",
                  "A complete pass prints 27 filenames and ends with PASS  27 notebooks. Each edition has 242 expected values. A failed or interrupted run is incomplete. Save the first error, filename, operating system and revision before repeating it.",
                  "The plotted values and movies are in notebooks/media. Each file uses the lesson name and the extension .csv or .mp4. The graph is embedded in the notebook. Keep the directory structure intact so that links continue to work.",
                  "The folders checks and physics contain the source of the mathematical and physical tests. The folder notebooks/author contains the generators. The folder notebooks/results holds the comparison counts and the stage history. Generated software and temporary build products stay under build.",
                  "The project installs fonts in its own JupyterLab profile. Use the project launcher for that profile and the matching Rust binary. Keep original notebooks unchanged by experimenting in a copy. To see your current Git revision run the command below."],
            commands={o:f"{ENV[o]} notebooks/lab.py {o} --verify" for o in OS}))

def render():
    check_manual()
    data=json.loads(file.read_text())
    assert json.loads(json.dumps(registration()))==data,"Unregistered README text"
    intro=data["introduction"]
    m=["# Penrose  /  M31 with rustSolveIt"]
    t=[prelude,r"\kicker{PENROSE   /   M31}{JupyterLab}",r"\heading{M31 with rustSolveIt}"]
    def para(text):
        m.append(text)
        t.append(escape(text)+r"\par\vspace{7pt}")
    def chapter(title):
        m.append("## "+title)
        t.append(r"\clearpage\kicker{M31   /   rustSolveIt}{Penrose}\heading{"+escape(title)+"}")
    def lines(body):
        a,b=blocks(body)
        m.extend(a)
        t.extend(b)
    for s in intro["paragraphs"][:2]:para(s)
    m.append("| Platform | Research physicist | High school student |\n|---|---|---|\n"+"\n".join(
        f"| {label} | [Install and run](#{o}-research) | [Install and run](#{o}-student) |" for o,label in OS.items()))
    for j,(o,label) in enumerate(OS.items()):
        t.append(r"\step{"+label+r"\hfill\hyperlink{"+o+"-research}{Research "+str(3+4*j)+r"}\quad\hyperlink{"+o+"-student}{Student "+str(5+4*j)+"}}")
    t.append(r"\vspace{10pt}")
    for s in intro["paragraphs"][2:]:para(s)
    for s in data["limits"]["paragraphs"]:para(s)
    para("Verification records  /  "+intro["evidence"])
    para("Guide sources  /  "+data["guides"]["reference"])
    para("Diagram evidence  /  "+data["diagram"]["evidence"])
    m.append("!["+data["diagram"]["text"]+"](notebooks/media/19-gauge-diagram.png)")
    t.append(r"\includegraphics[width=.94\linewidth]{notebooks/media/19-gauge-diagram.png}")
    chapter("Lesson catalogue")
    catalogue=["| Filename | Experiment | Video |","|---|---|---|"]
    for k,title in data["catalogue"]["titles"]:
        catalogue.append(f"| {k}.ipynb | {title} | [Play](notebooks/media/{k}.mp4) |")
        t.append(r"{\fontsize{9}{12}\selectfont\textbf{"+k+r".ipynb}\hfill "+escape(title)+r"\par}\vspace{6pt}")
    m.append("\n".join(catalogue))
    para("Catalogue evidence  /  "+data["catalogue"]["evidence"])
    for o,label in OS.items():
        for i,(level,topic,text) in enumerate(data["guides"]["text"][o]):
            t.append(r"\clearpage")
            if i%2==0:
                anchor=o+("-research" if i==0 else "-student")
                m.append(f'<a id="{anchor}"></a>\n\n## {label} for the {level.lower()}')
                t.append(r"\hypertarget{"+anchor+"}{}%")
            m.append("### "+topic)
            t.extend([r"\kicker{"+label+"   /   "+level+"}{"+topic+"}",
                      r"\heading{19-gauge.ipynb}",r"\fontsize{9.25}{11.65}\selectfont"])
            lines(text)
    chapter("Check the entire edition")
    verify=data["verify"]
    para(verify["text"][0])
    for o,label in OS.items():
        m.append("### "+label)
        t.append(r"\step{"+label+"}")
        lines("    "+verify["commands"][o])
    for s in verify["text"][1:]:para(s)
    lines("    "+verify["revision"])
    para("Verification records  /  "+verify["evidence"])
    t.append(r"\end{document}")
    return {"md":"\n\n".join(m)+"\n","tex":"\n".join(t)+"\n"}

def check():
    for ext,s in render().items():
        assert (ROOT/("README."+ext)).read_text()==s,"Unregistered change to "+ext

def compile_book():
    for ext,s in render().items():
        (ROOT/("README."+ext)).write_text(s)
    for i in range(2):
        check()
        with (build/"run.txt").open("w") as h:
            subprocess.run(["xelatex","-interaction=nonstopmode","-halt-on-error","-output-directory="+str(build),"README.tex"],
                            stdout=h,check=True,timeout=65)
    log=(build/"README.log").read_text()
    assert "Overfull" not in log and "Missing character" not in log
    pdf=build/"README.pdf"
    pages_pdf=subprocess.check_output(["pdftotext","-raw",str(pdf),"-"],text=True).split("\f")
    assert len(pages_pdf)==16
    data=registration()
    for j,o in enumerate(OS):
        for i,(_,_,source) in enumerate(data["guides"]["text"][o]):
            for cmd in source.splitlines():
                if cmd.startswith("    "):assert cmd.strip() in pages_pdf[2+4*j+i].splitlines(),cmd
        assert data["verify"]["commands"][o] in pages_pdf[14]
        assert all((HERE/o/(k+".ipynb")).is_file() for k in examples)
    assert all((HERE/"media"/(k+".mp4")).is_file() for k in examples)
    shutil.copyfile(pdf,ROOT/pdf.name)
    print("R04  15 pages, 6 complete routes, 81 matching lesson names, 27 movies and exact command text")

if __name__=="__main__":
    if sys.argv[1:]==["register"]:file.write_text(json.dumps(registration(),indent=2)+"\n")
    elif sys.argv[1:]==["build"]:compile_book()
    elif sys.argv[1:]==["check"]:check()
    else:raise ValueError("Choose register, build or check")
