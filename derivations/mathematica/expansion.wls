(* Use an evolving expansion rate, scale factor, and comoving momentum.
   No Rust input is read. The force comes from the inverse energy sum.
   Two midpoint rules cancel the leading quadrature error. *)
SetDirectory[DirectoryName[DirectoryName[$InputFileName]]];
require[ok_]:=If[!TrueQ[ok],Exit[2]];
Clear[df,ff,ll,z0,dd,x0,g,eta];
require[Expand[D[-g ff^2+ll ff^4,ff]/2+g ff-2ll ff^3]===0];
require[Simplify[D[-4 dd/Sqrt[eta^2+4dd^2],dd]==-4eta^2/(eta^2+4dd^2)^(3/2),dd>0&&Element[eta,Reals]]];
require[Expand[1+g (-4 sum+16 dd^2 z0)-16g dd^2 z0/.sum->1/(4g)]===0];
require[Simplify[2(-dd/g)^3/(16g dd^2 z0)<0,dd>0&&g>0&&z0>0]];
(* Differentiate the contribution of one mode to the potential. Its
   reference energy is constant when the amplitude ratio varies. *)
modeEnergy = Sqrt[eta^2+4 dd^2 ratio^2];
modeReference = Sqrt[eta^2+4 dd^2];
modePotential = (modeEnergy-modeReference)^2/(16 z0 dd^4 modeReference);
require[Together[D[modePotential,ratio]/2 -
   ratio (1/modeReference-1/modeEnergy)/(4 z0 dd^2)]===0];
(* Consistency of conservation with Friedmann evolution and pressure work. *)
require[Expand[2vel(-3hh vel-slope)+2slope vel+6hh vel^2]===0];
require[Expand[-6hh vel^2+3hh(vel^2+pot)+3hh(vel^2-pot)]===0];
Print["EXPANSION stationary derivative, V'(x)/2 for each mode and pressure work identities verified"];
mass=m/.FindRoot[Sqrt[1+m^2]-m^2 ArcSinh[1/m]==5/6,{m,.32,.41}];
coupling=3.155906;
mid[n_]:=N[(Range[n]-.5)/n];
records={};
verify[n_Integer]:=Module[{k,w,b,en,dens,root,d0,e0,zt,pot,force,gravity,solution,run,force0},
  k=Join[mid[n],mid[n/2]];
  w=k^2 Join[ConstantArray[4.,n],ConstantArray[-2.,n/2]]/(6 Pi^2 n);
  b=Join[(Sqrt[k^2+mass^2]-.6)^2,(Sqrt[k^2+mass^2]+.6)^2];
  w=Join[w,w];
  en[d_?NumericQ]:=Sqrt[b+4 d^2];
  dens[d_?NumericQ]:=-4d w.(1/en[d]);
  root[l_]:=d/.FindRoot[d+coupling dens[d]-2l dens[d]^3==0,{d,.06,.071},AccuracyGoal->14,PrecisionGoal->14];
  d0=root[0];e0=en[d0];zt=w.(e0^(-3));
  pot[x_?NumericQ]:=w.((en[d0 x]-e0)^2/e0)/(16zt d0^4);
  force[x_?NumericQ]:=x (1/coupling-4 w.(1/en[d0 x]))/(16zt d0^2);
  gravity=.02/Sqrt[pot[.5]];
  run[x0_]:=Module[{u0=pot[x0],eq,res,at},
    eq={x'[t]==y[t]/a[t]^3,y'[t]==-a[t]^3 force[x[t]],
       a'[t]==h[t] a[t],h'[t]==-3 gravity^2 y[t]^2/a[t]^6,
       x[0]==x0,y[0]==0,a[0]==1,h[0]==gravity Sqrt[u0]};
    res=NDSolveValue[eq,{x,y,a,h},{t,0,12 Pi},
      Method->{"EquationSimplification"->"Residual","TimeIntegration"->"IDA"},
      AccuracyGoal->12,PrecisionGoal->11,MaxSteps->150000];
    require[MatchQ[res,{__InterpolatingFunction}]];
    at[t_]:=Module[{amp,com,scale,rate,v,r},
        {amp,com,scale,rate}=Through[res[t]];
        v=com/scale^3;r=(v^2+pot[amp])/u0;
        {n,x0,t,amp,v,scale,r,r scale^3,(rate/gravity)^2/u0-r}];
    Table[at[N[j Pi/40]],{j,0,480}]];
  records=Join[records,run[.5],run[.95]];
  {n,pot[.5],force[.5],pot[.95],force[.95],d0,root[1],root[10]}];
stat=verify/@{256,512};
Export["build/expand-wolfram.txt",stat,"Table"];
Export["build/expand-ida.txt",records,"Table"];
Print[stat];Print[Last[records]];
