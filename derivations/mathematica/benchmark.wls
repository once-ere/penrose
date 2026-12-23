(* Evaluate both branches as vectors, using a secant search rather than
   bisection. The mass is obtained from the analytic stationary equation.
   The last calculation splits the cusp at the Fermi surface. *)
SetDirectory[DirectoryName[DirectoryName[$InputFileName]]];
coupling=3.155906;
mass=m/.FindRoot[Sqrt[1+m^2]-m^2 ArcSinh[1/m]==5/6,{m,0.3,0.4}];
vac=mass^2/(2.4 Pi^2)-((2+mass^2)Sqrt[1+mass^2]-mass^4 ArcSinh[1/mass]-2)/(4 Pi^2);
vec=mass Sqrt[(ArcSinh[1/mass]-1/Sqrt[1+mass^2])/(2 Pi^2)];
kf=Sqrt[.36-mass^2];
verify[n_]:=Module[{k,weights,eps,energies,eq,gap,eg,ztime,zspace=.539903,alpha=.04/Pi,all},
  k=N[(Range[n]-.5)/n]; weights=k^2/(2 n Pi^2);
  eps=Sqrt[k^2+mass^2];
  energies[d_?NumericQ]:=Sqrt[(eps+#)^2+4 d^2]&/@{-.6,.6};
  eq[d_?NumericQ]:=4 weights.Total[1/energies[d]]-1/coupling;
  gap=d/.FindRoot[eq[d],{d,.055,.08}];
  eg=gap^2/coupling-2 weights.(Total[energies[gap]]-Abs[eps-.6]-eps-.6);
  ztime=weights.Total[energies[gap]^(-3)];
  all=vac-62/(16 Pi^2);
  {n,mass,vac,kf,vec,gap,2 gap,eg,ztime,Sqrt[zspace/ztime],
    .6 gap Sqrt[2 zspace],gap Sqrt[2 zspace],alpha,-mass alpha^2/4,
    all,2.2404/(-vac)^.25,2.2404/(-all)^.25,4 gap}];
data=verify/@{16384,65536};
If[!MatrixQ[data,NumericQ]||Dimensions[data]!={2,18},Exit[2]];
Export["build/values-wolfram.txt",data,"Table"];
(* Integrate the elementary stationary conditions by symbolic differentiation.
   This is a check of antiderivatives. No evolution equation is solved. *)
f=(p Sqrt[p^2+m^2](2 p^2+m^2)-m^4 ArcSinh[p/m])/8;
If[!TrueQ[FullSimplify[D[f,p]==p^2 Sqrt[p^2+m^2],m>0&&p>0]],Exit[3]];
If[!TrueQ[FullSimplify[D[ArcSinh[p/m]-p/Sqrt[m^2+p^2],p]==p^2/(p^2+m^2)^(3/2),m>0&&p>0]],Exit[4]];
Print["Vacuum and vector primitives verified"];
