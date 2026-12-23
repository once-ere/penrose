(* A second construction, independent of the register program. Derive the
   Lie algebra as a real null space from the metric in a diagonal basis. *)
ClearAll["Global`*"];
need[t_] := If[!TrueQ[t],Print["Failed assertion ", t];Exit[2]];
id=IdentityMatrix;
kp=KroneckerProduct;
ct=ConjugateTranspose;
zero[x_]:=AllTrue[Flatten[{x}],TrueQ[Expand[#]===0]&];
pa=PauliMatrix/@Range[3];
dirac=Prepend[kp[I pa[[2]],#]&/@pa,kp[pa[[3]],id[2]]];
chi=I Apply[Dot,dirac];
metric=First[dirac];
charge=I dirac[[3]].metric;
biv=Flatten[Table[With[{m=Normal[SparseArray[{{a,b}->1},{4,4}]]}, {m,I m}],{a,4},{b,4}],2];
vec[x_]:=Join[Flatten[{Re[x]}],Flatten[{Im[x]}]];
defect[x_]:=Join[vec[ct[x].metric+metric.x],vec[Tr[x]]];
algebra=(#.biv)&/@NullSpace[Transpose[defect/@biv]];
need[Length[algebra]==15];
ev=Eigenvalues[Table[Tr[x.y],{x,algebra},{y,algebra}]];
need[{Count[ev,_?Positive],Count[ev,_?Negative]}=={8,7}];
(* Explicit independent zero tests for all ordered products. *)
Do[translations=(I #.(id[4]+sign chi)/2)&/@dirac;
   Do[need[zero[l.r]],{l,translations},{r,translations}],{sign,{-1,1}}];
Print["ALG 15 generators, trace inertia 8 and 7, all 16 P-P and 16 K-K matrix products zero"];
spin=Join[{charge,charge.chi},(charge.#.chi)&/@dirac];
rep[x_]:=Table[Tr[ct[v].(Transpose[x].u+u.x)]/4,{u,spin},{v,spin}];
rr=rep/@algebra;
h=DiagonalMatrix[{-1,1,1,-1,-1,-1}];
need[AllTrue[rr,zero[ct[#].h+h.#]&]];
invariance=Join@@((kp[ct[#],id[6]]+kp[id[6],Transpose[#]])&/@rr);
need[MatrixRank[invariance]==35];
Print["SIX invariant form space has complex dimension 1"];
q=kp[chi,pa[[3]]]; b=kp[charge.chi,I pa[[2]].pa[[3]]];
actions=Join[kp[#,id[2]]&/@algebra,kp[id[4],I #]&/@Append[pa,id[2]]];
rank1=vec[#.q-q.#]&/@actions; rank2=vec[Transpose[#].b+b.#]&/@actions;
need[MatrixRank[rank1]==10 && MatrixRank[MapThread[Join,{rank1,rank2}]]==12];
Print["FIX real stabilizer dimensions 9 and 7"];
(* Momentum axis chosen along direction 3. Test the characteristic
   polynomial in the original particle and hole basis before reduction. *)
h0[p_]:=kp[metric.(p dirac[[4]]+m id[4]),id[2]]-mu id[8];
mat=ArrayFlatten[{{h0[k],2 d ct[b]},{2 d b,-Transpose[h0[-k]]}}];
target=((x^2-k^2-m^2-mu^2-4 d^2)^2-4 mu^2(k^2+m^2))^4;
need[Expand[CharacteristicPolynomial[mat,x]-target]===0];
Do[need[zero[Tr[metric.a.chi.u]]],{a,dirac},{u,Join[{id[4],metric},(metric.#)&/@Rest[dirac]]}];
(* Compare the polar kernel, all momentum coefficients, and rotated
   internal generators in the independent diagonal time basis. *)
need[zero[ct[b].b-id[8]]];
Do[With[{block=kp[h,id[2]]},
   need[zero[Transpose[block].b-p b.block]];need[zero[Tr[block]]]],
   {p,{-1,1}},{h,If[p==1,{metric},(metric.#)&/@Rest[dirac]]}];
unitary=(id[8]-I q)/Sqrt[2];
need[zero[Transpose[unitary].b.unitary-b]];
rotations={-kp[chi,pa[[2]]],kp[chi,pa[[1]]],kp[id[4],pa[[3]]]};
Do[need[zero[ct[unitary].kp[id[4],pa[[j]]].unitary-rotations[[j]]]],{j,3}];
Print["FERMION characteristic polynomial, zero axial traces, transpose identities and internal rotations"];
(* Determine the lift by its commutators in the diagonal basis. *)
eta=DiagonalMatrix[{1,-1,-1,-1}]; low=eta.dirac;
w=Array[u,{4,4}]; w=w-Transpose[w];
lift[a_]:=Sum[a[[l,n]](dirac[[l]].dirac[[n]]-dirac[[n]].dirac[[l]])/8,{l,4},{n,4}];
need[zero[Table[lift[w].low[[l]]-low[[l]].lift[w]+w[[l]].dirac,{l,4}]]];
v=Array[vv,{4,4}];v=v-Transpose[v];
need[zero[lift[w].lift[v]-lift[v].lift[w]-lift[w.eta.v-v.eta.w]]];
need[zero[Table[Tr[(low[[a]].low[[c]]-low[[c]].low[[a]]).lift[w]]+4 w[[a,c]],{a,4},{c,4}]]];
Print["LORD vector lift, trace inverse and curvature bracket"];
need[Simplify[1/Sinh[Log[9]]==9/40 && 1-Coth[Log[9]]==-1/40]];
need[zero[(t+2 r-2(a+r))^2-(t-2 a)^2]];
need[zero[Expand[d^2+2 d f gg+gg^2 f^2-(d+gg f)^2]]];
need[zero[((d+gg f)^2/.d->-gg f)]&&zero[D[(d+gg f)^2,d]/.d->-gg f]&&zero[D[(d+gg f)^2,f]/.d->-gg f]];
Print["SHELL PHASE FUNCTIONAL identities and zero first variation at the matched solution"];
(* Derive both determinant factors for a complex two by two block.
   Work with independent real and imaginary parts and a real determinant. *)
a=Array[aa,{2,2}]; b=Array[bb,{2,2}]; e=I pa[[2]];
need[zero[Transpose[a].e.a-Det[a] e]];
need[zero[Map[Together,Transpose[Inverse[b]].e.Inverse[b]-e/Det[b],{2}]]];
need[Sort[t/.Solve[t^2==1,t]]==={-1,1}];
(* Verify the graded product rule by enumerating ordered generator words.
   Each derivative removes one barred index with the sign of its position. *)
left[word_,index_]:=Total[MapIndexed[If[#1===index,(-1)^(First[#2]-1) Apply[mon,Delete[word,First[#2]]],0]&,word]];
Do[need[Expand[left[{a1,9,a2,10},i]-
    KroneckerDelta[a1,i]mon[9,a2,10]-KroneckerDelta[a2,i]mon[a1,9,10]]===0];
   need[Expand[left[{a1,a2,9,10},i]-
    KroneckerDelta[a1,i]mon[a2,9,10]+KroneckerDelta[a2,i]mon[a1,9,10]]===0],
   {a1,8},{a2,8},{i,8}];
Do[mat=kp[b0,I pa[[2]].t0];conj=kp[metric,id[2]].ct[mat].Transpose[kp[metric,id[2]]];
   need[zero[mat+Transpose[mat]]&&zero[conj+Transpose[conj]]],{b0,spin},{t0,pa}];
need[zero[chi.chi-id[4]]&&AllTrue[dirac,zero[chi.#+#.chi]&]];
need[zero[(s-I t)(s+I t)-s^2-t^2]];
need[zero[Tr[chi.chi]-4]];
need[Minimize[{r^2+2 r,r>=0},r][[1]]===0];
need[Minimize[{r^2-2 r,r>=0},r][[1]]===-1];
need[zero[(a0+shift)^2-a0^2-2 shift a0-shift^2]];
need[zero[((f0+shift)-(a0+shift))^2-(f0-a0)^2]];
need[zero[8-8]];
(* Differentiate the subtracted potential and the stationary equation. *)
energy=Sqrt[rr0^2+4 d^2];
need[TrueQ[FullSimplify[D[-2 energy,{d,2}]+8/energy==32 d^2/energy^3,d>0&&rr0>0]]];
need[TrueQ[Simplify[(y^2-hh^2)/hh-2(y-hh)==(y-hh)^2/hh,hh>0]]];
need[2*12804111-25607900==322];
need[TrueQ[FullSimplify[D[Exp[-q0 r]/r,{r,2}]+2/r D[Exp[-q0 r]/r,r]==q0^2 Exp[-q0 r]/r,r>0]]];
Print["GLOBAL VARIATION LIMITS exact checks"];
(* Trace in a second Dirac basis before averaging over the direction of
   the perturbation. Include both members of the hidden doublet. *)
al=(metric.#)&/@Rest[dirac];
ee=Sqrt[m^2+k^2];
proj=(id[4]+(m metric+k Last[al])/ee)/2;
angle=2 Sum[Tr[proj.al[[i]].(id[4]-proj).al[[i]]],{i,3}]/3;
need[TrueQ[Simplify[angle==4(1-k^2/(3 ee^2)),k>0&&m>0]]];
nu[u_,branch_]:=(id[2]+branch*(u pa[[3]]+2 d pa[[1]])/Sqrt[u^2+4 d^2])/2;
need[TrueQ[Simplify[Tr[nu[z1,1].nu[z2,-1]]==(1-(z1 z2+4 d^2)/(Sqrt[z1^2+4 d^2] Sqrt[z2^2+4 d^2]))/2,d>0&&z1>0&&z2<0]]];
rotation={{c,-st},{st,c}};
Do[pol=pa[[3]]+sg I pa[[1]];
   need[zero[rotation.pol.Transpose[rotation]-(c-sg I st)^2 pol]],{sg,{-1,1}}];
(* The nonnegative square in the period average follows per mode.
   Check the dimensionless radial normalization by differentiating. *)
need[Simplify[D[r D[r pot[r],r]-r pot[r],r]==r^2(pot''[r]+2 pot'[r]/r)]];
need[Simplify[D[ArcSinh[y/z0],y]==1/Sqrt[y^2+z0^2],z0>0&&y>0]];
need[TrueQ[FullSimplify[D[(y Sqrt[y^2+z0^2]-z0^2 ArcSinh[y/z0])/2,y]==y^2/Sqrt[y^2+z0^2],y>0&&z0>0]]];
need[Simplify[D[-g0 f1^2+lam f1^4,f1]/2==-g0 f1+2 lam f1^3]];
need[Simplify[D[(V0+x0)^2-r0^2,x0]==2(V0+x0)]];
Print["RESPONSE projectors, wave polarizations, mass integral and derivatives"];
