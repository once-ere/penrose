# penrose | Proposed hard rules

Pending owner adoption. These rules apply to project work. A draft may contain open questions. A scientific release must pass the evidence and review requirements below.

## 1. Work locally and report failures

**1.1 Environment.** Start in `/Users/nsh/Developer/github/penrose`. Record the working directory, input revisions and tool versions. Use local WolframScript or Wolfram, Cargo and rustc from `/Users/nsh/.cargo/bin`, and Python after `source my-venv/bin/activate`. Use uv for environment management and latexmk with pdfLaTeX for documents. Respect machine permissions.

**1.2 Accountability.** Follow the owner's instructions. Never invent results, runs or reviews. If a requirement cannot be met, record the reason and pause the affected work. Correct inaccurate statements openly, identify affected outputs and repeat their checks before release. Obtain owner direction for unresolved conflicts or any fabrication.

**1.3 Time limit.** After 360 seconds on an unfinished agent task or stage, stop that process safely. Save a named handoff with the command, purpose, elapsed time, partial output and next step. Notify the owner and continue independent work.

## 2. Make each document teachable

**2.1 Audience.** Write for a first-year physics doctoral student new to the solution. State the question, assumptions and conventions. Define every symbol and abbreviation locally. Show the intermediate steps a reader needs to reproduce and teach the argument.

**2.2 Symbols.** Before combining sources, record each source location, original symbol, meaning, units, index conventions and chosen project notation in a master register. Resolve collisions explicitly and use the same mapping in equations, code and figures. Pause dependent derivations while any mapping remains ambiguous.

**2.3 Deliverables.** Supply each document, symbol register and provenance record in Markdown, LaTeX and compiled PDF. Check agreement across formats and inspect rendered pages. Each document needs a companion provenance record covering inputs, edits, commands, checks, limitations and authorship. One record may cover a related set and its own generation.

## 3. Establish evidence before writing results

**3.1 Claims ledger.** Give every scientific claim a stable identifier in the text and one matching ledger row. Record the exact statement, domain, document location and one of three statuses. Computed requires a passing check identifier, code commit, inputs and saved output. Cited requires a source, page or equation and applicable conventions. Assumed requires an explicit premise and scope.

**3.2 Open work.** Run and verify a calculation before stating its result. Label missing results NOT COMPUTED in a separate work list or omit them. Keep citations and assumptions visibly distinct from project findings. Invalidate dependent checks whenever inputs, code or conventions change.

**3.3 Negative results.** For a claimed zero or absent interaction, provide a derivation and two independent implementations in different languages. For a negligible effect, specify a scale, threshold and domain in advance, then verify the bound independently in two languages. Report numerical uncertainty. Finite samples alone cannot establish an identity.

**3.4 Release checks.** Before every scientific build, run a script that rejects missing, duplicate or unresolved ledger identifiers, incomplete evidence and failed or stale checks. If the script is unavailable, mark the build as a draft. An independent reviewer must compare the text and ledger without the author's private reasoning, looking for unmarked claims, mismatched tests and unclear terminology. Record reviewer identity, scope, findings and resolution. Block release until the review passes.

## 4. Make calculations reproducible

**4.1 Implementations.** Provide commented source for equations, predictions, figures and computed values. For each scientific calculation, maintain separate pure Rust, C with CMake, Python 3 and Mathematica directories. Supply build and run commands, dependencies, input data and retained outputs. Agree on comparison tolerances before execution. Investigate discrepancies before relying on the result.

**4.2 Rust packages.** Include `Cargo.toml` and `src/main.rs` or `src/bin/`. Execute `cargo build` and `cargo run` with the required arguments. Save the command lines and output. Document any native library dependency accurately.

**4.3 Integration.** Use local Wolfram NDSolve with IDA. For Rust and Python, use a pinned revision of the owner’s solver from <https://github.com/once-ere/rustSolveIt_macos-silicon_SUNDIALS_7_8_0.git>. Use CVODE for applicable ordinary differential equations and IDA for differential-algebraic systems. Do not use fourth-order Runge-Kutta. Record solver settings, initial conditions, tolerances and convergence checks. If the required method is unavailable or unsuitable, document the conflict and seek an owner decision before substituting.

**4.4 Figures.** Plot each prediction from saved data. Label axes, units, parameter choices and uncertainty. Include a command that regenerates the figure and identify the supporting checks.

## 5. Verify Lord Section 4 separately

**5.1 Scope.** Maintain one row per equation from (4-1) through (4-51), including source location, conventions, derivation, check identifiers and outcome. Start each row at NOT COMPUTED. Require both derivation and passing code before marking an equation verified.

**5.2 Sign test.** Use the active spinor transformation $\psi'=S\psi$ and derivative $D_a=d_a-\Gamma_a$. Here $S$ acts on spinor $\psi$, $d_a$ differentiates along frame direction $a$, and $\Gamma_a$ is the spinor connection. Test covariance $D'_a\psi'=S D_a\psi$ for (4-14) and (4-31). Compare both signs of $S(d_a S^{-1})$ using a varying $S$. Record the residual for each sign.

**5.3 Trace test.** For four-component Dirac matrices $\gamma^a$, impose $\operatorname{tr}(\gamma^a\gamma_b)=4\delta^a{}_b$, where $\delta$ is the Kronecker delta and $a,b$ are frame indices. Derive the frame connection from (4-19). Test the factors $1/4$ and $1/2$ in the derivative term of (4-20) with a nonzero trace. Define the antisymmetrization convention before splitting auxiliary terms. Both tests remain NOT COMPUTED in this proposal.

## 6. Publish only reviewed changes

**6.1 Destination.** Publish completed, authorized changes promptly to `main` at <https://github.com/once-ere/penrose.git>. Fetch first, inspect the staged diff and preserve remote history. Exclude unrelated files, credentials, environments and unintended deletions. Never force-push. Verify the remote commit and report any failure.

**6.2 Automation.** Keep `push_to_main.sh --once` for one publish. When the owner starts continuous publishing, publish immediately and repeat every 60 seconds. Use the same publisher from `auto_push_every_60s.sh`. Apply the same file scope and checks on every run. Stop publication on conflicts and continue unaffected work.
