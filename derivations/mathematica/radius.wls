(* Independent shooting in unscaled fields with a fifth mass variable.
   Compare Dirichlet outer boundaries at five different radii. *)
ClearAll[u,v,r,p,q,f,t,lo,hi,initial,sol];
SetDirectory[DirectoryName[DirectoryName[$InputFileName]]];
run[x_?NumericQ,end_]:=Module[{eps=10^-4,eq,answer},
  eq={u'[t]==p[t], p'[t]==u[t] v[t]-2 p[t]/t,
      v'[t]==q[t], q'[t]==u[t]^2-2 q[t]/t, f'[t]==t^2 u[t]^2,
      u[eps]==1+x eps^2/6, v[eps]==x+eps^2/6, p[eps]==x eps/3,
      q[eps]==eps/3, f[eps]==eps^3/3};
  answer=NDSolveValue[eq,{u,v,f},{t,eps,end},
    Method->{"EquationSimplification"->"Residual","TimeIntegration"->"IDA"},
    AccuracyGoal->12, PrecisionGoal->12, MaxSteps->150000];
  If[!MatchQ[answer,{__InterpolatingFunction}],Exit[2]];
  answer];
rows=Table[
  {lo,hi}=If[end<=14,{-.91870,-.91857},{-.91857981,-.91857973}];
  If[run[lo,end][[1]][end]>=0||run[hi,end][[1]][end]<=0,Exit[3]];
  Do[initial=(lo+hi)/2;
     If[run[initial,end][[1]][end]>0,hi=initial,lo=initial],{38}];
  initial=(lo+hi)/2;sol=run[initial,end];mass=sol[[3]][end];
  If[Min[sol[[1]]/@N[Range[1,999] end/1000]]<=0,Exit[4]];
  rr=r/.FindRoot[sol[[3]][r]==.99 mass,{r,5.,6.}];
  {end,initial,end sol[[1]][end],mass,rr,mass rr/2},
  {end,{10,12,14,16,18}}];
Export["build/radiusida.txt",rows,"Table"];Print[rows];
