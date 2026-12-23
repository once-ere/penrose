---
title: "Interruption of the M31 expansion review"
author: "Penrose project / Provenance / 23 December 2026 UTC"
---

# Reason for the interruption

**Record.** The owner authorized resumption after the trace terminology finding at b1549f0 and suspended A5. Rule B4 remained in effect. The independent reviewer terminology_resumed stopped the new review at line 101 of the draft provenance, repeated at line 1632 of its proposed ledger.

**Record.** I wrote “half derivatives” in a list of computed quantities. The quotation identifies the error. I omitted the words that distinguish a numerical factor of one half from the order of differentiation. The reviewer identified this ambiguity by comparing the list with the equation on line 239 of the draft manuscript.

**Definition.** Write $x$ for a real amplitude ratio and $V(x)$ for a differentiable potential. The intended expression $V'(x)/2$ means one half of the ordinary first derivative of $V$ with respect to $x$. The derivative has order one. A derivative of order one half is a different operation.

**Record.** The ambiguous wording also appears in the singular in the Python output label at line 148 and the retained output at line 5 of EXPANSION at da0a2a8. That revision was already on main when the review stopped. This record identifies the affected label. It makes no changes to the published calculation or its output.

## Evidence preserved at the stop

**Record.** The revised publication drafts, proposed ledger and publication script were copied and compared byte for byte under build/expansion-stop/rejected. Their working copies are under build/expansion-stop/working. The last published scientific revision at the stop was 448f319. The two draft publications were withheld.

**Record.** The separate readers manuscript_audit and provenance_audit reported incomplete secondary check references, a missing source page, insufficiently specific evidence for several zeros and gaps in the references for reproduction commands. I interrupted their reviews. Neither reader issued final clearance.

**NOT COMPUTED.** Complete independent verification of the inherited assertions remains unfinished. The arithmetic and solver outputs already published do not constitute approval of the withheld manuscripts.

**Record.** The independent reviewer expansion_stop_review was appointed for this interruption record and its ledger. To verify the appointments, inspect the agent creation events, assignments and reviewer replies in this session. Rule B4 requires the project to stop with this record.
