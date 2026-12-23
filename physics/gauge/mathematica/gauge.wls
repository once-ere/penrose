(* Independent calculation from phase characters, a direct chiral generator,
   the gauge mass characteristic equation and a four-component spin matrix.
   Execute from physics/gauge. No Python data are read. *)
ClearAll["Global`*"];
out={};
check[tag_,terms_]:=If[AllTrue[Flatten[{terms}],TrueQ[FullSimplify[#]==0]&],
 AppendTo[out,tag],Print["Failed ",tag];Exit[2]];
id=IdentityMatrix[4];q={1,-1};charges={{3,0},{2,2}};
(* Independently use actual differentiable local phases in two coordinates. *)
pot={A[x,y],B[x,y]};par={x^2 y,Sin[x y]+x};gg={g,h};
testLocal[n_]:=Module[{phase=Exp[I n.par],d=psi[x,y],coupling=n gg},
 D[phase d,x]+I (coupling.(pot-D[par,x]/gg)) phase d-phase(D[d,x]+I (coupling.pot)d)];
check["DG01",{testLocal/@Prepend[charges,q],D[D[par,x],y]-D[D[par,y],x]}];
(* Independent occupation spectrum: B is the signed occupation. *)
states=Tuples[{0,1},4];nums=Total/@states;signed=states.{1,1,-1,-1};
number=DiagonalMatrix[nums];scalar=DiagonalMatrix[signed];quartic=scalar.scalar-number;
cm[a_,b_]:=a.b-b.a;
ann[k_]:=Table[If[st[[k]]==1&&ReplacePart[st,k->0]===row,(-1)^Total[Take[st,k-1]],0],{row,states},{st,states}];
ff=ann/@Range[4];
check["DG02",{Table[cm[number,a]+a,{a,ff}],cm[scalar,number],cm[quartic,number],
 FullSimplify[Exp[-I q.par]Exp[I q.par]]-1}];
(* A generating polynomial tests all cubic coefficients at once. *)
linear=({s,t}.#&/@{q,-q});
check["DG03",{Total[linear],Total[linear^3],Total[Times@@#&/@{q,-q}]+2}];
(* Use formal polynomial parity to test all kinetic cross terms. *)
poly=a^2+b^2+2mix a b+outside^2;
check["DG04",{Table[D[id,var],{var,Array[bg,12]}],(poly/.{a->-a,b->-b})-poly,
 Table[(term/.{a->-a,b->-b})+term,{term,{a outside,b outside}}]}];
(* The inverse of the condensate matrix parametrizes the allowed angles,
   measured as a fraction of one turn. Reduce them modulo one. *)
group=Union[Mod[Inverse[charges].#,1]&/@Tuples[Range[0,5],2]];
gen={1/3,1/6};
If[group=!=Sort[Table[Mod[j gen,1],{j,0,5}]],Print[group];Exit[3]];
check["DG05",{Det[charges]-6,Mod[6{q,-q,charges[[1]],charges[[2]]}.gen,6]-{1,5,0,0},
 6q-{4,-3}.charges}];
mat=Total[MapThread[#1^2 Outer[Times,#2,#2]& ,{{v,w},charges.DiagonalMatrix[gg]}]];
check["DG06",{Det[mat]-36g^2 h^2 v^2 w^2,
 (D[lambda (2v r+r^2)^2/4,{r,2}]/.r->0)-2lambda v^2}];
(* Partial fraction test for the propagator, independent of the projectors. *)
ref=mat/.{g->1/2,h->1/2,v->1,w->1};
poles={(17-Sqrt[145])/8,(17+Sqrt[145])/8};
amps={1/4+2/Sqrt[145],1/4-2/Sqrt[145]};
green=Exp[-m r]/(4 Pi r);
check["DG07",{CharacteristicPolynomial[ref,z]-Times@@(z-poles),
 q.Inverse[z IdentityMatrix[2]+ref].q/4-Total[amps/(z+poles)],
 D[r^2 D[green,r],r]/r^2-m^2 green,Limit[-4Pi r^2 D[green,r],r->0]-1}];
(* Build the projected interaction by second quantization of the current. *)
alpha=Table[KroneckerProduct[PauliMatrix[1],PauliMatrix[j]],{j,3}];
beta=DiagonalMatrix[{1,1,-1,-1}];
lift[b_]:=Sum[b[[j,k]] Transpose[ff[[j]]].ff[[k]],{j,4},{k,4}];
base[p_]:=lift[3beta+p.alpha/2]+quartic/16;
interacting=base[{1,2,-1}]+lift[(id+alpha[[1]]-alpha[[3]])/2];
check["DG08",{interacting-base[{2,2,-2}]-number/2,ConjugateTranspose[interacting]-interacting,
 cm[interacting,number]}];
If[interacting===base[{1,2,-1}],Exit[4]];
Export["results/gauge-wolfram.txt",StringJoin[(#<>" PASS\n")&/@out],"Text"];Print[out];
(* Derive the radial force by symbolic differentiation. Use a separate
   eigenvector calculation at high precision to evaluate the two poles. *)
spectrum=SortBy[Transpose[Eigensystem[ref]],First];
rho=Table[(q.Normalize[pair[[2]]])^2/4,{pair,spectrum}];
check["DG12",{rho-amps,Total[rho]-1/2}];
pieces=rho Exp[-Sqrt[poles] r]/(4Pi r);
force=-D[Total[pieces],r];
observations=Table[With[{r0=2/25 100^(j/160)},
 N[Join[{r0},pieces,{Total[pieces],force}]/.r->r0,17]],{j,0,160}];
Export["results/exchange-wolfram.csv",Prepend[observations,{"R","light","heavy","sum","force"}],"CSV"];
(* Ward identity on an arbitrary chord p -> p+k in the chiral basis. *)
gam=Prepend[Table[KroneckerProduct[I PauliMatrix[2],PauliMatrix[j]],{j,3}],
 KroneckerProduct[PauliMatrix[1],IdentityMatrix[2]]];
kin[p_]:=p.gam-m id;
u4=Array[uu,4];w4=Array[ww,4];
check["DG13",Table[weight w4.gam-weight(kin[u4+w4]-kin[u4]),{weight,{g,-h}}]];
Export["results/extension-wolfram.txt",StringJoin[(#<>" PASS\n")&/@Take[out,-2]],"Text"];
