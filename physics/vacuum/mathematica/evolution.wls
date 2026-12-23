(* Exact reduction and local real-time solutions. Use only the IDA method.
   x,y are signed scalar amplitudes and u,w are spatial connections along
   one direction. No temporal connection, phase gradient or charged matter. *)
ClearAll["Global`*"];
q={x,y,u,w};vel={a,b,c,d};h1=3u/2;h2=u+w;
potential=((x^2-1)^2+(y^2-1)^2)/4+((h1 x)^2+(h2 y)^2)/2;
force=-D[potential,{q}];
energy=vel.vel/2+potential;
If[Expand[D[energy,{q}].vel+D[energy,{vel}].(force-fr vel)+fr vel.vel]=!=0,Exit[2]];
If[!TrueQ[FullSimplify[D[Sqrt[2]Sech[t],{t,2}]-(x-x^3/.x->Sqrt[2]Sech[t])]==0],Exit[3]];
(* Include exact invariant subspaces. An initially zero amplitude with zero
   derivative cannot develop a classical seed by numerical convention. *)
cases={
 {"isolated",0,{1/4,1/3,1/5,-1/8},48},
 {"damped",1,{1/4,1/3,1/5,-1/8},48},
 {"seed",1,{1/10000,1/5000,0,0},48},
 {"opposite",1,{-3/2,1/2,-1/4,1/4},48},
 {"origin",1,{0,0,0,0},48},
 {"onlyPhi",1,{1/4,0,0,0},48},
 {"onlySigma",1,{0,1/3,0,0},48},
 {"exact",0,{Sqrt[2],1,0,0},6}};
vars=Join[q,vel,{lost}];
rhs=Join[vel,force-fr vel,{fr vel.vel}];
solve[ic_,gam_,end_,goal_]:=Module[{funs,eqs,ans},
 funs=Through[vars[t]];
 eqs=Join[Thread[D[funs,t]==(rhs/.fr->gam/.Thread[vars->funs])],
   Thread[Through[vars[0]]==Join[ic,ConstantArray[0,5]]]];
 ans=NDSolveValue[eqs,vars,{t,0,end},Method->{"EquationSimplification"->"Residual","TimeIntegration"->"IDA"},
     AccuracyGoal->goal,PrecisionGoal->goal,MaxSteps->150000];
 If[!MatchQ[ans,{__InterpolatingFunction}],Print["IDA failed"];Exit[4]];
 Table[Through[ans[N[i/40]]],{i,0,40end}]];
summaries={};
Do[
 {name,gam,ic,end}=entry;
 coarse=solve[ic,gam,end,11];fine=solve[ic,gam,end,12];
 gap=Max[Abs[coarse-fine]];
 energies=(Function[row,energy/.Thread[Join[q,vel]->Take[row,8]]]/@fine);
 err=Max[Abs[energies+fine[[All,9]]-First[energies]]];
 If[!TrueQ[err<10^-6&&gap<10^-4],Print["Tolerance ",name," ",err," ",gap];Exit[5]];
 AppendTo[summaries,{name,gam,end,err,gap}];
 rows=MapThread[Join[{#1},#2,{#3}]&,{N[Range[0,40end]/40],fine,energies}];
 Export["results/"<>name<>".csv",Prepend[rows,{"t","x","y","u","w","dx","dy","du","dw","loss","energy"}],"CSV"];
 Print[name,"  ",err,"  ",gap,"  ",Last[energies]],
 {entry,cases}];
Export["results/precision.csv",Prepend[summaries,{"case","gamma","end","balance","refinement"}],"CSV"];
Print["VD04 VD05 local IDA complete"];
