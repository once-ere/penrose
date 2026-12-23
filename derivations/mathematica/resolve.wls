(* Independent calculation. Use the diagonal time matrix. Build a basis
   of symmetric spinors from pure powers rather than component labels.
   Compare exact right null spaces for all first derivative equations. *)
require[q_]:=If[!TrueQ[q],Print["Assertion failed"];Exit[3]];
id=IdentityMatrix;pa=PauliMatrix/@Range[3];kr=KroneckerProduct;
gam=Prepend[kr[I pa[[2]],#]&/@pa,kr[pa[[3]],id[2]]];
metric={1,-1,-1,-1};low=MapThread[Times,{metric,gam}];
chi=I Apply[Dot,gam];cc=I gam[[3]].gam[[1]];
require[Tr[chi.chi]/4==1&&Total[SingularValueList[chi/2]]==2&&Tr[MatrixPower[gam[[2]].gam[[3]]/2,2]]==-1];
require[Tr[chi.chi]/16==1/4];
Print["TRACEFORM trace pairing 1 and singular value sum 2"];
col[n_,r_,b_,f_]:=Module[{u,spin,bivector,dv,cyc,tensor},
  u={b,1,b,1};require[chi.u==u];
  spin=Flatten[Outer[Times,f gam[[r]].u,Sequence@@ConstantArray[u,n-1]]];
  bivector=Table[u.cc.(low[[k]].low[[l]]-low[[l]].low[[k]]).u/2,{k,4},{l,4}];
  tensor=If[n==4,Re[f Outer[Times,bivector,bivector]],Re[f bivector]];
  (* Keep all ordered slots, including redundant antisymmetric components. *)
  dv=metric[[r]] tensor[[r]];
  cyc=Table[KroneckerDelta[r,i]tensor[[j,k]]+
     KroneckerDelta[r,j]tensor[[k,i]]+KroneckerDelta[r,k]tensor[[i,j]],{i,4},{j,4},{k,4}];
  {Join[Re[spin],Im[spin]],Flatten[dv],Flatten[cyc]}];
Do[
 require[Det[Table[If[l==0,1,t^l],{t,0,n},{l,0,n}]]!=0];
 columns=col[n,Sequence@@#]&/@Tuples[{Range[4],Range[0,n],{1,I}}];
 {bw,div,cyc}=Table[Transpose[columns[[All,index]]],{index,3}];
 kernel=NullSpace[bw];
 require[Length[kernel]==If[n==4,24,16]];
 require[MatrixRank[div]==If[n==4,16,4]&&MatrixRank[cyc]==If[n==4,16,4]];
 require[NullSpace[Join[div,cyc]]==kernel];
 If[n==4,require[NullSpace[div]==kernel&&NullSpace[cyc]==kernel]];
 Print["SPIN",n/2," real nullity ",Length[kernel],", tensor equations verified"],
 {n,{4,2}}];
