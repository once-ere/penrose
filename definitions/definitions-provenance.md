# Toward Quantum Gravity · Extraction provenance

## What the entries represent

Patrick Lee Nash dated the manuscript with the suffix rev2 on 28 November 2026. The unsuffixed manuscript bears the date 30 November 2026. The extraction keeps both readings. Commit 9b2b21e records the four inputs below. Each line count includes blank lines.

    28 November   toward_quantum_gravity rev2.md     1,889 lines
    28 November   toward_quantum_gravity rev2.tex    2,155 lines
    30 November   toward_quantum_gravity.md            433 lines
    30 November   toward_quantum_gravity.tex           769 lines

The parser reads each format separately. It removes formatting around lists and headings, converts the LaTeX math delimiters to Markdown delimiters for comparison, and treats consecutive spaces and line breaks as one space. It compares the resulting text, including the contents of formulas. Numbering begins at line 1. Two definitions on one line may share a location.

The earlier glossary has 55 entries and the later one has 36. A heading may cover several terms. The last entry on 28 November begins within a paragraph with the words “An isodoublet of Dirac spinors” and has no colon. The 91 dated entries have 68 distinct headings after ignoring case, terminal punctuation and the difference between one and two hyphens.

## Definitions outside the glossaries

The 103 passages include the two abstracts and preserve the context of definitions in the exposition. A passage can join several paragraphs and a displayed equation. The 233 index rows cover every glossary entry and every selected passage. An index topic may be an editorial description. The choice of passages for definitions without explicit labels is editorial.

The symbol lists comprise 15 groups on 28 November and 27 on 30 November. Each occurrence keeps its date, group and position. For example, the 30 November list uses G for the gauge group in group 05, the total pair coupling in group 10 and Newton’s constant in group 24. In groups 09 and 25, m denotes the bare mass and a pair mass respectively. The extraction preserves these local meanings. One further quotation reproduces the description of the checks named GT01 through GT28.

## How the words were counted

A written form consists of letters and digits, allowing internal runs of apostrophes and hyphens. Other punctuation separates forms. Capitalization matters. The shorter vocabulary contains 2,022 distinct forms in the quotations outside delimited mathematics. It accepts forms starting with a letter or with digits followed by a hyphen and a letter.

The full count includes every line of each input, including equations, formatting commands and references. There are 2,678 distinct forms. In the file order printed here, the totals are 19,730, 20,164, 6,148 and 6,395. For example, lowercase spinor occurs 57, 57, 27 and 27 times. Combining the formats would count much of the same writing twice.

## Verification and limits

All 237 quotations matched both cited source spans after formatting normalization. A second program counted the words character by character, independently of the parser. It matched both word lists in Markdown, LaTeX and the 116-page PDF, including all four counts on every row of the full inventory. It checked 376 internal Markdown links, 348 PDF links and 338 printed index page references.

The build compares each source and the complete generated text with the registered records before each typesetting pass. In a separate test, an added sentence in memory caused rejection in each of the four generated text files. The unchanged originals passed. The ledger preserves source line ranges, text, column counts and SHA-256 file digests for detecting changes.

The reviewer definition_language examined the terminology. The independent reviewer definitions_text examined the introductions, headings and representative source records. The review led to a correction distinguishing terms in both glossaries from terms in the body alone. The automated comparison covered all rows. The activity record identifies the reviewers and their replies.

The scientific statements are attributed quotations. The extraction checks wording, notation and counts. Independent verification of the scientific conclusions is NOT COMPUTED. The owner suspended the six-minute limit for this task.

## Reproducing the checks

The project Mac used Python 3.12.13, pypdf 7.4.2, Poppler pdftotext 26.12.0, XeLaTeX from TeX Live 2026 and the bundled Source Code Pro fonts. In a fresh terminal run the following commands in order. A failed check reports an error and must be investigated before publication.

    cd /Users/nsh/Developer/github/penrose
    source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
    python definitions/tools/extract.py
    python definitions/tools/organize.py
    python definitions/tools/publish.py check
    python definitions/tools/publish.py test
    python definitions/tools/publish.py build
    python definitions/tools/verify.py

The first two programs compare the input pairs and report the index coverage. The next commands compare the registered text, test rejection and run two XeLaTeX passes for each PDF. The final command checks sources, quotations, word tables and destinations. It uses the page labels written by the build.

To regenerate the same edition from the approved records, the following commands write the text files, build the PDFs and repeat the independent check. The register operation is reserved for an intentionally revised edition because it replaces the comparison records.

    cd /Users/nsh/Developer/github/penrose
    source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
    python definitions/tools/publish.py write
    python definitions/tools/publish.py build
    python definitions/tools/verify.py
