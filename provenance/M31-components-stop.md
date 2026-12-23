---
title: "Interruption of the M31 symmetry review"
author: "Penrose project / Provenance / 23 December 2026 UTC"
---

# Reason for stopping under rule B4

**Record.** The owner authorized resumption after 2612e00 and suspended A5. The independent terminology reviewer derivative_terminology confirmed the previous correction and reported a new B4 violation in line 2 of the output for the check named COMPONENTS. I stopped the scientific work and interrupted the two textual audits.

**Record.** I wrote “both third variations zero” in the output label. This quotation identifies the error. I put the ordinal before the word for the operation. The ordinal was intended to identify the generator of a transformation. The label instead described the order of differentiation. The same text is present in line 27 of the Wolfram program published at 79e4d31.

**Definition.** A first variation here means differentiation once with respect to the transformation parameter at zero. The third hidden isospin generator is the generator with index three. Its index does not specify a derivative order.

**COMPONENTS at 79e4d31.** In the two matrix tests let $X$ denote the third hidden isospin generator, $Q$ the fixed endomorphism and $B$ the matrix of the fixed bilinear form. A superscript $\mathrm T$ denotes transpose. Python and Wolfram each give the zero matrix for $XQ-QX$ and for $X^{\mathrm T}B+BX$. These are the first variations of the two tensors under the third hidden isospin generator. The disputed output label was already on main at the time of the finding.

## Evidence and outstanding work

**Record.** Revision 98bfef9 corrected the description of one half of the ordinary first derivative. Revision 7102c43 added independent checks and rejection of Wolfram diagnostic messages. Revision cfd07c1 was the last published revision at the interruption. I preserved eight files in matching copies under build/components-stop/rejected and build/components-stop/working. The draft PDFs predate the last text revisions. Neither publication received final clearance.

**Record.** Reviewer final_manuscript reported three remaining issues. They concern the two implementations of the character average, the repeated reference to the third generator, and the distinction between numerical agreement at finite radii and an error bound on an infinite domain. The separate reviewer final_provenance was interrupted before completing the audit.

**NOT COMPUTED.** Complete verification of all inherited claims remains unfinished. The independent scientific reviews stopped with this finding.

**Record.** The independent reviewer components_stop_review was appointed to examine this record and its ledger. To confirm the assignments, inspect the agent creation events, assignments and returned messages in the session. This record documents the required B4 stop.
