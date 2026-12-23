(* Independent formulation in log specific enthalpy and enclosed mass.
   Integrate to the first zero of enthalpy, then locate the 99% mass radius. *)
require[p_]:=If[!TrueQ[p],Print["Stellar comparison failed"];Exit[2]];
star[c_,goal_]:=Module[{a=c(1+c)/3,d=0.0002,h,m,x,z,eq,sol,r,t,u},
 z=(Exp[h[x]]-1)/2;
 eq={h'[x]==-(m[x]+x^3 z^2)/(x(x-2m[x])),m'[x]==x^2(Exp[2 h[x]]-1)/4,
     m[d]==a d^3,h[d]==Log[1+2c]-(a+c^2)d^2/2,
     WhenEvent[h[x]==0,"StopIntegration"]};
 sol=NDSolveValue[eq,{h,m},{x,d,6},
      Method->{"EquationSimplification"->"Residual","TimeIntegration"->"IDA"},
      MaxSteps->100000,AccuracyGoal->goal,PrecisionGoal->goal];
 require[MatchQ[sol,{__InterpolatingFunction}]];
 r=sol[[1]]["Domain"][[1,2]];t=sol[[2]][r];
 require[Abs[sol[[1]][r]]<10^-8&&2 t<r<6&&t>0];
 u=x/.FindRoot[sol[[2]][x]==.99t,{x,.8r,r},Method->"Brent"];
 {c,goal,r,t,u,2 t/r}];
data=Flatten[Table[star[c,goal],{goal,{10,12}},{c,{.05,.1,.2,.30,.315,.317,.318,.319,.32,.33,.5,1.}}],1];
Export["build/star-ida.txt",data,"Table"];
Print["STAR Integrated twenty-four fluid equilibria in enthalpy variables using IDA."];
