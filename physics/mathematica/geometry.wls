(* Geometric verification in static coordinates. Work with exact tensors.
   Cache contractions, not values from any external calculation. *)
ClearAll["Global`*"]; out={};
check[id_,expr_]:=If[AllTrue[Flatten[{expr}],TrueQ[FullSimplify[#]==0]&],AppendTo[out,id],Print["FAIL ",id];Exit[2]];
id=IdentityMatrix[2];hh=KroneckerProduct[PauliMatrix[1],id];
xx={{t+z,x-I y},{x+I y,t-z}};trans=ArrayFlatten[{{id,I xx},{0,id}}];
realad[a_]:=ComplexExpand[ConjugateTranspose[a]];
line=Join[I xx,id];k={{1,I},{-I,1}};
check["T1",{realad[line].hh.line,Det[trans]-1,realad[trans].hh.trans-hh,Det[k],k.{1,I},
 Det[xx]-t^2+x^2+y^2+z^2,Det[Join[line,Join[I id,id],2]]+Det[xx-id]}];
check["T2",Det[D[{u,v+u^2/l},{{u,v}}]]-1];
(* Connection and curvature from metric derivatives in separate coordinate charts. *)
coords[1]=coords[2]={t,r,mu,phi};coords[3]={u,v,x,y};
f=1-2m/r;metric[1]=DiagonalMatrix[{f,-1/f,-r^2/(1-mu^2),-r^2(1-mu^2)}];
metric[2]=r^2 metric[1];metric[3]={{(x+I y)^2,1,0,0},{1,0,0,0},{0,0,-1,0},{0,0,0,-1}};
Do[invg[h]=Inverse[metric[h]],{h,3}];
dg[h_,i_,j_,k_]:=D[metric[h][[i,j]],coords[h][[k]]];
ch[h_,i_,j_,k_]:=ch[h,i,j,k]=Together[Sum[invg[h][[i,a]](dg[h,a,k,j]+dg[h,a,j,k]-dg[h,j,k,a])/2,{a,4}]];
part[h_,i_,j_,k_,l_]:=D[ch[h,i,j,l],coords[h][[k]]]+Sum[ch[h,i,a,k]ch[h,a,j,l],{a,4}];
ri[h_,i_,j_,k_,l_]:=ri[h,i,j,k,l]=Together[part[h,i,j,k,l]-part[h,i,j,l,k]];
Do[ric[h]=Table[Together[Sum[ri[h,i,j,i,l],{i,4}]],{j,4},{l,4}];
 sch[h]=Together[(ric[h]-metric[h] Tr[invg[h].ric[h]]/6)/2],{h,3}];
piece[h_,i_,j_,k_,l_]:=KroneckerDelta[i,k]sch[h][[j,l]]-metric[h][[j,k]](invg[h].sch[h])[[i,l]];
wey[h_,i_,j_,k_,l_]:=Together[ri[h,i,j,k,l]-piece[h,i,j,k,l]+piece[h,i,j,l,k]];
inds=Tuples[Range[4],4];
sq=Total[(ri[1,Sequence@@#]^2 metric[1][[First[#],First[#]]] Times@@(invg[1][[#, #]]&/@Rest[#]))&/@inds];
check["W1",{ric[1],sq-48m^2/r^6,Table[wey[1,Sequence@@p]-wey[2,Sequence@@p],{p,inds}],
 Table[Sum[wey[2,i,j,i,l],{i,4}],{j,4},{l,4}],Table[ri[1,Sequence@@p]/.m->0,{p,inds}]}];
(* Nonzero plane wave curvature belongs to one Hodge eigenspace. *)
low=metric[3].Table[ri[3,i,j,k,l],{i,4},{j,4},{k,4},{l,4}];
dual=ArrayReshape[Table[Sum[Normal[LeviCivitaTensor[4]][[i,j,a,b]](invg[3].low[[All,All,kk,ll]].invg[3])[[a,b]]/2,
 {a,4},{b,4}],{i,4},{j,4},{kk,4},{ll,4}],{4,4,4,4}];
check["T3",{ric[3],dual-I low,low[[1,3,1,3]]+1}];
check["W2",Table[(D[Times@@(1+t vec),t]/.t->0)-Total[vec],{vec,{{2,-1,-1},{-1,-1,-1}}}]];

(* Explicit factorization over the complex numbers, including infinity. *)

actual=Table[Sort[Join[If[Exponent[p,z]<4,{4-Exponent[p,z]},{}],
 Flatten[ConstantArray[Last[#],Exponent[First[#],z]]&/@Rest[FactorList[p]]]]],{p,{z^4+1,1+6z^2,6z^2,4z,1}}];
If[actual=!={{1,1,1,1},{1,1,2},{2,2},{1,3},{4}},Print[actual];Exit[1]];
AppendTo[out,"W3"];
(* Use the derivative of the angular metric to compute each expansion. *)
radial={{f,-1},{-1,0}};normals={{1,f/2},{0,-1}};q=metric[1][[3;;,3;;]];
expansions=(Tr[Inverse[q].D[q,r]]/2)normals[[All,2]];
check["S1",{normals.radial.Transpose[normals]-{{0,1},{1,0}},expansions-{f/r,-2/r},
 Table[Sign[expansions/.{m->1,r->j}],{j,3}]-{{-1,-1},{0,-1},{1,-1}}}];
Print[out];Export["results/geometry-wolfram.txt",StringJoin[(#<>" PASS\n")&/@out],"Text"];
