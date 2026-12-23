(* Independent exact verification using the reduced radial function.
   The input vectors are trial states only. No Python results are read. *)
SetDirectory[DirectoryName[DirectoryName[$InputFileName]]];
require[ok_]:=If[!TrueQ[ok],Print["Failed identity"];Exit[3]];
t=Import["build/trial.txt","Table"];
require[Dimensions[t]=={40,2}&&MatrixQ[t,IntegerQ]];
(* Coulomb factorization. A and B both act on the half-line. *)
op[u_,y_]:=D[y,x]+u y;
adj[u_,y_]:=-D[y,x]+u y;
a=1-1/x;b=1/2-2/x;
require[Together[adj[a,op[a,f[x]]]+f''[x]-(1-2/x) f[x]]===0];
require[Together[op[a,adj[a,f[x]]]-adj[b,op[b,f[x]]]-3 f[x]/4]===0];
require[Simplify[op[a,x Exp[-x]]==0]];
require[Simplify[D[Sqrt[1+m^2]-m^2 ArcSinh[1/m],m]==-2m (ArcSinh[1/m]-1/Sqrt[1+m^2]),m>0]];
require[Simplify[D[ArcSinh[1/m]-1/Sqrt[1+m^2],m]==-1/(m (1+m^2)^(3/2)),m>0]];
(* Conservative scale bounds independent of the logarithm series in Python. *)
low=36560439/10^8;hi=36560440/10^8;
mass[y_]:=Sqrt[1+y^2]-y^2 ArcSinh[1/y];
rate2[y_]:=1250(ArcSinh[1/y]-1/Sqrt[1+y^2]);
require[mass[low]>5/6>mass[hi]];
rates={314644,314645}/10000;
require[rates[[1]]^2<rate2[hi]<rate2[low]<rates[[2]]^2];
(* Integrate products of terms c x^j exp(-k x) via exact moments. *)
Do[require[Integrate[x^j Exp[-k x],{x,0,Infinity},Assumptions->k>0]==j!/k^(j+1)],{j,0,2}];
h[y_]:=-D[y,{x,2}]+2(beta Exp[-rate x]-1)y/x;
require[Expand[h[x Exp[-p x]]-Exp[-p x](-p^2 x+2(p-1)+2beta Exp[-rate x])]==0];
inner[u_,v_]:=Total[Flatten[Outer[Function[{l,r},
   l[[1]] r[[1]] (l[[2]]+r[[2]])!/(l[[3]]+r[[3]])^(l[[2]]+r[[2]]+1)],u,v,1]]];
verify[beta0_,rate0_]:=Module[{data,psi,image,norm,mean,var},
 data=Take[t,If[beta0==25/8,{1,20},{21,40}]];
 psi={#[[2]],1,#[[1]]/10000}&/@data;
 image=Flatten[({{-#[[1]] #[[3]]^2,1,#[[3]]},{2 #[[1]](#[[3]]-1),0,#[[3]]},
      {2 beta0 #[[1]],0,#[[3]]+rate0}}&/@psi),1];
 norm=inner[psi,psi];mean=inner[psi,image]/norm;
 var=inner[image,image]/norm-mean^2;
 require[norm>0&&mean< -1/4&&var>0];
 {beta0,rate0,mean,var,mean-var/(-1/4-mean)}];
table=Table[verify[coefficient,decay],{coefficient,{25/8,25/4}},{decay,rates}];
(* Monotone comparison in the repulsion, with outward decimal rounding. *)
limits=Table[{Floor[10^7 40 hi table[[j,2,5]]/Pi^2],
              Ceiling[10^7 40 low table[[j,1,3]]/Pi^2]},{j,2}];
Export["build/intervals-wolfram.txt",limits,"Table"];
Export["build/enclosure-wolfram.txt",N[Flatten[table,1]],"Table"];
Print["ENCLOSURE The Coulomb factorization and the first two spectral moments were verified. Integer bounds on energy in units of 10^(-12) times the cutoff are ",limits];
