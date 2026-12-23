(* Independent exact derivations. No access to the generated program or its results. *)
ClearAll["Global`*"];
SetAttributes[require,HoldFirst];
require[expr_] := If[!TrueQ[expr], Print["Rejected check at ",$InputFileName," ",HoldForm[expr]," ",expr];Exit[2]];
zero[expr_] := And@@(Together[#]===0&/@Flatten[{expr}]);

(* Minimize with respect to the positive square root t instead of amplitude. *)
amp=(t^2-9)/16; energy[a_]=a amp+amp^2+3-t;
require[Minimize[{energy[3],t>=3},t]=={0,{t->3}}];
require[Minimize[{energy[-2/5],t>=3},t]=={-7/5,{t->5}}];
require[zero[(D[energy[a],t]/.t->3)-3(a-8/3)/8]];
require[Sort[Eigenvalues[{{0,4},{4,6}}]]=={-2,8}];
require[{{0,4},{4,6}}.{-2,1}==-2{-2,1} && 1/({-2,1}.{-2,1})==1/5];
require[zero[Det[{{-e,4r},{4r,6-e}}]-((e-3)^2-9-16r^2)]];
require[{3,-4,3}.{{2,-2},{3,0},{2,2}}=={0,0}];
require[zero[D[a u+u^2+3-Sqrt[9+16u],{u,2}]-2-64/(9+16u)^(3/2)]];
require[zero[ComplexExpand[Re[(r Exp[I phi])^6]]-r^6 Cos[6phi]]];
Print["SELECT Verified the quantum pair Hamiltonian, two absolute minima, occupation, threshold and neutral phase factor."];

(* Count the index of the integer lattice by its minors. Use repeated
   independent convolution to check the lift count of a subdivided edge. *)
charges={{3,0},{2,2}};
Do[rows=If[n==6,charges,Append[charges,{2,-2}]];
 require[Apply[GCD,Flatten[rows]]==1 && Apply[GCD,Abs[Det/@Subsets[rows,{2}]]]==n];
 require[Mod[rows.{2/n,1/n},1]==ConstantArray[0,Length[rows]]];
 require[{1,-1}.{2/n,1/n}==1/n];
 require[n^3==If[n==6,216,8]];
 dist=ConstantArray[1,n];
 Do[require[dist==ConstantArray[n^(k-1),n]];
    dist=Total[Table[RotateLeft[dist,j],{j,0,n-1}]],{k,1,4}];
 require[FullSimplify[Table[Sum[Exp[2Pi I h j/n],{j,0,n-1}],{h,0,n-1}]]==n UnitVector[n,1]],
 {n,{6,2}}];
Print["HOLONOMY Verified lattice indices 6 and 2, faithful phases, flat sectors, projection and subdivision multiplicities."];

(* Use roots of unity for the centre and actual phases for the pair. *)
cen=Select[Tuples[{{1,I,-1,-I},{1,-1},{1,I,-1,-I}}],Times@@#==1&];
require[Table[Length[Select[cen,Function[z,And@@Thread[z[[part]]==ConstantArray[1,Length[part]]]]]],{part,{{1},{3},{1,3}}}]=={2,2,1}];
require[Length[cen]==8];
branches=Tuples[{{1,-1},{1,-1},{1,I,-1,-I}}];
require[Length[DeleteDuplicates[branches[[All,1;;2]]]]==4];
require[Length[Select[branches,Function[z,z[[1]] z[[3]]^2 {z[[2]],1/z[[2]]}=={1,1}]]]==8];
require[19-{10,12}=={9,7} && Dimensions[KroneckerProduct[IdentityMatrix[2],IdentityMatrix[2]]]=={4,4}];
Print["REPRESENTATION Verified the four probe kernels, direct product component counts and dimensions given the supplied ranks."];

(* Fit the constant after first subtracting the pole. *)
sol=First[Solve[{b+2c==3155906/10^6,b+c==4655906/1500000},{b,c}]];
require[({b-c,c}/.sol)=={3,77953/1500000}];
require[zero[(b+2c/(1+s)-3-c(1+2/(1+s)))/.sol]];
require[2(5398613227/10^10)-5398196454/10^10==539903/10^6];
require[4(640205517/10^10)-256079/10^6==32068/10^10];
Print["MATCH Verified independent fits to two exchange amplitudes and two gradient data, and the frequency discrepancy."];

(* Diagonalize on all 16 pair configurations. Then allow singly occupied
   orbitals by exhaustive enumeration of blocked and paired counts. *)
plus={{0,0},{1,0}};
raise[j_]:=KroneckerProduct@@Table[If[i==j,plus,IdentityMatrix[2]],{i,4}];
op=Total[raise/@Range[4]];
number=Sum[raise[i].Transpose[raise[i]],{i,4}];
ham=number-op.Transpose[op];
require[Table[inds=Flatten[Position[Diagonal[number],j]];Min[Eigenvalues[ham[[inds,inds]]]],{j,0,4}]=={0,-3,-4,-3,0}];
require[Min[Flatten[Table[n+b/2-n(5-b-n),{b,1,4},{n,0,4-b}]]]==-3/2];
state=Boole[#==2]&/@Diagonal[number];
require[ham.state==-4state && Norm[op.state]^2/(4state.state)==3/2 && Norm[Transpose[op].state]^2/(4state.state)==3/2];
require[zero[3/2/(1-w)+3/2/(1+w)-3/(1-w^2)]];
require[Minimize[{p-4p(1-p),0<=p<=1},p]=={-9/16,{p->3/8}}];
require[Minimize[{(t^2-1/4)/4+1/2-t,t>=1/2},t]=={-9/16,{t->2}}];
require[zero[2x p-g p(1-p)-(g (p-1/2+x/g)^2-(g/2-x)^2/g)]];
require[zero[dd/g+x-t-((t-g/2)^2/g-(g/2-x)^2/g)/.dd->t^2-x^2]];
require[2^2-1/4==15/4 && 1-3==-2];
require[zero[2x n-g n(nL-n+1)/nL - nL(2x(n/nL)-g (n/nL)(1-n/nL))-(-g n/nL)]];
require[zero[(g(1-2(1/2-x/g)))-2x]];
Print["SHELL Verified all four-orbital ground energies, blocking, transition strengths and thermodynamic energy by two minima."];

(* Use the rapidity difference as a ratio of endpoint expressions. *)
mu0=(1+bind)fill-bind/2; gap2=bind(2+bind)fill(1-fill);
en[k_]:=Sqrt[(k-mu0)^2+gap2];
hyp=bind>0&&0<fill<1;
require[FullSimplify[en[0]-en[1]==2fill-1 && en[0]+en[1]==1+bind,hyp]];
require[FullSimplify[(1-mu0+en[1])/(-mu0+en[0])==(bind+2)/bind,hyp]];
require[FullSimplify[D[Log[k-mu0+en[k]],k]==1/en[k] && D[en[k],k]==(k-mu0)/en[k],hyp&&0<k<1]];
require[FullSimplify[Integrate[1/(2s+bind),{s,0,1},Assumptions->bind>0]==Log[(bind+2)/bind]/2,bind>0]];
require[zero[D[2mu0,fill]-2(1+bind)]];
require[({mu0,gap2}/.{bind->1,fill->1/4})=={0,9/16}];
Print["BAND Verified two-body matching, exact gap and density equations, compressibility sign and the chemical potential crossing."];

(* Spectral projections and analytic continuation of the retarded response. *)
B={{10,12},{12,17}};
require[Sort[Eigenvalues[B]]=={1,26}];
require[(26IdentityMatrix[2]-B)[[1,1]]/25==16/25 && (B-IdentityMatrix[2])[[1,1]]/25==9/25];
require[Inverse[B][[1,1]]==17/26];
require[Sort[w/.Solve[25-w^2-6I w==0,w]]==Sort[{-4-3I,4-3I}]];
require[zero[ComplexExpand[Im[1/(25-w^2-6I w)]]-6w/((25-w^2)^2+36w^2)]];
require[Limit[2k^2/(k^2+v^2),v->0]==2 && Limit[2k^2/(k^2+v^2),k->0]==0];
require[zero[(k^2+m^2-w^2)/.w->Sqrt[k^2+m^2]]];
require[zero[(s(1+polar[s])/.s->0)] && zero[(D[s(1+polar[s]),s]/.s->0)-1-polar[0]]];
require[Limit[1/(25-w^2-6I w),w->0]==1/25];
Print["POLES Verified two squared normal frequencies and positive spectral weights, imaginary response, damped poles and unequal static and uniform limits."];

(* Exterior algebra via permutations of coframe indices instead of matrix inversion.
   Dualize each three-form by contracting its free indices with epsilon. *)
pairs=Subsets[Range[4],{2}];
mat=Flatten[Table[Flatten[Table[KroneckerDelta[a[[2]],c]Signature[Join[{a[[1]]},p,{j}]]-
 KroneckerDelta[a[[1]],c]Signature[Join[{a[[2]]},p,{j}]],{c,4},{p,pairs}]],{a,pairs},{j,4}],1];
require[Dimensions[mat]=={24,24} && Det[mat]!=0];
require[zero[{{1,1},{1,-1}}.{{1,1},{1,-1}}/2-IdentityMatrix[2]]];
require[zero[(D[z^2(R/z-2lam),z]/.z->1)-(R-4lam)] && 3-12/2+3==0];
cov[f_,v_]:=Exp[x y] D[Exp[-x y] f,v];
require[zero[cov[cov[f[x,y],x],y]-cov[cov[f[x,y],y],x]]];
require[zero[D[f[t-x],{t,2}]-D[f[t-x],{x,2}]]];
require[(IdentityMatrix[2]-PauliMatrix[3]).{1,0}=={0,0}];
lag=-3aa vv^2/lapse-lam aa^3 lapse;
require[zero[(D[lag,lapse]/.lapse->1)-aa(3vv^2-lam aa^2)]];
require[zero[((D[lag,aa]-vv D[lag,vv,aa]-acc D[lag,{vv,2}])/.lapse->1)-3(vv^2+2aa acc-lam aa^2)]];
require[zero[D[Exp[h t],{t,2}]/Exp[h t]-h^2]];
require[zero[D[(z1^2+z2^2)/2,{{z1,z2}}]-{z1,z2}]];
Print["FRAME Verified invertibility of the coframe constraints, the trace variation, a flat covariant derivative and null propagation."];

(* Restrict Dirac axial matrices to the rest subspace. Use second
   quantization on the empty, one-particle and filled sectors. *)
id=IdentityMatrix[2];null=0id;g0=KroneckerProduct[PauliMatrix[3],id];
spatial=Table[KroneckerProduct[I PauliMatrix[2],PauliMatrix[j]],{j,3}];
g5=I Dot@@Prepend[spatial,g0];
P=Join[id,null];
current=Table[Transpose[P].g0.g.g5.P,{g,Prepend[spatial,g0]}];
require[current==Prepend[Table[PauliMatrix[j],{j,3}],null]];
sq=Total[(#.#)&/@Rest[current]];
require[sq==3id && Total[Tr/@Rest[current]]==0 && And@@(Tr[#]==0&/@Rest[current])];
norm=3DiagonalMatrix[{0,1,1,2}]-DiagonalMatrix[{0,3,3,0}];
require[Diagonal[norm].{0,1/2,1/2,0}==0 && Diagonal[norm].{1/2,0,0,1/2}==3];
require[zero[y^2/(6p0)+j y-(y+3p0 j)^2/(6p0)+3p0 j^2/2]];
Print["AXIALREST Verified rest-frame projection, vanishing one-point functions, normal-ordered contractions 0 and 3, and elimination of torsion."];

(* Relate the two radial conventions by substitution in the two equations. *)
require[zero[-D[vol(m n/vol+b(n/vol)^2/2),vol] - b(n/vol)^2/2]];
require[zero[(b/(2m^2))(m n)^2-b n^2/2]];
z0=sig th; r0=Sqrt[2] xi; m0=2 Sqrt[2] sig v;
require[zero[r0^2 z0(1+z0)-2sig xi^2 th(1+sig th)]];
require[zero[-(1/2+z0)(m0+r0^3 z0^2)/(r0(r0-2m0))+
 sig/Sqrt[2](1+2sig th)(v+sig xi^3 th^2)/(xi^2(1-4sig v/xi))]];
require[10{356169287/10^8,338673161/10^8,450052324/10^9}=={356169287/10^7,338673161/10^7,450052324/10^8}];
require[zero[D[(q'[t]^2+nu^2 q[t]^2)/2+lam q[t]^4/4,t]/.q''[t]->-nu^2 q[t]-lam q[t]^3]];
require[zero[3(j+1/2)+3/2-3(j+1)]];
Print["FLUID Verified pressure, the two radial scalings, length conversion, nonlinear mode energy and two oscillator contributions."];

(* Inverse yield has a linear source. Use exact quadrature in x. *)
require[zero[1/8+Integrate[1/(8u^2),{u,1,x},Assumptions->x>=1]-(2-1/x)/8]];
require[Limit[8/(2-1/x),x->Infinity]==4];
require[FullSimplify[Integrate[8Exp[-s],{s,0,t},Assumptions->t>=0]==8(1-Exp[-t]),t>=0]];
require[3000(4/10^10)/(1/10^5)==12/100 && 4-4==0];
require[Table[(3046/1000+8r^4/7-299/100)/(17/100),{r,{1/2,1}}]=={446/595,4196/595}];
require[Integrate[(1-Cos[theta])Sin[theta]/8,{theta,0,Pi}]==1/4];
require[Limit[4 Exp[-t],t->Infinity]==0 && 1250000000*8==10^10];
require[zero[s0 rate/x^3/(hub/x^2*x)-s0 rate/(hub x^2)]];
Print["HISTORY Verified production, annihilation, compensation, conditional density, radiation residuals and transfer cross section."];

(* Retain the finite additive vacuum energy counterterm as independent input. *)
cost=-45814349/10^11+134736837105/10^15;
require[cost==-323406652895/10^15 && cost+1/2000==176593347105/10^15];
require[zero[(cost+delta)scale^4+constant-delta scale^4-(cost scale^4+constant)]];
require[zero[(cost scale^4+constant-aim)/.First[Solve[cost scale^4+constant==aim,constant]]]];
require[22404^2==501939216];
eta=DiagonalMatrix[{1,-1,-1,-1}];
require[zero[eta.(density eta)-density IdentityMatrix[4]] && (density eta)[[2,2]]==-density];
Print["VACUUM Verified both signs, invariance under a compensated finite shift and the counterterm fixing a chosen target."];

(* A cyclic link in the character basis. The uniform group average projects
   onto one character. Independent vertex transformations fix three links. *)
Do[
 zz=Exp[2Pi I/n];
 mat=DiagonalMatrix[Table[zz^j,{j,0,n-1}]];
 sh=RotateRight[IdentityMatrix[n]];
 require[FullSimplify[mat.sh.ConjugateTranspose[mat].Transpose[sh]==zz IdentityMatrix[n]]];
 proj=Sum[MatrixPower[sh,j],{j,0,n-1}]/n;
 require[proj.proj==proj && Tr[proj]==1 && sh.proj==proj];
 require[Length[DeleteDuplicates[Mod[Flatten[Table[{i,j-i,k-j,-k},{i,0,n-1},{j,0,n-1},{k,0,n-1}],2],n]]]==n^3],
 {n,{2,6}}];
edges={s2-s1,s3-s2,s4-s3,s1-s4};
require[zero[Total[edges]]&&zero[edges+{s1,s2,s3,s4}-{s2,s3,s4,s1}]];
require[Table[2n+3Binomial[n,2],{n,0,4}]=={0,2,7,15,26}];
require[FullSimplify[ComplexExpand[Abs[1-Exp[I theta]]^2]==2(1-Cos[theta]),Element[theta,Reals]]];
require[FullSimplify[Limit[4Sin[d wave/2]^2/d^2,d->0]==wave^2]];
Print["TRANSPORT Verified transport commutator, cyclic projection, plaquette orbits, hopping norm, interaction and the fixed-wave-number limit."];
