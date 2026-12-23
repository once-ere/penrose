(* Independent symbolic checks. No output of the arithmetic program is read. *)
require[q_]:=If[!TrueQ[q],Print["Unverified expression ",q];Exit[2]];
zero[a_]:=And@@(Together[#]===0&/@Flatten[{a}]);
(* Flux constraint, pair occupation and dressed open-line correlation. *)
require[Select[Tuples[{Range[0,1],Range[0,5]}],Mod[2First[#]-Last[#],6]==0&]=={{0,0},{1,2}}];
Do[mat={{0,-2},{-2,cost}};
 eigenvector=First[NullSpace[mat-Min[Eigenvalues[mat]] IdentityMatrix[2]]];
 require[eigenvector[[2]]^2/(eigenvector.eigenvector)==If[cost==3,1/5,4/5]],{cost,{-3,3}}];
require[Expand[n+g-h+(b+h)-(a+g)-(n+b-a)]===0];
r=Exp[2Pi I/3];weight[j_]:=If[Mod[j,3]==0,t,1];
require[FullSimplify[Sum[weight[j] r^j,{j,0,5}]/Sum[weight[j],{j,0,5}]==(t-1)/(t+2)]];
require[Limit[((t-1)/(t+2))^n/.t->3n-2,n->Infinity]==1/E];
require[Limit[((t-1)/(t+2))^n/.t->3n^2-2,n->Infinity]==1];
require[Limit[(1/2)^n,n->Infinity]==0];
Print["LINK Verified the pair weights, local phase invariance and three correlation limits."];
(* Retain actual complex phases in all central factors. *)
ker=Select[Tuples[{{1,I,-1,-I},{1,-1},{1,I,-1,-I}}],Times@@#==1&];
require[(Length[Select[ker,#]]&/@{True&,Last[#]==1&,First[#]==1&,First[#]==Last[#]==1&})=={8,2,2,1}];
Print["CENTRE Kernel orders for four sets of representations are 8, 2, 2, 1."];
(* Two-level spectral decomposition at general signed energy xi. *)
pa=Normal[PauliMatrix[#]]&/@Range[3];id=IdentityMatrix[2];
hp=(xi pa[[3]]+d pa[[1]])/en;
tr=Table[Tr[(id-hp).pa[[j]].(id+hp).pa[[k]]]/4,{j,2},{k,2}];
mat=id/en-tr/(2en-w)-Transpose[tr]/(2en+w);
target={{4d^2-w^2,2I w xi},{-2I w xi,-w^2}}/(en(4en^2-w^2));
require[And@@(PolynomialRemainder[Numerator[Together[#]],en^2-d^2-xi^2,en]===0&/@Flatten[mat-target])];
require[zero[Det[{{(4d^2-w^2)a,2I w b},{-2I w b,-w^2 a}}]+w^2((4d^2-w^2)a^2+4b^2)]];
require[Limit[ArcTan[2/Sqrt[q]],q->0,Direction->"FromAbove"]==Pi/2];
require[FullSimplify[D[ArcTan[2x/Sqrt[q]]/(2Sqrt[q]),x]==1/(4x^2+q),q>0]];
Print["SPECTRUM Verified both transition denominators, the determinant and the threshold primitive."];
require[FullSimplify[Abs[en+h]+Abs[-en+h]==2en,Element[{en,h},Reals]&&en>0&&-en<h<en]];
require[FullSimplify[Abs[en+h]+Abs[-en+h]==2h,Element[{en,h},Reals]&&h>en>0]];
e=Sqrt[(xi-mu)^2+d^2];
require[zero[{D[e,{mu,2}]-d^2/e^3,D[e,d]/d-1/e,D[1/e,d]+d/e^3}]];
Print["CHARGE Verified the zero response inside the gap and the number susceptibility integrand."];
(* Trace against the normalized singlet projector. *)
singlet={0,1,-1,0}/Sqrt[2];
cross=Table[singlet.KroneckerProduct[pa[[j]],pa[[k]]].singlet,{j,3},{k,3}];
require[cross==-IdentityMatrix[3]];
qvec={q1,q2,q3};projector=IdentityMatrix[3]-Outer[Times,qvec,qvec]/(qvec.qvec);
require[zero[Tr[cross.projector]+2]&&Tr[cross]==-3];
require[FullSimplify[Integrate[1/(2(m^2+2k^2(1-u))),{u,-1,1},Assumptions->m>0&&k>0]==
  Log[1+4k^2/m^2]/(4k^2),m>0&&k>0]];
require[Limit[Log[1+4k^2/m^2]/(4k^2),m->0,Assumptions->k>0]==Infinity];
require[Expand[(c+q)+(g-q)-(c+g)]===0];
Print["AXIAL Verified spatial spin factors 3 and 2, the angular integral and its massless divergence."];
require[Integrate[k^3/4,{k,0,1}]==1/16&&4*2-2*4==0];
require[FullSimplify[D[(k Sqrt[k^2+m^2](2k^2+m^2)-m^4 ArcSinh[k/m])/8-k^4/4,k]==
 k^2(Sqrt[k^2+m^2]-k),m>0&&k>0]];
require[Tr[pa[[3]]]==0&&Tr[pa[[3]].pa[[3]]]==2];
aux=-b j/(2a);
require[zero[{2a aux+b j,a aux^2+b aux j+b^2 j^2/(4a)}]];
require[zero[(u+c)-(v+c)-(u-v)]];
Print["OFFSET Verified mode cancellation, the massive primitive, spin variance and auxiliary interaction."];
yield[x_]:=y0 x x0/(x x0+lambda y0 (x-x0));
require[zero[{yield[x0]-y0,yield'[x]+lambda yield[x]^2/x^2,Limit[yield[x],x->Infinity]-x0 y0/(x0+lambda y0)}]];
require[2/(7/8*2)==8/7&&(8/7)(1/2)^4==1/14];
Print["RELIC Verified the initial condition, dilution and annihilation solution, and two radiation ratios."];
require[zero[{D[Log[1+2u],u]-2u/(u+2u^2),D[u^2,u]/D[u+u^2,u]-2u/(1+2u),
 ((1+2u)^2-1)/4-u(1+u)}]];
f=x+c x^2;require[zero[D[f,x]x-2f+3D[f,{x,2}]box+x-6c box]];
require[zero[{D[a u^2-2a u,u]/.u->1,D[a u^2-2a u,{u,2}]-2a}]];
Print["METRIC Verified enthalpy, sound speed, trace variation and dilation identities."];
(* Use a different one-form. Check all curl components. *)
coord={x1,x2,x3,x4};pot={x2 x3,x4^3,x1^2 x4,x2};
curl[v_]:=Table[D[v[[k]],coord[[j]]]-D[v[[j]],coord[[k]]],{j,4},{k,4}];
field=curl[pot];
new=Integrate[u coord.(field/.Thread[coord->u coord]),{u,0,1}];
require[zero[curl[new]-field]];
require[zero[pa[[1]].pa[[2]]-pa[[2]].pa[[1]]-2I pa[[3]]]];
Print["FORMS Verified the radial potential on a closed two-form and the commutator of two connection matrices."];
(* Differentiate the sum at arbitrary momentum. *)
Clear[mg,dd,ep,em];
em=Sqrt[(Sqrt[mg^2+k^2]-mu)^2+4dd^2];ep=Sqrt[(Sqrt[mg^2+k^2]+mu)^2+4dd^2];
both=mg^2/(4gp)+dd^2/gg-2(em+ep-2k);
require[zero[D[both,dd]/(2dd)-1/gg+4(1/em+1/ep)]];
require[zero[D[both,mg]/mg-1/(2gp)+2((Sqrt[mg^2+k^2]-mu)/em+(Sqrt[mg^2+k^2]+mu)/ep)/Sqrt[mg^2+k^2]]];
require[SeriesCoefficient[(x^2-a^2)^2,{x,a,0}]==0&&SeriesCoefficient[(x^2-a^2)^2,{x,a,1}]==0&&
 FullSimplify[SeriesCoefficient[(x^2-a^2)^2,{x,a,2}]==4a^2]];
require[539903/10^6-5398196454/10^10==833546/10^10];
Print["BRANCH Verified both first derivatives and an independent change of curvature."];
require[Expand[xx yy2 v2-xx v1 yy2-(v2-v1)xx yy2]===0];
require[Expand[x y-u v-(x-u)y-u(y-v)]===0&&Expand[x^2-u^2-(x-u)(x+u)]===0];
test=(Cosh[2x]-1)/4;
require[FullSimplify[D[test,{x,2}]==4test+1]&&((test/.x->0)==0)&&((D[test,x]/.x->0)==0)];
require[Integrate[Exp[-2a x],{x,0,Infinity},Assumptions->a>0]==1/(2a)];
require[34682565/10^7+(6/10000)^2/(8/5)==3468256725/10^9];
Print["TAIL Verified the comparison identities, residual bound equation and exponential tail integral."];
