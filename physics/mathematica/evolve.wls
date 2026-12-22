(* Solve in logarithmic volume time, using only IDA. The algebraic
   variables monitor the volume and the distance to the caustic. *)
ClearAll["Global`*"];
method={"EquationSimplification"->"Residual","TimeIntegration"->"IDA"};
integrate[goal_]:=Module[{eqs,y,v,wall,ic,sol,focus},
 y={a[s],b[s],c[s]}; v={p[s],q[s],r[s]};
 wall[{x_,y_,z_}]:=((Exp[2y]-Exp[2z])^2-Exp[4x])/2;
 (* Initial logarithms zero. The pairwise velocity sum is -3/4. *)
 ic=Thread[({a[0],b[0],c[0],p[0],q[0],r[0]}=={0,0,0,-1,-1/2,5/6})];
 eqs=Join[Thread[D[y,s]==v],Thread[D[v,s]==Table[wall[RotateLeft[y,i]],{i,0,2}]],
   {volume[s]==Exp[Total[y]]},ic];
 sol=NDSolveValue[eqs,{a,b,c,p,q,r,volume},{s,0,16},Method->method,
   AccuracyGoal->goal,PrecisionGoal->goal,MaxSteps->100000];
 focus=NDSolveValue[{theta'[s]==-theta[s]^2/2,theta[0]==-1,
    remaining[s] theta[s]==-2},{theta,remaining},{s,0,199/100},Method->method,
    AccuracyGoal->goal,PrecisionGoal->goal,MaxSteps->100000];
 If[!MatchQ[Join[sol,focus],{__InterpolatingFunction}],Print["Solver failed"];Exit[2]];
 {sol,focus}];
coarse=integrate[9];fine=integrate[11];
sample[sol_,end_,n_]:=Table[Prepend[Through[sol[N[j end/n]]],N[j end/n]],{j,0,n}];
rows=sample[fine[[1]],16,800]; rays=sample[fine[[2]],199/100,398];
(* Recompute the Hamiltonian constraint on the output, never impose it as
   a replacement for an evolution equation. *)
constraint[{s_,a_,b_,c_,p_,q_,r_,v_}]:=With[{x=Exp[2a],y=Exp[2b],z=Exp[2c]},
 4(p q+q r+r p)-x^2-y^2-z^2+2(x y+y z+z x)];
errors={Max[Abs[constraint/@rows]],Max[Abs[rows-sample[coarse[[1]],16,800]]],
 Max[Abs[rays[[All,2]](2-rays[[All,1]])+2]],Max[Abs[rays-sample[coarse[[2]],199/100,398]]]};
Print["Constraint, refinement, focusing residual and refinement ",errors];
Print["Final data ",Last[rows]," ",Last[rays]];
If[!TrueQ[And@@Thread[errors<{10^-6,10^-4,10^-5,10^-2}]],Exit[1]];
Export["results/volume.csv",Prepend[rows,{"s","a","b","c","p","q","r","volume"}],"CSV"];
Export["results/focus.csv",Prepend[rays,{"lambda","theta","remaining"}],"CSV"];
Export["results/refinement.json",<|"solver"->"IDA","errors"->errors,"goals"->{9,11}|>,"RawJSON"];
(* Symbolic checks of the analytic examples and conservation law. *)
kas={-u,1+u,u(1+u)}/(u^2+u+1);
next[u_]:=Which[u==1,EndOfFile,u>=2,u-1,True,1/(u-1)];
If[NestList[next,7/2,5]=!={7/2,5/2,3/2,2,1,EndOfFile},Exit[3]];
epoch=NestList[next,3141592653589793/10^15,31];
Export["results/parameters.txt",StringJoin[(ToString[#,InputForm]<>"\n")&/@epoch],"Text"];
ham=4(p q+q r+r p)-x^2-y^2-z^2+2(x y+y z+z x);
flow={2x p,2y q,2z r,((y-z)^2-x^2)/2,((z-x)^2-y^2)/2,((x-y)^2-z^2)/2};
ans=-2/(2-s);
exact={Total[kas]-1,kas.kas-1,2(kas[[1]]-kas[[2]]-kas[[3]])-4kas[[1]]+2,
 (-16 Apply[Times,kas]/.u->2)-576/343,2-(1+w)-(1-w),D[ham,{{x,y,z,p,q,r}}].flow,D[ans,s]+ans^2/2};
If[!AllTrue[exact,Together[#]===0&],Print[exact];Exit[3]];
Print["B1 B2 B3 S2 analytic controls passed"];
