"""N06. Keep the output from successful fresh kernel runs, plus the stage index.
Run after books.py has completed for all three platforms with output redirected
to build/{platform}-run.log. Record only validated totals, never connection data.
"""
from books import ROOT,HERE,RESULTS,OS,examples,finite,json
from lab import SOURCES
import subprocess

# Lesson numbers for every existing commit, including administrative changes.
# Numbering follows git log --reverse through the final pre-course commit.
coverage=[
 "01","01","01","01","01","02-09","02-09","02-09","02-09","01,02-09","01,02-09","01,02-09",
 "10-11","13-15","10-15,27","16-18","10-18","10-12","10-18","01,27","11,27","01","01",
 "19-20","21","19-21,27","19-20","20-21","19-21","19-21,27","24,27","24,27","22-24",
 "23","25-26","24,27","22-26","22-26","27","10,25","27","24","22-27","27"]
stages=subprocess.check_output(["git","log","--reverse","--format=%H%x09%s","5cd455b"],cwd=ROOT,text=True).splitlines()
index=["lessons\tcommit\tstage"]
for span,event in zip(coverage,stages,strict=True):
    index.append(span+"\t"+event)
(RESULTS/"stages.tsv").write_text("\n".join(index)+"\n")

expected=[]
for n,(key,ex) in enumerate(examples.items(),1):
    cnt=len(ex["cases"])+sum(v["lesson"]==n for v in finite.values())
    expected.append(f"{key}.ipynb  {cnt} verified values")
expected.append("PASS  27 notebooks")
session=[]
for system in OS:
    log=(ROOT/"build"/(system+"-run.log")).read_text().splitlines()
    assert log[-len(expected):]==expected,system
    session.append("N06 • macOS Apple Silicon host • "+system+" source • "+SOURCES[system][1])
    session.extend(log[-len(expected):])
assert (RESULTS/"ubuntu-native.txt").read_text().splitlines()[-len(expected):]==expected
(RESULTS/"sessions.txt").write_text("\n".join(session)+"\n")
print(len(stages),"project stages.",len(OS),"hosted editions and one Linux run.")
