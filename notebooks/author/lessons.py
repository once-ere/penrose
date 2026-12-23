"""The scientific text is deliberately separate from execution and typesetting.
question, intuition, formal argument, graph reading, challenge and solution.
Each lesson includes its own definitions. No student needs to open another file.
"""
lessons=[]
def lesson(evidence,question,intuition,derivation,plot,challenge,answer):
    lessons.append(dict(evidence=evidence,question=question,intuition=intuition,
                        derivation=derivation,plot=plot,challenge=challenge,answer=answer))

lesson("R1 to R3 at a12e386 and VD14 at 6ac3e9f",
"How would you detect a missing test?",
"Counting is the first experiment. Suppose you collect 104 signed answer sheets. Getting 104 back is encouraging. It could also mean that one student submitted twice and one is missing. A count tests the total. Names test membership. Comparing answers tests something else again.",
r"Let $d=n_{\rm observed}-n_{\rm expected}$. A negative difference indicates a deficit. A zero difference is necessary for equal finite lists but cannot certify equality of their contents. The project checks the identifier list, its uniqueness and agreement of independent results. A comparison is one assertion inside an identified check. The finite test program contains 22,013 comparisons across 104 identifiers. The symbolic reconstruction counted 115,276 scalar comparisons. The counts describe different procedures.",
"The zero crossing is at 104. A point one position to the left represents a missing record when no record was duplicated.",
"Would two copies of the same result ever pass the count test?",
"Yes. Replace B by A in the list A, B. The length remains two. Comparing the sorted names detects the change. For a reproducible comparison record input names, commands, program versions and failed trials.")

lesson("C-M01 to C-M03 and P-B07 at f7be3cd",
"Can a flash of light connect two events?",
"An event specifies where and when something happened. Measure time in units for which light travels one distance unit per time unit. In five time units light can reach a point displaced by three units east and four north. The straight distance is five. Adding even one unit upward puts the destination outside the light front.",
r"M31 has three spatial coordinates and one time coordinate. Use signature $(+,-,-,-)$. For a displacement $(t,x,y,z)$ the Hermitian matrix $X=\left(\begin{smallmatrix}t+z&x-iy\\x+iy&t-z\end{smallmatrix}\right)$ has determinant $t^2-x^2-y^2-z^2$, where $i^2=-1$. A nonzero displacement is timelike for positive determinant, null for zero and spacelike for negative. A future signal additionally requires positive time separation.",
"The curve holds elapsed time fixed at five. At distance five the light front arrives. The negative part lies beyond causal reach for this elapsed time.",
"Does every zero result describe a propagating ray?",
"No. Input (0,0,0,0) represents coincident events. Doubling the displacement (5,3,4,0) instead gives a second nonzero null displacement.")

lesson("C-Q01 to C-Q13, P-A03, P-B01 and P-B02 at f7be3cd",
"Why can a product be checked without comparing every component?",
"Start with a number having two parts. Squaring its distance from the origin avoids a square root. Multiply two such numbers. The squared length of the result gives a short test of whether the multiplication is plausible.",
r"The real quaternion units satisfy $\mathbf i^2=\mathbf j^2=\mathbf k^2=-1$ and $\mathbf i\mathbf j=\mathbf k=-\mathbf j\mathbf i$. Restrict this example to the plane spanned by $1,\mathbf i$. The product of $a+b\mathbf i$ and $c+d\mathbf i$ has components $ac-bd,ad+bc$. Squaring and adding cancels the two mixed terms. The result is $(a^2+b^2)(c^2+d^2)$. The plane misses the order dependence of two different imaginary units.",
"With b = 2, c = 3 and d = 4 the graph has its minimum at a = 0. The imaginary component still contributes to the norm.",
"Work out the first product by hand. Could changing both output signs be detected by the norm?",
"The components are -5 and 10, so the squared norm is 125. Negating both leaves it unchanged. An independent check of the component signs is needed.")

lesson("C-O01 to C-O15, P-A02 and P-B03 to P-B06 at f7be3cd",
"Why do parentheses change an octonion product?",
"Multiplication of ordinary numbers lets us move parentheses. Here the multiplication table is different. Follow two paths through the same three basis units and keep the signs. A different answer is exactly the phenomenon being tested.",
r"Use octonion basis units $e_j$. The oriented triples $(1,2,3),(2,4,6),(3,4,7),(1,7,6)$ mean that multiplying the first two gives the third, cyclically. Reversing a pair reverses the sign. Thus $(e_1e_2)e_4=e_7$ and $e_1(e_2e_4)=-e_7$. The associator is left grouping minus right grouping. For inputs $ae_1,be_2,ce_4$ its $e_7$ component is $2abc$. The code evaluates the two terms separately.",
"At c = 0 the example loses its distinction between the groupings. Reversing the sign of c reverses the difference.",
"Why does a zero result when a = 0 fail to establish associativity?",
"Associativity requires equality for every triple. The example with all three coefficients equal to one already disproves that universal statement.")

lesson("C-Q05, C-L01 to C-L08 and P-B14 at f7be3cd",
"What must be true before division makes sense?",
"An inverse undoes multiplication. For a point in a two-dimensional number plane, first reflect the point across the horizontal axis, then divide both coordinates by the original squared length. The origin cannot be handled this way.",
r"In the quaternion plane with $\mathbf i^2=-1$, $(a+b\mathbf i)^{-1}=(a-b\mathbf i)/(a^2+b^2)$ for real $a,b$ not both zero. The program returns the real component. A loop is a set with an identity and unique solutions of both left and right division equations. This definition does not assume associativity. A finite Latin multiplication table has each symbol once in each row and column. The associated finite cases test both division directions.",
"The imaginary coefficient is one, so the denominator stays positive. A zero on this graph means the inverse has zero real part.",
"Find the complete inverse of 3 + 4i in this plane.",
"Its components are 3/25 and -4/25. Multiplying by 3 + 4i gives real part 25/25 and imaginary part zero. The same calculation excludes the origin because the denominator there is zero.")

lesson("C-S01 to C-S17 at f7be3cd",
"Why does one full rotation give a minus sign?",
"A spatial arrow comes back after one turn. A two-component spinor can acquire a minus sign. We follow a real component of the transformation to see the sign directly. A single component is not a probability.",
r"For a rotation by angle $\theta$ about a fixed axis, a spin one-half eigenstate can acquire phase $\exp(-i\theta/2)$ with $i^2=-1$. The plotted component is $\cos(\theta/2)$. At $2\pi$ the transformation is minus the identity and at $4\pi$ it is the identity. The two signs induce the same action on a vector represented by a matrix under conjugation. This example illustrates the double cover. The more extensive bracket tests concern the declared algebraic representation.",
"The horizontal coordinate counts turns. The function takes radians, so one plotted turn supplies approximately 6.283185307 radians.",
"Does the near-zero output at half a turn imply a zero spinor?",
"No. The displayed value is the real part of a phase. At half a turn the phase is purely imaginary and still has unit modulus. Compare the floating-point result with the exact cosine before interpreting a tiny residual.")

lesson("C-M04 to C-M11, P-B16 at f7be3cd",
"Which time does a moving observer assign to an event?",
"Take an event at time five and position three. A moving observer changes the split into time and position. A clock reading alone is not the whole geometric statement. The interval tests both coordinates together.",
r"In units with light speed one take signed relative velocity $v$ with $|v|<1$. Use a passive boost along one spatial axis. With $\gamma=1/\sqrt{1-v^2}$ the coordinates become $t'=\gamma(t-vx)$ and $x'=\gamma(x-vt)$. Subtracting the squares gives $t'^2-x'^2=t^2-x^2$. The program displays only the time. The original interval and transformed position provide an independent interpretation.",
"The minimum occurs when the transformed position is zero. For the chosen event this is v = 0.6. A velocity of one is outside the domain.",
"Evaluate the second call and recover the missing position.",
"At v = 0.6 the factor is 1.25. The new time is 4 and position zero. Both frames give squared interval 16. Reversing the direction of motion changes the time to 8.5.")

lesson("C-F01 to C-F16, P-B08 to P-B10 and P-B15 at f7be3cd",
"Why do both energy signs appear in a free field equation?",
"A square removes the sign. Testing the energy equation alone can identify allowed magnitudes but cannot pick the spinor components or decide the quantum interpretation of each branch.",
r"Let $E$ be energy, $p$ the only nonzero momentum component, if any, and $m$ mass. With light speed one the residual is $E^2-p^2-m^2$. In the free Dirac equation contraction with matrices obeying the Clifford anticommutation law gives this polynomial upon multiplying by the Dirac operator with the opposite sign on the mass term. The finite examples test the scalar consequence. The matrix checks also examine spin sums, conjugations and operator relations. A zero residual is only a necessary condition for a spinor solution.",
"The fixed momentum is four and the mass is three. The two horizontal intercepts show the two energy roots.",
"Can a massless excitation have nonzero energy?",
"Yes. At mass zero the residual vanishes for either energy branch E = ±|p|. The example E = 4 and p = 4 has zero residual. Keeping the mass at three instead gives -9.")

lesson("C-B01 to C-B06 and P-B11 to P-B13 at f7be3cd",
"Where does a finite oscillator stop imitating an infinite one?",
"Imagine a ladder with a top rung. Raising a state on that rung must give zero in the truncated model. Lowering first still works. The order of the two operations exposes the missing state.",
r"Keep levels $0,\ldots,d-1$. The lowering operator $a$ has coefficient $\sqrt n$ at level $n$ and its adjoint raises. Away from the top, the diagonal entry of $[a,a^\dagger]=aa^\dagger-a^\dagger a$ is $(n+1)-n=1$. On the top level it is $1-d$. The simulator expresses this in the form $1-d\,\mathbf{1}_{n=d-1}$. Its trace is zero.",
"The first seven points at cutoff eight have value one. The last value is -7. These contributions add to zero.",
"Can any finite cutoff produce an exact identity commutator on every level?",
"No. The trace of a matrix commutator is zero, whereas a positive-dimensional identity has positive trace. The top-level correction is essential even when low-lying states look exact.")

lesson("D1 to D5 at f4c40ef and c3f7688. VD15 at bf6d482",
"How can a field interact with itself even when its mass is zero?",
"Imagine four slots. A fermion can occupy each slot once. Count the occupied slots and also count the first two with a plus sign and the last two with a minus sign. Two arrangements with equal total occupation can then have different interaction energies.",
r"Model assumption, NOT COMPUTED as a physical discovery. The dark spinor is an independent four-component quantized field with complex Grassmann-odd operators, gravitational coupling, mass $m\ge0$ and a local self-interaction. It is a singlet under the Standard Model group. In the zero spatial momentum sector of a unit coordinate box let $n_j=0,1$, $N=\sum n_j$, $B=n_1+n_2-n_3-n_4$ and scale factor $a>0$. Normal ordering about the empty state gives $Q=B^2-N$. With unit contact coupling the shift is $Q/(2a^3)$. The experiment isolates this term from the mass energy.",
"Read a horizontal index in four binary digits, most significant first. Index 12 is 1100 and index 10 is 1010. Compare their opposite signs.",
"Why does doubling the scale reduce the shift by a factor of eight?",
"The physical volume grows as the cube of the scale. For 1100 the numerator is 2, giving 1 at scale one and 1/8 at scale two. For 1010 the numerator is -2.")

lesson("G1 and G2 at f4c40ef and c3f7688",
"How do you choose the sign in a spin connection?",
"A field can change because the object changes or because the local frame changes. The derivative must account for the latter. Use a deliberately wrong sign as a control. An unchanging frame would conceal the mistake.",
r"Fix the active law $\psi'=S\psi$ and $D_a=d_a-\Gamma_a$. Here $S$ is the spin transformation, $d_a$ a frame derivative and $\Gamma_a$ its connection. The product rule leaves $X=(d_aS)\psi$ in the transformed derivative. With $\Gamma'_a=S\Gamma_aS^{-1}+(d_aS)S^{-1}$ the connection supplies $-X$. The code tests one real component $X-sX$, for sign $s=1$ or $-1$. The four-component trace convention is $\mathrm{tr}(\gamma^a\gamma_b)=4\delta^a_b$ and the corresponding projection factor is $1/4$.",
"The plotted reversed sign doubles a nonzero derivative term. A check at the origin alone cannot distinguish the two rules.",
"Why use input 3 as well as 0?",
"Both signs pass the zero-input test. For input 3 the required sign gives zero and its reversal gives 6. This is the diagnostic for the connection sign under the specified conventions.")

lesson("D6 at c3f7688",
"When can even outward light have decreasing area?",
"Compare the outward motion of light with a contracting background. A large sphere can lose area even along the direction called outward. Follow the area change rather than a drawing of a moving surface.",
r"Model assumption, NOT COMPUTED as a derivation from a quantum state. In a flat isotropic contracting extension take remaining time $\tau=T_*-T$, volume $V=\tau+\tau^2/2$ and areal radius $R>0$. This uses the effective model with constants $K=Q_0=1$ and $D=2$. The expansion rate is $H=(dV/dT)/(3V)=-(1+\tau)/(3V)$. The two fractional area rates are $2(H\pm1/R)$. The inward rate is negative. The code evaluates the outward rate.",
"At remaining time one the curve crosses zero at radius 2.25. Larger spheres have two negative rates in this example.",
"At radius three, how does the answer change from two units of remaining time to one?",
"The outward rate goes from 1/6 to -2/9. This is a conditional homogeneous model. A complete collapse solution sourced by the quantized field is NOT COMPUTED.")

lesson("T1 to T3 at 352d55f",
"Can a light ray be recognized by the intersection of two lines?",
"Associate a line of possible spinor directions with each event. A common projective twistor requires a matrix with a nontrivial null space. Its determinant is the scalar test used here.",
r"On the time and depth slice of M31 use $X=\mathrm{diag}(t+z,t-z)$. An incident twistor is the column $(iX\pi,\pi)$ where $\pi$ is a nonzero complex two-component column and $i^2=-1$. Overall nonzero complex multiples describe the same projective point. For two events a common column requires $(X-Y)\pi=0$. For coordinate differences $t,z$ the determinant of the four incidence columns is $-(t+z)(t-z)$. This real slice illustrates the flat incidence calculation. The separate curved example uses a complex metric.",
"The two zero crossings at depth differences minus one and one are the two light directions for a time difference of one.",
"Give a common spinor direction when t and z both equal one.",
"The matrix difference has diagonal entries 2 and 0. The column (0,1) is in its null space. Coincident events would share the entire line.")

lesson("W1 to W3 and T3 at 352d55f. B1 at 2ba44cc",
"Can empty space have a measurable tidal field?",
"Neighboring freely falling paths can change their separation. A trace can be zero while individual components stretch and compress. A curvature invariant gives one way of quantifying the effect without choosing an observer's axes.",
r"Here the geometry is the Schwarzschild vacuum example in gravitational units, separate from flat M31. Let $M$ be the mass parameter and $r>0$ the areal radius. Contracting the Weyl tensor $C$ with itself gives $C_{abcd}C^{abcd}=48M^2/r^6$. A vanishing Ricci tensor leaves the Weyl part available. The algebraic classification of curvature uses more information than this scalar. A universal gravitational entropy law is NOT COMPUTED.",
"At radius one the value is 48 for unit mass. The curve falls sharply because the sixth power is in the denominator.",
"How far must you move to reduce the invariant by a factor of 64 at fixed mass?",
"Double the radius. At radius two the value is 0.75. Doubling the mass at that same radius multiplies it by four.")

lesson("S1 at 352d55f",
"What distinguishes a trapped sphere from a marginal one?",
"Send two short flashes normal to a round sphere, one toward the center and one away. A negative fractional area rate means the corresponding light front is shrinking. To identify a trapped sphere, test both directions.",
r"In a Schwarzschild extension set $F=1-2M/r$, where $M$ is the mass parameter and $r$ the areal radius. Use future null normals with radial derivatives $F/2$ and $-1$. The area is $4\pi r^2$, so differentiation along a normal $k$ gives the expansion $2k(r)/r$. The rates are $F/r$ and $-2/r$. For $0<r<2M$ both are negative. In the black-hole region of this chart the sphere is future trapped because both future-directed null expansions are negative everywhere.",
"The outward rate crosses zero at radius two for M = 1. The inward rate stays negative. At the marginal sphere the outgoing expansion vanishes and the inward expansion remains negative.",
"Is a local area test a definition of an event horizon?",
"No. This calculation examines local expansions. The event horizon depends on the global causal structure. This global question is NOT COMPUTED here. At M = 0 the two rates have opposite signs for every positive radius.")

lesson("S2 at 2ba44cc. S1 at 352d55f",
"Why can a finite parameter interval suffice for focusing?",
"Follow a narrow bundle of light rays. The expansion measures the fractional change of its cross-sectional area. A negative value means contraction. As the bundle narrows the rate can become increasingly negative.",
r"Assume a twist-free congruence of null geodesics, null convergence and initial expansion $\theta(0)=-1$. In four dimensions the Raychaudhuri inequality is $d\theta/d\lambda\le-\theta^2/2$ for affine parameter $\lambda$. The equality solution is $-2/(2-\lambda)$ before $\lambda=2$. This is a closed formula. The independent IDA run stops before the pole. Background from R. Penrose, Physical Review Letters 14, pages 57 to 59 (1965), NOT COMPUTED here. The global Penrose theorem also requires a closed trapped surface, global hyperbolicity and a noncompact Cauchy surface. The global proof of future null geodesic incompleteness is NOT COMPUTED here.",
"The graph stops at 1.95. The rapid fall is not a second branch beyond the pole. A local focusing calculation alone does not establish space-time incompleteness.",
"How does the result change when the remaining parameter distance halves?",
"At 1 the expansion is -2 and at 1.5 it is -4. The denominator halves. Never evaluate this expression at 2.")

lesson("B1 and B2 at 2ba44cc",
"How can one direction expand while the volume collapses?",
"A shrinking volume need not shrink equally along every direction. Examine three powers of the same positive time. If a power is negative, that length grows as time decreases.",
r"In a Kasner epoch the scale factors are $t^{p_i}$ for proper time $t>0$. For ordered parameter $u\ge1$ put $d=1+u+u^2$. The exponents are $(-u,1+u,u(1+u))/d$. They sum to one and their squares sum to one. Thus the volume is proportional to $t$. The first exponent alone is plotted. The approximate transition rule subtracts one for $u\ge2$ and takes $1/(u-1)$ for $1<u<2$. Its general applicability is NOT COMPUTED.",
"The horizontal coordinate is a parameter, not a clock. Every marked exponent is negative. At larger parameter it approaches zero.",
"Complete the triple at u = 2 and check both sums.",
"The triple is (-2/7,3/7,6/7). The numerator sum is 7. The sum of the squared numerators is 49. The first length grows toward small positive time while the other two decrease.")

lesson("B3 at 2ba44cc and 7cf8689",
"How do the three logarithmic scale factors combine?",
"Adding logarithms corresponds to multiplying lengths. A direction can stretch while the volume contracts. Using logarithms lets a numerical calculation follow a wide range of scales.",
r"Use the spatially homogeneous Bianchi IX extension, with logarithmic scale factors $a,b,c$ and evolution parameter $s$. In the chosen normalization the relative cell volume is $\exp(a+b+c)$. The equation for this observable uses the instantaneous scale factors. The plotted evolution comes from the retained Wolfram IDA calculation. The code recomputes volumes from triples, including the endpoint. A numerical endpoint at finite parameter is not a proof of a divergent curvature.",
"The horizontal axis is s. The vertical axis uses unit initial volume. The final sample at s = 16 is still positive. The curve uses all 801 retained rows.",
"Why do the triples (-1,-1,-1) and (1,-2,-2) have equal volume?",
"Each has sum -3. Their individual axis lengths differ. A volume history alone cannot tell which axis was longest.")

lesson("DG01 to DG05 at 6269e3f and f2c874f. VD02 at cada387",
"Which internal rotations leave both scalar fields unchanged?",
"Imagine two dials, each marked in turns. Each field responds to a different integer combination of the two dials. A full turn returns a field to its initial phase. Find all dial settings that return both scalars and then observe the dark spinor at each setting.",
r"Assume an internal gauge group $U(1)\times U(1)$ acting on dark fields defined on M31. Each factor is a circle of phases. Assign the four-component dark spinor weight $(1,-1)$ and the two scalars weights $(3,0),(2,2)$. These are exclusively new dark charges. With both scalars nonzero the two rows form a matrix $A$ of determinant six. A rotation $u$ in turns must satisfy $Au\in\mathbb Z^2$. Inverting gives six classes $u=h(2,1)/6$ modulo whole turns, $h=0,\ldots,5$. This cyclic stabilizer is $\mathbb Z_6$. For weight $(a,b)$ the code gives the integer numerator $h(2a+b)$ of the phase angle in sixths of a turn. The phase factor multiplying the field is $\exp(2\pi i h(2a+b)/6)$ with $i^2=-1$.",
"The vertical value is the cosine of the phase angle. Compare powers one and five. Their real parts agree but their imaginary parts have opposite signs. Only integer powers label group elements.",
"At power one what distinguishes the spinor, its conjugate and the scalars?",
"The integer numerators are 1, -1, 6 and 6. The residues modulo six are 1, 5, 0 and 0. The spinor returns after six steps. Determining whether both scalar amplitudes actually develop requires a choice of potential.")

lesson("DG06 and DG07 at 6269e3f. DG12 and DG13 at cc709d6",
"How does a mediator mass change the distance dependence of exchange?",
"Compare two separations using the same mass. Geometric spreading reduces the result. A second factor reduces it exponentially when the product of mass and distance grows. Holding distance fixed distinguishes the two effects.",
r"In natural units the three-dimensional static kernel for mass $m$ and distance $r>0$ is $K(m,r)=e^{-mr}/(4\pi r)$. Use the assumed internal dark weights $(1,-1)$ and scalar rows $(3,0),(2,2)$ with both scalar radii one and both couplings one half. Diagonalizing the vector mass-squared matrix gives $\mu_\pm^2=(17\pm\sqrt{145})/8$ with positive masses and projection coefficients $w_\pm=1/4\mp2/\sqrt{145}$. The projected kernel is $w_+ K(\mu_+,r)+w_- K(\mu_-,r)$. Each cell evaluates one kernel. The plotted unit mass illustrates the function.",
"Keep r positive. The unit-mass curve falls rapidly near the origin. The short-distance singularity makes a value at zero unsuitable for this graph.",
"At fixed r = 1 how can you cancel the geometric factor?",
"Divide the second output by the first. The ratio is exp(-1). The kernels for masses one and two have the same ratio, heavier divided by lighter.")

lesson("DG09 to DG11 at 36cf336 and cc709d6",
"How does Gauss's law restrict one link between two sites?",
"Put two particles in eight available modes, four on each site. The number at the first site tells us which oriented flux can leave it. Checking one component at a time exposes a wrong sign that a check of the squared length would miss.",
r"Take dark weight $n=(1,-1)$ and a fixed compensating weight $-n$ on each site. For the first site let $N_1$ be occupation and $L$ one component of the integer link flux. For the corresponding weight component $w$ the constraint is $L-w(N_1-1)=0$. The second site has occupation $2-N_1$ and opposite orientation. There are $\binom82=28$ configurations and $5^2=25$ flux pairs with each component from $-2$ to $2$. The constraint retains one pair per configuration, reducing 700 states to 28.",
"Look at occupation two and weight -1. The horizontal intercept gives flux -1. Choosing +1 instead leaves a discrepancy of two units.",
"At occupation zero which flux pair satisfies both components?",
"The required flux is (-1,1). At occupation one it is (0,0). At occupation two it is (1,-1). The compensating weight explains the subtraction of one.")

lesson("VD01 and VD02 at cada387. VD12 at 2dd5b43. DG05 at 6269e3f",
"Do four signed minima represent four different physical vacua?",
"Fix one amplitude and move the other across zero. Each well reaches the same lowest energy. The signs represent phases of the complex scalar fields. The question is whether allowed internal rotations can move between them.",
r"Assume unit parameters and real representatives $x/\sqrt2,y/\sqrt2$. The potential density $V=[(x^2-1)^2+(y^2-1)^2]/4$ is a sum of squares. Its minimum requires $|x|=|y|=1$. For scalar weights $(3,0)$ and $(2,2)$ the matrix of rows is invertible over the reals. Any two phases can therefore be removed by two internal rotations. All four sign pairs lie on a single gauge orbit. The rotations preserving a representative are $h(2,1)/6$ in turns for $h=0,\ldots,5$, giving the cyclic group of order six.",
"With y fixed at one the center costs one quarter. It is a barrier on this real line. A phase rotation connecting signs need not pass through that barrier.",
"Can a configuration with one scalar exactly zero minimize this potential?",
"No. The term for the zero field costs one quarter and the second term is nonnegative. Setting both to zero costs one half. This argument uses the assumed potential and concerns its classical minimum.")

lesson("VD07 at f1b75d6. VD12 at 2dd5b43. VD02 at cada387",
"Can a change in the potential change the stabilizer of the vacuum?",
"Start with one scalar present. Ask what happens to the energy if we allow a tiny positive squared radius for the other. A negative slope makes that boundary unstable. A positive slope can keep the second field absent.",
r"Use squared radii $R,S\ge0$ and $4V=aR^2+bS^2+2kRS-2pR-2qS$ up to a constant. Assume $a,b>0$ and $ab>k^2$ for strict convexity. Take $a=2,b=3,p=2,q=1$. At $R=p/a=1,S=0$ the code gives half the derivative of $4V$ in the $S$ direction, $kR-q$. In the interior solve $aR+kS=p,kR+bS=q$ and test positivity. Across a separate survey of 294 inputs varying the coefficients both fields were active in 60, only the first in 70, only the second in 68 and neither in 96.",
"The sign changes at k = 1. At equality the one-sided first derivative alone is inconclusive. The positive quadratic form fixes the unique minimum.",
"Compare k = 0 and k = 2 for these coefficients.",
"At zero the independent minima are R = 1 and S = 1/3. At two the boundary slope is positive and the minimum is (1,0). Only the first example activates both rows of the weight matrix. A single active row leaves a continuous group.")

lesson("VD03 at cada387. VD04 to VD06 at 0b40a94. VD11 at 9cdecc8. VD12 at 2dd5b43",
"What permits the homogeneous fields to settle?",
"Rolling into a well does not guarantee remaining there. Kinetic energy can carry a field out again. Damping transfers energy away from the moving fields. Comparing the remaining energy with the minimum cost of a zero amplitude gives a useful test.",
r"Use dimensionless coordinates $Q=(x,y,u,w)$ consisting of two signed amplitudes and two spatial dark gauge potentials. With $H_1=3u/2,H_2=u+w$, set $U=[(x^2-1)^2+(y^2-1)^2]/4+(x^2H_1^2+y^2H_2^2)/2$. The code evaluates $U$. For $\ddot Q+\gamma\dot Q=-\nabla U$, multiplication by velocity gives $E=U+\|\dot Q\|^2/2$ and $\dot E=-\gamma\|\dot Q\|^2$. Dots denote time derivatives. An energy below $1/4$ excludes either amplitude crossing zero. Damping is an assumed external loss mechanism.",
"The graph uses total energy from Wolfram IDA with unit damping. Its initial velocities are zero. The first stored sample below the threshold by more than one hundred-millionth occurs at time 2.175. The comparison with zero damping retained energy about 0.42038243.",
"At x = y = 1 and u = 0 why does changing w from zero to one cost energy?",
"Only the second spatial term changes. It contributes one half. A minimum of the scalar potential alone need not minimize the full energy.")

lesson("VD08 at 1040959. VD15 at bf6d482. VD12 at 2dd5b43",
"What can a bound tell us about a fluctuating vacuum?",
"An upper bound is a ceiling. A high ceiling says little about the actual value. A ceiling tending to zero forces a nonnegative quantity below any fixed tolerance when the volume is large enough.",
r"Assume two uniform scalar radii, six real spatial gauge coordinates and four fermion modes. For scalar weight rows $(3,0),(2,2)$ forming $A$ and spinor weight $n=(1,-1)^T$, Gauss's law is $A^T\ell+nN=0$ with integer phase momenta $\ell$ and total occupation $0\le N\le4$. It requires $N$ divisible by six, hence $N=0$. At dimensionless volume $L>0$ a trial energy and positivity bound the ground-state expectation $\langle\sum_{j=1}^2(\rho_j-1)^2\rangle\le(99+67/L)/(4L)$ with $\rho_j$ the squared radii. The code evaluates the bound. A full continuum quantum vacuum is NOT COMPUTED.",
"Both inverse powers of volume decrease. The ordinate is an upper bound on a sum of mean square deviations. A value above one is allowed.",
"Why is the occupation restriction specific to the projection?",
"The second equation gives the second momentum N/2. The first gives the first momentum -2N/3. Integrality needs both factors two and three. A model with six accessible occupied modes would no longer exclude N = 6 by this arithmetic.")

lesson("VD09 and VD10 at 1040959. VD12 at 2dd5b43. VD13 at 6cd95cd",
"How much probability lies near the classical squared radius?",
"Two distributions can have the same average and very different widths. Measure both the displacement of the average and the spread around it. A plot of probability density answers a different question from a plot of a single observation.",
r"In the separate approximation with gauge connections fixed at zero let $\rho$ be one squared scalar radius, $m=\langle\rho\rangle$ its mean and $v=\langle(\rho-m)^2\rangle$ its variance. Expanding about $m$ gives $\langle(\rho-1)^2\rangle=v+(m-1)^2$. The code evaluates this identity from moments. The radial ground state at volume 64 with mesh spacing $1/64$ gives probability 0.99924, rounded, for $1/2<\rho<3/2$. The model with moving gauge coordinates has a different Hamiltonian.",
"Read the horizontal axis as squared radius. Probability is an area. On a uniform grid multiply density by spacing before adding. The graph shows a window onto the density.",
"How can means 0.5 and 1.5 give the same deviation?",
"Each lies half a unit from one. Both contribute one quarter from the displacement. With variance one quarter the total is one half in either case.")

lesson("VD04 to VD06 at 0b40a94. VD11 at 9cdecc8. VD14 at 6ac3e9f",
"How would you discover that an energy calculation is wrong?",
"A falling curve can look plausible even when the loss is wrong. Keep a second account of how much energy left. Add the recorded loss back to what remains and compare with the start. Then compare the actual field histories independently.",
r"For the uniform model with field coordinates $Q$, damping coefficient $\gamma$ and energy $E$, let $W(t)=\int_0^t\gamma\|\dot Q(s)\|^2\,ds$ be accumulated loss. The code evaluates $E(t)+W(t)-E(0)$ using controlled examples. The graph uses the saved Wolfram IDA trajectory with loss evolved as a separate variable. Local Rust CVODE and Wolfram IDA agreed within $4.93\times10^{-6}$ per coordinate, velocity and loss over 13,688 matched samples from eight trajectories. Agreement is a numerical test at those sample points.",
"The plotted residual is magnified by a trillion. Divide the ordinate by that factor to recover the signed discrepancy. Tiny fluctuations alone cannot certify correct equations.",
"What does a residual of -0.01 mean if both measured energies are correct?",
"The recorded loss is short by 0.01 in the chosen units. Adding 0.01 too much instead reverses the sign. Two errors of opposite sign can cancel, which motivates separate comparisons of fields, derivatives and energy.")
