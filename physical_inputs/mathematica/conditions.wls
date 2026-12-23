(* Independent derivations. This file reads no Python values or registers. *)
ClearAll["Global`*"];
require[expr_] := If[!TrueQ[expr], Print["Unverified expression ", expr];Exit[2]];
zero[expr_] := And@@(Together[#]===0&/@Flatten[{expr}]);

(* Enumerate the allowed powers before minimizing the radial potential. *)
weights={{2,-2},{3,0},{2,2}};
require[Select[Range[3],Mod[2#,6]==0&]=={3}];
require[{3,-4,3}.weights=={0,0}];
require[Select[Range[0,5],Mod[2#,6]==0&]=={0,3}];
pot=a r^2-2k r^3+l r^4;
require[zero[pot-r^2((l r-k)^2/l+a-k^2/l)]];
high=(3k+Sqrt[9k^2-8l a])/(4l);
require[FullSimplify[(D[pot,r]/.r->high)==0 && (D[pot,{r,2}]/.r->high)==2high Sqrt[9k^2-8l a], l>0&&k>0&&a<k^2/l]];
require[Table[Minimize[{pot/.{a->j,k->1,l->1},r>=0},r][[1]],{j,0,2}]=={-27/16,0,0}];
Print["PAIRFIELD Verified neutral cubic interaction, residual transformations, stationary point and minimum energies."];

(* Work with all tensor components instead of the longitudinal eigenvalue. *)
q={q1,q2,q3};s=q.q;matrix=Outer[Times,q,q];id=IdentityMatrix[3];
vec=(id-(1-g) matrix/(s+g b))/(s+b);scalar=matrix/(b(s+g b));
require[zero[vec+scalar-(id+matrix/b)/(s+b)]&&zero[D[vec+scalar,g]]];
require[zero[Tr[vec+scalar]-2/(s+b)-1/b]];
green=Exp[-m r]/(4Pi r);
require[zero[D[r^2 D[green,r],r]-m^2 r^2 green]&&Limit[-4Pi r^2 D[green,r],r->0]==1];
Print["LONGITUDINAL Verified cancellation of gauge dependence, local term and normalized Yukawa Green function."];

(* The denominator is strictly positive on the integration interval. *)
int=Integrate[1/(2x+e),{x,lo,w},Assumptions->e> -2lo&&w>lo>=0];
require[FullSimplify[Exp[2int]==(2w+e)/(2lo+e)&&D[int,e]<0,e> -2lo&&w>lo>=0]];
result=e/.First[Solve[(2w+e)==f(2lo+e),e]];
require[FullSimplify[2lo+result==2(w-lo)/(f-1)&&2lo+result>0,w>lo>=0&&f>1]];
require[zero[result-2(w-f lo)/(f-1)]&&zero[D[result,lo]+2f/(f-1)]];
require[(result/.{w->1,f->3,lo->1/4})==1/4&&(result/.{w->1,f->3,lo->1/3})==0];
require[Limit[result/.{lo->0,f->Exp[2/g]},g->0,Direction->"FromAbove"]==0];
Print["OCCUPATION Verified the integral over the assumed interval of unoccupied levels and the spectral condition below the continuum."];

(* Form the annihilation operators directly on the ordered occupation basis. *)
states=Tuples[{0,1},2];
lower[j_]:=Transpose[Table[If[state[[j]]==0,ConstantArray[0,4],
 (-1)^Total[Take[state,j-1]] UnitVector[4,First[FirstPosition[states,state-UnitVector[2,j]]]]],{state,states}]];
ops=lower/@{1,2};
Do[require[zero[ops[[j]].Transpose[ops[[k]]]+Transpose[ops[[k]]].ops[[j]]-KroneckerDelta[j,k] IdentityMatrix[4]]&&
 zero[ops[[j]].ops[[k]]+ops[[k]].ops[[j]]]],{j,2},{k,2}];
{up,dn}=Transpose[#].#&/@ops;num=up+dn;spin=up-dn;ordered=-2up.dn;
require[zero[spin.spin-num-ordered]];
res=Table[Tr[DiagonalMatrix[prob/2].op],{prob,{{0,1,1,0},{1,0,0,1}}},{op,{num,spin,spin.spin,ordered}}];
require[res=={{1,0,1,0},{1,0,0,-1}}];
Print["SPINSTATE Verified the fermion anticommutation relations, equal means of the specified spin component and different local quadratic expectations."];

(* Derive the choices of time and density units by coefficient matching. *)
rule=First[Solve[{h c==h^2/(2m),h c scale==grav m^2},{c,scale}]];
require[zero[{c-h/(2m),scale-2grav m^3/h^2}/.rule]];
require[Integrate[4Pi r^2/r^2,{r,0,1}]==4Pi&&Integrate[4Pi r^2/r^4,{r,1,Infinity}]==4Pi];
require[zero[{u^4/u^3-u,u^6/u^3-u^3,u^8 u/u^6-u^3,(j+k)^3-j^3-k^3-3j k(j+k)}]];
(* Minimize over scale at unit squared norm. *)
scaleEnergy = kinetic scale^2-attraction scale;
optimum = scale/.First[Solve[D[scaleEnergy,scale]==0,scale]];
require[FullSimplify[optimum>0&&D[scaleEnergy,{scale,2}]>0&&(scaleEnergy/.scale->optimum)<0,kinetic>0&&attraction>0]];
Print["HARTREE Verified the normalization, integrability, negative trial energy at unit squared norm and the cubic subadditivity identity."];

(* Derive the equation for time times the homogeneous field. *)
require[zero[D[y[t]/t,{t,2}]+2/t D[y[t]/t,t]+om^2 y[t]/t-(y''[t]+om^2 y[t])/t]];
field=amp Sin[om t+arg]/t;
require[zero[D[field,{t,2}]+2D[field,t]/t+om^2 field]];
rho=(D[field,t]^2+om^2 field^2)/2;pressure=rho-om^2 field^2;
require[zero[D[t^2 rho,t]+2t pressure]];
require[FullSimplify[2t^2 rho/(amp om)^2==1-Sin[2(om t+arg)]/(om t)+(Sin[om t+arg]/(om t))^2,amp>0&&om>0&&t>0]];
Print["DILUTION Verified the homogeneous scalar equation, pressure work and the oscillatory correction to comoving energy."];

(* Verify radial integral inversion and the regular initial conditions. *)
kernel=Integrate[y(1-y/x)y^j,{y,0,x},Assumptions->x>0&&j>0];
require[FullSimplify[D[x^2 D[kernel,x],x]==x^(2+j),x>0&&j>0]];
rr=6 Sqrt[t]/(1-t);
require[Limit[1/D[rr,t],t->0,Direction->"FromAbove"]==0];
require[zero[4Pi m length^3/(8Pi grav m^3 length^4/h^2)-h^2/(2grav m^2 length)]];
Print["REGULARITY Verified mass normalization, inversion of the radial Laplacian and the radial derivative at the origin."];
