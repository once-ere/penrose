(* Differentiate a closed pressure expression at fixed microscopic coupling.
   Confirm its free primitive by differentiation before numerical evaluation. *)
SetDirectory[DirectoryName[DirectoryName[$InputFileName]]];
k=Sqrt[x^2-225]; density=x k/Pi^2;
gap=Csch[500 Log[9]/(x k)];
free=(x k(2 k^2-675)+151875 ArcSinh[k/15])/(12 Pi^2);
If[!TrueQ[FullSimplify[D[free,x]==2 k^3/(3 Pi^2),x>15]],Exit[2]];
pressure=free+density (Coth[500 Log[9]/(x k)]-1);
number=D[pressure,x]; energy=(x+15)number-pressure;
If[!TrueQ[Simplify[D[energy,x]-(x+15)D[number,x]]==0],Exit[3]];
verify[mu_]:=N[{x,pressure,number,energy,gap,((number/.x->25)/number)^(1/3),
  pressure/energy,number/D[energy,x]}/.x->mu,17];
table=verify/@Range[25,22,-1/10];
If[Dimensions[table]!={31,8}||!MatrixQ[table,NumericQ],Exit[4]];
Export["build/medium-wolfram.txt",table,"Table"];
Print["MEDIUM differentiated the pressure, density and energy independently"];
