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
Print["ALG 15 generators, trace inertia 8 and 7"];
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
Print["FERMION full characteristic polynomial and axial traces"];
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
Print["SHELL PHASE FUNCTIONAL identities"];
