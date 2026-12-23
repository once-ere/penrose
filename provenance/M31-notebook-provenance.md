# M31  /  Notebook verification

## What the lessons demonstrate

### One question at a time

*Computed / N02 at f3a076a. N05 at 86aa73c. N06 at 17e1267*

The course groups 44 commits through 5cd455b into 27 lessons. The same calculations appear in three editions. The question comes first. Each file then supplies a derivation, runnable examples, a plotted quantity, a ten-second video link, a problem and a worked answer. A student can alter a parameter and obtain a fresh numerical result. The embedded graphs and local movies retain their original samples.

### How the stages are organized

*Computed / N06 and N07 at 17e1267*

Lesson 01 uses a count with a deliberately missing record to explain evidence and recordkeeping. Lessons 02 through 09 use events, quaternions, octonions, division, rotations, boosts, spinors and bosons. Lessons 10 through 12 examine the proposed field, connection sign and a conditional collapse model. Lessons 13 through 18 cover incidence, curvature, trapping, focusing and two cosmological examples. Lessons 19 through 21 introduce internal rotations, exchange and link constraints. Lessons 22 through 27 compare classical selection, damping, two quantum approximations and numerical errors. Related revisions, handoffs and publication work are grouped with their subject. The stage table records a lesson range for every commit.

### What the word notebook means here

*Computed / N01 at 84e7b2e. N06 and N07 at 17e1267*

Each file is a Jupyter notebook whose kernel is posim. The kernel translates cell submissions into requests to a persistent rustSolveIt interpreter implemented in Rust. The Python programs prepare the environment, assemble documents and check returned values. Every computational lesson uses the rustSolveIt language. Each first code cell contains two complete sets of comments, one for a research physicist and one for a high school student.

### Interpretation

*Assumed / Model assumption or research question. NOT COMPUTED*

The proposed dark field, its charges, potentials and external damping are model assumptions. Discovery of a particle, a measured coupling, a complete quantum theory of gravitation and a general proof of singular behavior are NOT COMPUTED. A finite calculation tests the declared case. A graph of an analytic function and an integration of an evolution equation answer different questions.

## Which systems ran the code

### Three separate source trees

*Computed / N01 at 84e7b2e. N06 at 17e1267*

The downloaded revisions under the GitHub account once-ere were rustSolveIt_macos-silicon_SUNDIALS_7_8_0 at f656982a9eed262f5d99a7dba1753f3f19171f87, rustSolveIt_linux_SUNDIALS_7_8_0 at c5eb83d9e27a7b3c7fc98823a87686e001121b2c and rustSolveIt_Win11_SUNDIALS_7_8_0 at 266393f94aeae2f2bdc30c1062e0d3b69052a5ae. The capital I after Solve is significant. Each build uses the source tree's Cargo lock file and kernel implementation.

### Apple Silicon host

*Computed / N02 at f3a076a. N05 at 86aa73c. N06 at 17e1267*

All three trees compiled on this Mac. In each edition 27 fresh Jupyter kernels ran 138 numerical examples plus 104 reconstructed checks. Each edition therefore returned 242 tested values. Before execution the verifier cleared saved results. A missing execution count, reported error, nonfinite number or discrepancy beyond tolerance failed verification. Relative and absolute tolerances for notebook values were both 0.000000002. Agreement of these related source trees tests compatibility. They share ancestry.

### Ubuntu and Windows

*Computed / N06 at 17e1267. N09 at 93582d6*

The 27 Ubuntu notebooks also passed with a Linux build inside a local Ubuntu 24.04.5 LTS container on the Arm 64-bit architecture. Cargo checked the source for the 64-bit x86 Linux and Microsoft Windows targets. This compiler operation checks types without running the target program. The Windows test includes syntax analysis of the guide commands using PowerShell on macOS.

### Limits of platform verification

*Cited / Local execution history, 23 December 2026 / NOT COMPUTED*

The attempted emulated x86 Linux environment failed while starting the Rust compiler. Execution continued in the Arm Linux environment. Native x86 Linux execution, a fresh Windows 11 installation, graphical interaction on Windows and a native Windows kernel run are NOT COMPUTED. The Windows source requires the fused multiply-add feature. Both Windows guides include a processor check before building.

## What was independently compared

### The 104 identifiers

*Computed / N05 at 86aa73c. Exact arithmetic at b92385b and 2423d8e*

Each identifier has one executable block per edition. Every block recreates its intermediate values from constants. Repeated comparisons between the same pair of stored values contribute their original multiplicity. A difference smaller than 0.00000001 in absolute value counts as equality. The opposite test includes the boundary. The returned count must match the expected count for that identifier. The sum over all identifiers is 22,013.

### Independent arithmetic

*Computed / N05 at 86aa73c. Finite evaluators at b92385b*

The translation first evaluates the input operations as exact Python fractions. A separate Cargo package reads the same arithmetic instructions. Its output matched the retained C, JavaScript, Python, Rust and Wolfram Language results byte for byte. All five share the finite input. The 115,276 scalar comparisons of the symbolic reconstruction use a different procedure. Repeating a comparison or plotting it does not provide a new independent derivation.

### How to read the moving marker

*Computed / N04 at 117a9c6 and 22cc703. Diagrams at 0ce7e1d*

The 27 graphs use 6,074 samples in total. Seven additional diagrams show geometric or algebraic relations. Each movie contains 120 frames at twelve frames per second. The marker follows selected samples in order. The displayed time in a player is presentation time. In the rotation example the independent variable is a group power. In the velocity example it is a signed velocity. Neither axis measures elapsed physical time.

### What was integrated

*Computed / B3 at 2ba44cc. VD04 through VD06 at 0b40a94. VD10 at 1040959. VD11 at 9cdecc8*

The volume, damped energy and energy balance plots read retained Wolfram IDA output. The static radial density reads the retained spectral calculation. The independent Rust CVODE comparison concerned eight homogeneous trajectories and 13,688 matched samples. The lessons evaluate observables and controlled examples. Playing a movie or running an example does not integrate a new trajectory.

## Definitions that affect interpretation

### Events and angular coordinates

*Computed / C-M01 to C-M03 and P-B07 at f7be3cd. N02 at f3a076a*

M31 denotes three spatial dimensions and one time dimension. The interval uses positive time square and negative spatial squares with light speed one. The argument of a trigonometric function is in radians. The horizontal unit of the spinor rotation figure is one turn, meaning two pi radians. In the discrete rotation example the input is an integer power. In the moving observer example a signed velocity can be negative.

### Proposed dark sector

*Assumed / Field assumptions. NOT COMPUTED*

Assume a four-component complex fermion field coupled to gravity with a contact self-interaction. Its mass may equal zero. The two entries of its internal weight pair specify new dark charges. The model assumes a Standard Model singlet.

### Field and internal weights

*Computed / D1 to D6 and G1 to G2 at c3f7688. DG01 to DG05 at 6269e3f*

The four binary entries in the projection are occupations. The contact term uses the signed occupation difference and total occupation. The active spin transformation uses a derivative with the connection subtracted. The four-component trace factor in the projection is one quarter.

### When a cyclic group remains

*Computed / DG05 at 6269e3f. VD01 to VD03 at cada387. VD07 at f1b75d6*

Two nonzero scalar amplitudes impose both weight rows, (3,0) and (2,2). The surviving rotations are multiples of (2,1) divided by six, in turns. Six inequivalent powers form the cyclic group of order six. This is the stabilizer of a representative. The four signed minima of the unit potential represent one gauge orbit. Changing the potential can leave only one scalar active and a continuous stabilizer. The example tests this dependence.

### Three quantities called volume or radius

*Computed / VD08 through VD10 at 1040959. N02 at f3a076a*

In the cosmological example the volume is a product of three directional scale factors. In the trial-state bound the independent variable is the spatial volume of the homogeneous model. In the spectral example the horizontal variable is a squared scalar radius. It differs from an areal radius, which is determined by the area of a sphere. The density with fixed gauge connections and the coupled quantum bound belong to different approximations.

## Repeat the calculations on this Mac

### Preparation

*Cited / Local tools and installation record, 23 December 2026 / NOT COMPUTED*

Run the commands in a terminal in the indicated repository with Git access to the three rustSolveIt trees. The tested Python was 3.12.13 and the Rust compiler was 1.100.1. The authoring environment also needs FFmpeg with ffprobe, PowerShell, XeLaTeX and Poppler. Each launcher checks its pinned revision and uses the Cargo build of posim. A launcher check performs a real Jupyter calculation. The operating system argument selects the source on this host.

### Prepare the three engines and compare exact output

*Cited / N01 at 84e7b2e. N02 at f3a076a. N05 at 86aa73c / Instructions. NOT COMPUTED*

```bash
(
set -e
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
mkdir -p build
/Users/nsh/.local/bin/uv pip install -r notebooks/requirements.txt \
  numpy==2.5.5 pillow==13.0.0 pypdf==7.4.2
for edition in macos windows ubuntu
do
  python notebooks/lab.py "$edition" --check
done
python notebooks/author/test_platform.py
python notebooks/author/examples.py
python notebooks/author/finite.py
/Users/nsh/.cargo/bin/cargo build --manifest-path checks/rust/Cargo.toml
/Users/nsh/.cargo/bin/cargo run --manifest-path checks/rust/Cargo.toml \
  -- notebooks/results/finite.txt > build/repeat.txt
for reference in checks/results/witness-*.txt
do
  cmp build/repeat.txt "$reference"
done
)
```

### Verify each edition without overwriting it

*Cited / N06 at 17e1267. N08 and N09 at 93582d6 / Instructions. NOT COMPUTED*

```bash
(
set -e
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
mkdir -p build
python notebooks/author/check_lab.py
for edition in macos windows ubuntu
do
  python notebooks/lab.py "$edition" --verify
done
python notebooks/author/delivery.py
)
```

### What to expect

*Cited / Source and environment record, 23 December 2026 / NOT COMPUTED*

A successful comparison with cmp is silent. Each full verification ends with PASS and 27 notebooks. The delivery test starts and closes a private local JupyterLab server. To reproduce an operating system test use the matching edition on that operating system.

## Rebuild the illustrations and lessons

### Authoring procedure

*Cited / Program options at 17e1267 and 7ccce0a / NOT COMPUTED*

Use a clean working copy of the registered release on the project Mac. The commands regenerate the graphs, movies, diagrams and notebooks. The notebook builder overwrites the generated files and saves new results after verification. A changed lesson needs a new, separately reviewed ledger entry. The freeze option is for proposing that change and is deliberately omitted from reproduction.

### Regenerate and verify

*Cited / N04 at 117a9c6 and 22cc703. N06 and N07 at 17e1267 / Instructions. NOT COMPUTED*

```bash
(
set -e
cd /Users/nsh/Developer/github/penrose
source /Users/nsh/Developer/github/penrose/my-venv/bin/activate
mkdir -p build
python notebooks/author/visuals.py
python notebooks/author/diagrams.py
python notebooks/author/books.py build
for edition in macos windows ubuntu
do
  python notebooks/author/books.py "$edition" \
    > "build/$edition-run.log" 2>&1
  tail -1 "build/$edition-run.log"
done
python notebooks/author/record.py
python notebooks/author/manual.py write
python notebooks/author/manual.py build
python notebooks/author/proof.py
python checks/python/publish.py --build M31-notebook-provenance
)
```

### Document checks

*Computed / N03 at 441b2b7. N07 at 17e1267. N08 at 93582d6*

The instruction manual PDF has three index pages and 324 instruction pages. All 162 internal links reached the intended audience and filename. The comparison checked 3,537 command, value and source lines verbatim. The 68 distinct PowerShell commands passed syntax analysis on this Mac. The two font files delivered through the local server had distinct rendered capital I and lowercase l glyphs. The project launcher restores this profile on each launch.

### Failure tests

*Computed / N08 at 93582d6. Build gate at 7ccce0a*

A deliberate change to a registered question and a separate change to generated typesetting text each failed the comparison. Restoring the registered text passed. The bytes JupyterLab served for each of the 81 notebooks, 27 movies and 27 data tables matched the corresponding file on disk.

## Review record and boundaries

### Independent text reviews

*Cited / Activity history, 23 December 2026, coordinated universal time / NOT COMPUTED*

The terminology reviewer /root/notebook_language identified the distinction between speed and signed velocity and between an internal action on fields and an action on space-time. The lesson reviewer /root/lesson_claims examined the registered text and samples of the finished lessons. Corrections separated the theorem from local calculations and identified the parameter survey separately from the worked example. The guide reviewer /root/manual_text reviewed a complete pair of routes for each platform and checked the Windows processor amendment. The reviewer /root/notebook_report_text identified how a failed command could leave later steps running. Each reproduction block now stops on error. The reviewers examined words only. Verify their creation and replies in the activity history by name. The repeated copies were compared by software.

### Division into stages

*Cited / Activity history and A5, 23 December 2026 / NOT COMPUTED*

At the original time boundary the kernel test was complete. The handoff recorded its commands and purpose. Work was split into shorter stages for the examples, font behavior, graph and movie generation, finite comparisons, lesson writing, kernel execution, diagram construction, printing, verification and release. The text comparison was repeated after every kernel had finished saving its outputs. An earlier check during the Windows edition run on macOS had encountered an unexecuted cell.

### Software references

*Cited / Official distribution and application documentation, installation sections / NOT COMPUTED*

[Apple Command Line Tools](https://developer.apple.com/documentation/xcode/installing-the-command-line-tools), [Git for Windows](https://git-scm.com/install/windows), [uv installation](https://docs.astral.sh/uv/getting-started/installation/), [Rust installation](https://rust-lang.org/tools/install/), [Microsoft toolchain requirements](https://rust-lang.github.io/rustup/installation/windows-msvc.html), [Rust target configuration](https://doc.rust-lang.org/reference/conditional-compilation.html) and [JupyterLab notebooks](https://jupyterlab.readthedocs.io/en/stable/user/notebook.html) identify the public interfaces used. The guides contain the installation and execution steps in full.

### Open questions

*Assumed / Model assumption or research question. NOT COMPUTED*

A future experiment could hold the initial energy fixed while changing the direction of the initial velocity. Another could compare the finite volume spectral calculation at several outer boundaries. A third could compare the link constraint after increasing the number of sites. Results of these proposed extensions are NOT COMPUTED.
