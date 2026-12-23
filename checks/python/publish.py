"""Build only the reports registered in the M31 claims ledger.

Run from the project root with the project Python environment active.
--write NAME renders reviewed ledger entries. --build NAME verifies every
registered text before each compilation. With no arguments only verify.
"""
import json
import re
import subprocess
import sys
from pathlib import Path
from handoff import records, require
from physics_records import verify_physics
from gauge_records import verify_gauge
from vacuum_records import verify_vacuum

root = Path(__file__).resolve().parents[2]
docs = root / "provenance"
results = root / "checks/results"
ledger = json.loads((docs / "M31-ledger.json").read_text())
start = r"""\documentclass[11pt]{article}
\usepackage[letterpaper,left=.93in,right=.93in,top=.82in,bottom=.83in]{geometry}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath,amssymb,microtype,graphicx,booktabs,xcolor}
\usepackage[hidelinks]{hyperref}
\definecolor{ink}{HTML}{15374C}
\definecolor{sea}{HTML}{076968}
\setlength{\parindent}{0pt}
\setlength{\emergencystretch}{2em}
\setlength{\abovedisplayskip}{6pt}
\setlength{\belowdisplayskip}{6pt}
\raggedbottom
\pagestyle{empty}
\begin{document}"""

def latex(text):
    # Preserve inline and display mathematics. Escape underscores in prose.
    parts = re.split(r'(\$\$.*?\$\$|\$[^$]+\$)', text, flags=re.S)
    for i in range(0, len(parts), 2):
        parts[i] = parts[i].replace('_', r'\_').replace('&', r'\&').replace('%', r'\%')
        parts[i] = re.sub(r'\[([^]]+)\]\((https://[^)]+)\)', r'\\href{\2}{\1}', parts[i])
    for i in range(1, len(parts), 2):
        if parts[i].startswith('$$'):
            parts[i] = r'\[' + parts[i][2:-2] + r'\]'
    return ''.join(parts)

def sources():
    # Count comparison instructions from each output independently.
    records()
    exact = json.loads((results / "exact.json").read_text())
    coverage = [line.split() for line in (results / "coverage.tsv").read_text().splitlines()]
    require(sorted(r[0] for r in coverage) == sorted(exact), "coverage mismatch")
    expected = [f"{i} {count}" for _, i, count in coverage]
    require(expected == (results / "witness-python.txt").read_text().splitlines(), "count mismatch")
    require(sum(v["comparisons"] for v in exact.values()) == 115276 and
            sum(int(row[2]) for row in coverage) == 22013, "unexpected aggregate")
    return exact, {key: int(n) for key, _, n in coverage}

def is_notebook(name):
    return name.startswith(("M31-notebook-","M31-continuum","M31-Windows","M31-master-provenance"))

def publication_style(name):
    # Select the bundled, disambiguated typeface for all new notebook reports.
    if not is_notebook(name):
        return start
    setup = r"""\usepackage{fontspec}
\setmainfont[Path=../notebooks/fonts/,BoldFont=SourceCodePro-Bold.otf]{SourceCodePro-Regular.otf}
\setsansfont[Path=../notebooks/fonts/,BoldFont=SourceCodePro-Bold.otf]{SourceCodePro-Regular.otf}
\setmonofont[Path=../notebooks/fonts/,BoldFont=SourceCodePro-Bold.otf]{SourceCodePro-Regular.otf}
\AtBeginDocument{\raggedright}"""
    if name=="M31-master-provenance":
        # Preserve the fixed pages and all 51 rows of the historical equation register.
        setup += r"\AtBeginDocument{\fontsize{9}{10.6}\selectfont}"
    return (start.replace(r"\usepackage[T1]{fontenc}",setup)
            .replace("lmodern,","").replace("11pt","10pt")
            .replace(".93in",".7in").replace(".82in",".66in").replace(".83in",".67in"))

def render(name, report):
    md, tex = ["# " + report["title"]], [publication_style(name)]
    seen = []
    for number, (heading, blocks) in enumerate(report["pages"], 1):
        md.append("## " + heading)
        if number > 1:
            tex.append(r"\clearpage")
        tex.append(r"{\sffamily\small\bfseries\color{sea}PENROSE \quad / \quad " +
                   latex(report["title"]) + r"\hfill " + f"{number:02d}" +
                   r"\par}\vspace{5pt}{\color{sea}\hrule}\vspace{11pt}{\sffamily\LARGE\bfseries\color{ink}" +
                   latex(heading) + r"\par}")
        for status, evidence, title, body, kind in blocks:
            require(status in ("computed", "cited", "assumed") and evidence and body, "incomplete entry")
            if status == "computed":
                require(re.search(r'\b[0-9a-f]{7,40}\b', evidence), "missing commit")
            label = status.capitalize() + " / " + evidence
            md.extend(["### " + title, "*" + label + "*"])
            tex.append(r"\vspace{10pt}{\sffamily\large\bfseries\color{ink}" + latex(title) +
                       r"\par}\nobreak{\sffamily\footnotesize\color{sea}" + latex(label) + r"\par}\nobreak\vspace{3pt}")
            if kind == "prose":
                md.append(body)
                tex.append(latex(body) + r"\par")
            elif kind in ("command","powershell"):
                shell = "powershell" if kind == "powershell" else "bash"
                md.append("```" + shell + "\n" + body + "\n```")
                tex.extend([r"{\footnotesize\begin{verbatim}",body,r"\end{verbatim}}"])
            elif kind == "figure":
                require((docs / body).is_file(), "missing figure")
                md.append("![" + title + "](" + body + ")")
                tex.append(r"\centerline{\includegraphics[width=.97\linewidth]{" + body + "}}")
            elif kind == "table":
                header, *rows = body
                md.append("\n".join("| " + " | ".join(row) + " |" for row in
                                   [header, ["---"] * len(header), *rows]))
                fmt = r"@{}lp{.54\linewidth}rrl@{}" if len(header)==5 else r"@{}lp{.73\linewidth}@{}"
                tex.append(r"{\small\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.18}\begin{tabular}{" +
                           fmt + r"}\toprule " + " & ".join(header) + r" \\ \midrule")
                for row in rows:
                    if len(header)==5:
                        key, desc, primary, common, result = row
                        require(primary == str(exact[key]["comparisons"]) and
                                common == str(counts[key]) and result=="Pass", key)
                        seen.append(key)
                    tex.append(" & ".join(map(latex,row)) + r" \\")
                tex.append(r"\bottomrule\end{tabular}\par}")
            else:
                raise ValueError(kind)
    if name == "M31-checks-provenance":
        require(sorted(seen)==sorted(exact), "incomplete report")
    tex.append(r"\end{document}")
    return {".md":"\n\n".join(md)+"\n", ".tex":"\n".join(tex)+"\n"}

def gate():
    # Reject even a single additional sentence in either source format.
    verify_physics()
    if sys.argv[1:] != ["--regenerate-gauge"]:
        verify_gauge()
    if sys.argv[1:] != ["--regenerate-vacuum"]:
        verify_vacuum()
    if "M31-Windows-provenance" in ledger:
        # A compatibility result must remain labelled by its actual host.
        course=root/"notebooks"
        records11=(course/"results/windows-compatibility.txt").read_text().splitlines()
        names=sorted(f.name for f in (course/"windows").glob("*.ipynb"))
        values=[line.split() for line in records11 if ".ipynb" in line]
        require(len(names)==27 and [v[0] for v in values]==names,"Windows edition coverage")
        require(sum(int(v[1]) for v in values)==242 and "No native Windows run" in records11[-1],
                "Windows edition evidence scope")
    if "M31-continuum" in ledger:
        # Bind the publication to the exact evidence of the five evaluators.
        source=root/"physics/continuum"
        import hashlib
        for row in (source/"evidence.sha256").read_text().splitlines():
            digest,path=row.split(maxsplit=1)
            require(hashlib.sha256((root/path).read_bytes()).hexdigest()==digest,
                    "changed continuum evidence "+path)
        rows=(source/"results/python.csv").read_bytes()
        require(len(rows.splitlines())==747,"continuum record count")
        for language in ("c","javascript","wolfram","rust"):
            require((source/("results/"+language+".csv")).read_bytes()==rows,"charge mismatch")
        for record in ("precision.csv","cvode.csv"):
            require((source/"results"/record).read_bytes()==(root/"physics/vacuum/results"/record).read_bytes(),
                    "changed control "+record)
    for name, report in ledger.items():
        for ext, expected in render(name,report).items():
            require((docs / (name+ext)).read_text()==expected, "unregistered change in "+name+ext)

if __name__ == "__main__":
    exact, counts = sources()
    if sys.argv[1:] and sys.argv[1:] not in (["--regenerate-gauge"],["--regenerate-vacuum"]):
        mode, item = sys.argv[1:]
        require(mode in ("--build","--write") and item in ledger,"invalid arguments")
        if mode=="--write":
            for suffix, body in render(item,ledger[item]).items():
                (docs / (item+suffix)).write_text(body)
        else:
            for _ in range(2):
                gate()
                if item == "M31-notebook-provenance":
                    subprocess.run([sys.executable,"notebooks/author/manual.py","check"],cwd=root,check=True)
                    subprocess.run([sys.executable,"notebooks/author/books.py","check"],cwd=root,check=True)
                compiler = "xelatex" if is_notebook(item) else "pdflatex"
                subprocess.run([compiler,"-interaction=nonstopmode","-halt-on-error",item+".tex"],
                               cwd=docs,check=True)
            log=(docs/(item+".log")).read_text()
            require("Overfull" not in log and "Missing character" not in log, "layout error")
            info=subprocess.check_output(["pdfinfo",docs/(item+".pdf")],text=True)
            require(int(re.search(r"Pages:\s+(\d+)",info)[1])==len(ledger[item]["pages"]), "unexpected pagination")
    gate()
