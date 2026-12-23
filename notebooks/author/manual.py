"""Generate the two complete reading routes in Markdown and XeLaTeX.
Run from penrose. All three delivery formats use the same registered paragraphs.
The gate is run before each of the two passes that establish PDF destinations.
"""
from books import *
import re, subprocess, shutil
from itertools import groupby
WORK=ROOT/"build"/"manual"
WORK.mkdir(parents=True,exist_ok=True)
prelude=r"""\documentclass[10pt]{article}
\usepackage[letterpaper,top=.62in,bottom=.7in,left=.65in,right=.65in,footskip=.4in]{geometry}
\usepackage{fontspec,xcolor,graphicx,fancyhdr}
\usepackage[hidelinks,unicode,pdfauthor={Penrose project},pdftitle={M31 | rustSolveIt notebooks}]{hyperref}
\setmainfont[Path=notebooks/fonts/,BoldFont=SourceCodePro-Bold.otf]{SourceCodePro-Regular.otf}
\setmonofont[Path=notebooks/fonts/,BoldFont=SourceCodePro-Bold.otf]{SourceCodePro-Regular.otf}
\setsansfont[Path=notebooks/fonts/,BoldFont=SourceCodePro-Bold.otf]{SourceCodePro-Regular.otf}
\definecolor{sea}{HTML}{006B63}
\definecolor{ink}{HTML}{15344C}
\definecolor{warm}{HTML}{993A19}
\definecolor{paper}{HTML}{EBF4F3}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}
\pagestyle{fancy}
\fancyhf{}\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\color{sea}\fontsize{8}{10}\selectfont PENROSE   /   M31   /   rustSolveIt}
\fancyfoot[R]{\color{ink}\fontsize{9}{10}\selectfont\bfseries\thepage}
\newcommand{\kicker}[2]{{\color{sea}\bfseries\fontsize{10}{13}\selectfont #1\hfill #2\par}\vspace{5pt}{\color{sea}\hrule}\vspace{8pt}}
\newcommand{\heading}[1]{{\bfseries\fontsize{19}{23}\selectfont #1\par}\vspace{6pt}}
\newcommand{\step}[1]{\vspace{5pt}{\color{sea}\bfseries\fontsize{11}{13}\selectfont #1\par}\vspace{2pt}}
\newcommand{\linecode}[1]{\noindent\begingroup\setlength{\fboxsep}{2pt}\colorbox{paper}{\makebox[\dimexpr\linewidth-4pt\relax][l]{\hspace{3pt}\ttfamily\fontsize{8.65}{10}\selectfont\strut #1}}\endgroup\par}
\raggedright\raggedbottom
\begin{document}
\color{ink}"""
# Escape terminal punctuation while preserving one instruction per line.
def escape(line):
    return "".join({chr(34):r"\char34{}",chr(39):r"\char39{}","-":r"\char45{}","\\":r"\textbackslash{}","_":r"\_","#":r"\#","%":r"\%","$":r"\$",
                     "&":r"\&","<":r"\textless{}",">":r"\textgreater{}","^":r"\textasciicircum{}",
                     "{":r"\{","}":r"\}"}.get(c,c) for c in line)
def blocks(content):
    m,t=[],[]
    for command,lines in groupby(content.splitlines(),lambda s:s.startswith("    ")):
        if command:
            raw=[v[4:] for v in lines]
            fence=chr(96)*3
            m.append(fence+"\n"+"\n".join(raw)+"\n"+fence)
            t.extend([r"\vspace{2pt}"]+[r"\linecode{"+escape(v)+"}" for v in raw]+[r"\vspace{2pt}"])
        else:
            for line in lines:
                if not line:continue
                if re.match(r"^[1-7]\. ",line):
                    m.append("#### "+line)
                    t.append(r"\step{"+escape(line)+"}")
                else:
                    m.append(line)
                    t.append(escape(line)+r"\par")
    return m,t

def render():
    m=["# M31 rustSolveIt notebooks"]
    t=[prelude]
    # Each platform gets an index with one direct link per learner per notebook.
    for i,(osname,system) in enumerate(OS.items()):
        if i:t.append(r"\clearpage")
        t.extend([r"\pdfbookmark[0]{"+system+"}{index-"+osname+"}",
                  r"\kicker{M31   /   rustSolveIt}{"+system+r"}",
                  r"\heading{Choose your notebook}",
                  r"{\fontsize{10}{13}\selectfont Each entry opens a complete guide for one audience. Each guide includes installation, execution, interpretation and verification.\par}\vspace{12pt}"])
        m.append("## "+system+"  /  Choose your notebook")
        rows=["| Notebook | Research physicist | High school student |","|---|---|---|"]
        for j,key in enumerate(examples):
            name=key+".ipynb"
            anchor=osname+"-"+key
            first=4+108*i+4*j
            rows.append(f"| {name} | [Research guide](#{anchor}-0) | [Student guide](#{anchor}-2) |")
            t.append(r"{\fontsize{10}{13}\selectfont\bfseries "+name+r"\hfill "
                     +r"\hyperlink{"+anchor+r"-0}{\color{sea}Research "+f"{first:03d}"+r"}\quad "
                     +r"\hyperlink{"+anchor+r"-2}{\color{warm}Student "+f"{first+2:03d}"+r"}\par}\vspace{5pt}")
        m.append("\n".join(rows))
        t.append(r"\vspace{10pt}\step{Reading a command}\fontsize{9.5}{12}\selectfont Copy one shaded line at a time. The I in rustSolveIt is a capital letter. Compare I, l and 1 in Source Code Pro. Use the native operating system shown at the top of this page.\par")
        m.append("Copy one command line at a time. The I in rustSolveIt is a capital letter. Compare I, l and 1 in Source Code Pro. Use the native operating system named in the heading.")
    for osname,system in OS.items():
        for key in examples:
            for i,(level,topic,content) in enumerate(pages(osname,key)):
                name=key+".ipynb"
                anchor=f"{osname}-{key}-{i}"
                m.append(f'<a id="{anchor}"></a>\n\n### {system}  /  {name}  /  {level}  /  {topic}')
                t.extend([r"\clearpage",r"\hypertarget{"+anchor+r"}{}%",
                          r"\kicker{"+system+"   /   "+level+r"}{"+topic+"   "+str(i%2+1)+" of 2}",
                          r"\heading{"+name+"}",
                          r"\fontsize{9.25}{11.65}\selectfont"])
                a,b=blocks(content)
                m.extend(a)
                t.extend(b)
    t.append(r"\end{document}")
    return {"md":"\n\n".join(m)+"\n","tex":"\n".join(t)+"\n"}

def check():
    gate()
    for suffix,content in render().items():
        if (ROOT/("instructions."+suffix)).read_text(encoding="utf8")!=content:
            raise ValueError("Unregistered instruction in "+suffix)

def compile_pdf():
    for iteration in (1,2):
        check()
        with (WORK/"terminal.txt").open("w") as f:
            subprocess.run(["xelatex","-halt-on-error","-interaction=nonstopmode",
                            "-output-directory="+str(WORK),"instructions.tex"],cwd=ROOT,
                           stdout=f,stderr=f,check=True,timeout=125)
    log=(WORK/"instructions.log").read_text()
    assert not re.search("Overfull|Missing character|undefined references",log)
    pdf=WORK/"instructions.pdf"
    info=subprocess.check_output(["pdfinfo",str(pdf)],text=True)
    assert re.search(r"Pages:\s+327\b",info)
    shutil.copyfile(pdf,ROOT/pdf.name)
    print("Verified 327 pages")

if __name__=="__main__":
    if sys.argv[1:]==["write"]:
        gate()
        for ext,source in render().items():
            (ROOT/("instructions."+ext)).write_text(source,encoding="utf8")
    elif sys.argv[1:]==["build"]:compile_pdf()
    elif sys.argv[1:]==["check"]:check()
    else:raise ValueError("Choose write, build or check.")
