(* Evaluate both branches as vectors, using a secant search rather than
   bisection. The mass is obtained from the analytic stationary equation.
   The last calculation splits the cusp at the Fermi surface. *)
SetDirectory[DirectoryName[DirectoryName[$InputFileName]]];
coupling=3.155906;
mass=m/.FindRoot[Sqrt[1+m^2]-m^2 ArcSinh[1/m]==5/6,{m,0.3,0.4}];
vac=mass^2/(2.4 Pi^2)-((2+mass^2)Sqrt[1+mass^2]-mass^4 ArcSinh[1/mass]-2)/(4 Pi^2);
vec=mass Sqrt[(ArcSinh[1/mass]-1/Sqrt[1+mass^2])/(2 Pi^2)];
kf=Sqrt[.36-mass^2];
(* Independently diagonalize the exponential-basis matrix pencil.
   Also integrate the angular average by evaluating its primitive. *)
binding[size_,beta_,range_]:=Module[{t,s,b,ham},
  t=N[250^(Range[0,size-1]/(size-1)),40];
  s=Outer[Plus,t,t];b=2/s^3;
  ham=b Outer[Times,t,t]-2/s^2+2 beta/(s+SetPrecision[range,40])^2;
  N[Min[Re[Eigenvalues[{ham,b}]]]]];
avg[y_]:=(Log[y^2+4 kf^2]-Log[y^2])/(4 kf^2);
If[!TrueQ[Simplify[D[-Log[w^2+2 k^2(1-t)]/(4 k^2),t]==1/(2(w^2+2 k^2(1-t))) ]],Exit[5]];
verify[n_]:=Module[{k,weights,eps,energies,eq,gap,eg,ztime,zspace=.539903,alpha=.04/Pi,all,screen,combined,bound,screened,zero,r0,excess,pressure,twist},
  k=N[(Range[n]-.5)/n]; weights=k^2/(2 n Pi^2);
  eps=Sqrt[k^2+mass^2];
  energies[d_?NumericQ]:=Sqrt[(eps+#)^2+4 d^2]&/@{-.6,.6};
  eq[d_?NumericQ]:=4 weights.Total[1/energies[d]]-1/coupling;
  gap=d/.FindRoot[eq[d],{d,.055,.08}];
  eg=gap^2/coupling-2 weights.(Total[energies[gap]]-Abs[eps-.6]-eps-.6);
  ztime=weights.Total[energies[gap]^(-3)];
  all=vac-62/(16 Pi^2);
  screen=Sqrt[.6 kf/(2 Pi^2)];combined=Sqrt[vec^2+2 gap^2 zspace];
  bound[size_,beta_]:=mass alpha^2/4 binding[size,beta,2 vec/(mass alpha)];
  screened=(avg[screen]/4-avg[combined]-.09 avg[.6 Sqrt[screen^2+2 gap^2 zspace]])/8;
  zero[x_?NumericQ]:=Module[{s=Sqrt[x Sqrt[x^2+mass^2]/(2 Pi^2)],f},
    f[y_]:=Log[1+4 x^2/y^2];f[s]/4-f[vec]-.09 f[.6 s]];
  r0=energies[gap];
  (* Energy differences from a rationalized square root. Invert the
     turning point condition by a two-point secant iteration. *)
  excess[y_?NumericQ]:=weights.Total[(4(y^2-gap^2)/(energies[y]+r0))^2/r0];
  pressure[a_]:=Module[{h=excess[a],b,t,p,w,nodes=If[n==16384,64,128]},
    b=y/.FindRoot[excess[y]/h==1,{y,2 gap-a,2 gap-a+.0001},AccuracyGoal->14,PrecisionGoal->14];
    t=N[Pi (Range[nodes]-.5)/nodes];
    p=1-(excess/@((a+b+(a-b)Cos[t])/2))/h;
    w=Sin[t]/Sqrt[p];(2 p-1).w/Total[w]];
  twist=weights.((1-k^2/(3 eps^2))(.5/eps-(1-(4 gap^2+.36-eps^2)/(Times@@r0))/(2 Total[r0])))/gap^2;
  {n,mass,vac,kf,vec,gap,2 gap,eg,ztime,Sqrt[zspace/ztime],
    .6 gap Sqrt[2 zspace],gap Sqrt[2 zspace],alpha,-mass alpha^2/4,
    all,2.2404/(-vac)^.25,2.2404/(-all)^.25,4 gap,screen,combined,
    avg[screen]/4-avg[combined]-.09 avg[.6 gap Sqrt[2 zspace]],
    bound[8,25/4],bound[12,25/4],bound[16,25/4],bound[16,25/8],screened,x/.FindRoot[zero[x]==0,{x,.01,.02}],
    pressure[.95 gap],pressure[.5 gap],twist}];
data=verify/@{16384,65536};
If[!MatrixQ[data,NumericQ]||Dimensions[data]!={2,30},Exit[2]];
Export["build/values-wolfram.txt",data,"Table"];
(* Integrate the elementary stationary conditions by symbolic differentiation.
   This is a check of antiderivatives. No evolution equation is solved. *)
f=(p Sqrt[p^2+m^2](2 p^2+m^2)-m^4 ArcSinh[p/m])/8;
If[!TrueQ[FullSimplify[D[f,p]==p^2 Sqrt[p^2+m^2],m>0&&p>0]],Exit[3]];
If[!TrueQ[FullSimplify[D[ArcSinh[p/m]-p/Sqrt[m^2+p^2],p]==p^2/(p^2+m^2)^(3/2),m>0&&p>0]],Exit[4]];
Print["Vacuum and vector primitives verified"];
