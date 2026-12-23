(* A second boundary prescription. Use IDA and match logarithmic
   derivatives at x=3. The regular wave amplitude is integrated outward.
   An independent decaying tail is integrated inward in reverse radius. *)
SetDirectory[DirectoryName[DirectoryName[$InputFileName]]];
mass=m/.FindRoot[Sqrt[1+m^2]-m^2 ArcSinh[1/m]==5/6,{m,.3,.4}];
alpha=.04/Pi;
vec=mass Sqrt[(ArcSinh[1/mass]-1/Sqrt[1+mass^2])/(2 Pi^2)];
lambda=2 vec/(mass alpha);
mismatch[en_?NumericQ,b_,rad_]:=Module[
 {eps=10^-5,a=b-1,c,sol,u,v,t,k=Sqrt[-en],s=3.,end},
 c=(2 a^2-2 b lambda-en)/6;
 end=rad-s;
 sol=NDSolveValue[{u''[t]==(2 (b Exp[-lambda t]-1)/t-en)u[t]-2 u'[t]/t,
   u[eps]==1+a eps+c eps^2,u'[eps]==a+2 c eps},
   u,{t,eps,s},Method->{"EquationSimplification"->"Residual","TimeIntegration"->"IDA"},
   AccuracyGoal->11,PrecisionGoal->11,MaxSteps->100000];
 If[Head[sol]=!=InterpolatingFunction,Exit[2]];
 (* v is the reduced radial function at x=rad-t. Take the first two
    terms of the large-radius logarithmic derivative of its decaying solution. *)
 tail=NDSolveValue[{v''[t]==(2 (b Exp[-lambda (rad-t)]-1)/(rad-t)-en)v[t],
   v[0]==1,v'[0]==k-1/(k rad)},v,{t,0,end},
   Method->{"EquationSimplification"->"Residual","TimeIntegration"->"IDA"},
   AccuracyGoal->11,PrecisionGoal->11,MaxSteps->100000];
 If[Head[tail]=!=InterpolatingFunction,Exit[3]];
 sol'[s]/sol[s]+1/s+tail'[end]/tail[end]];
data=Flatten[Table[
  root=e/.FindRoot[mismatch[e,b,rad]==0,{e,-.999,-.96},AccuracyGoal->10,PrecisionGoal->10];
  {b,rad,root,root mass alpha^2/4,mismatch[root,b,rad]},
  {b,{0.,3.125,6.25}},{rad,{8.,10.,12.,14.}}],1];
If[Dimensions[data]!={12,5}||!MatrixQ[data,NumericQ]||Max[Abs[data[[All,5]]]]>10^-7,Exit[4]];
Export["build/bindida.txt",data,"Table"];Print["BINDING matched twelve radial calculations"];
