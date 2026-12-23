(* Independent continuous integrations. The two midpoint resolutions
   are also calculated for comparison with the four other languages. *)
m=0.3656043945143;mu=.6;t=mu^2-m^2;s=mu Sqrt[t]/(2 Pi^2);
v=m^2(ArcSinh[1/m]-1/Sqrt[1+m^2])/(2 Pi^2);
av[u_]:=(Log[4t+u]-Log[u])/(4t);
g[d_]:=With[{p=2*.539903*d^2},3+(av[s]/4-av[v+p]-.09 av[.36(s+p)])/8];
verify[n_]:=Module[{k,w,e,rhs,u,r,d,f,x,y,a,b,la,lb,lt,wt,twist},
 k=N[(Range[n]-1/2)/n]; w=k^2/(2 Pi^2 n); e=Sqrt[k^2+m^2];
 rhs[energy_,z_?NumericQ]:=4 w.(1/Sqrt[(energy-mu)^2+4z^2]+1/Sqrt[(energy+mu)^2+4z^2]);
 d=u/.FindRoot[rhs[e,u]==1/3.155906,{u,.055,.08}];
 r=u/.FindRoot[rhs[k,u]==1/3.155906,{u,.065,.095}];
 f=u/.FindRoot[g[u]rhs[e,u]==1,{u,.02,.035}];
 x=e-mu;y=-e-mu;a=Sqrt[x^2+4d^2];b=Sqrt[y^2+4d^2];
 la=1/(4 a (x^2+3d^2));lb=1/(4 b (y^2+3d^2));
 twist=w.((1-k^2/(3 e^2))(1/e-(1-(x y+4d^2)/(a b))/(a+b)))/(2d^2);
 {n,d,r,5/6-2 Pi^2 w.((x/a-y/b)/e),f,g[f],twist,8d^2 w.(a^-3+b^-3),
  w.(la+lb),w.(x la+y lb),2 w.(Sqrt[k^2+v]-k)}];
table=verify/@{4096,16384};
If[!MatrixQ[table,NumericQ]||Dimensions[table]!={2,11},Exit[2]];
Export["build/medium-wolfram.txt",table,"Table"];
(* Third calculation with continuous integrals and an analytic vacuum primitive. *)
rhs0[mm_?NumericQ,d_?NumericQ]:=NIntegrate[2 k^2/Pi^2 Sum[1/Sqrt[(j Sqrt[k^2+mm^2]-mu)^2+4d^2],{j,{-1,1}}],{k,0,1},AccuracyGoal->11];
r=u/.FindRoot[rhs0[0,u]==1/3.155906,{u,.07,.09}];
f=u/.FindRoot[g[u]rhs0[m,u]==1,{u,.02,.035}];
w0=((2+v) Sqrt[1+v]-v^2 ArcSinh[1/Sqrt[v]]-2)/(8 Pi^2);
If[Max[Abs[table[[2,{3,5,11}]]-{r,f,w0}]]>10^-8,Exit[3]];
Print["MEDIUM Continuous integrals for both modified gaps and the vacuum primitive agree with the fine grid."];
(* Closed primitives give a second continuum bound independent of
   the right endpoint sums and their integer rounding in Python. *)
require[value_]:=If[!TrueQ[value],Print["Unverified mass inequality"];Exit[4]];
j[0,k_]:=k^2/2;
j[mass_,k_]:=(k Sqrt[k^2+mass^2]-mass^2 ArcSinh[k/mass])/2;
require[FullSimplify[D[j[b,k],k]==k^2/Sqrt[k^2+b^2],b>0&&k>0]];
upper=Append[Table[2j[i/100,1]-j[(i+1)/100,Sqrt[9/25-((i+1)/100)^2]],{i,0,39}],2j[2/5,1]];
require[Length[upper]==41&&And@@Thread[upper<83/100]];
require[FullSimplify[D[k^2/Sqrt[k^2+b^2],b]<=0&&D[k^2/Sqrt[k^2+b^2],k]>0,b>0&&k>0]];
Print["MASS All 41 analytic upper bounds are below 83/100."];
