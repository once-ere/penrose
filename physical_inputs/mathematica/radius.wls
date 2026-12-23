(* Audit the four supplied integer polynomials by substitution, with no
   dependence on the coefficient construction or the Python verdict. *)
require[p_]:=If[!TrueQ[p],Print["Rejected radius certificate at ",$Line];Exit[3]];
data=Transpose[Import["build/rational.txt","Table"]];
require[Dimensions[data]=={4,611}&&MatrixQ[data,IntegerQ]];
scale=10^65;
require[data[[All,1]]==scale {1,-918579774/10^9,1,-918579770/10^9}];
(* Differentiate the change of independent variable before any substitution. *)
rr=6 Sqrt[t]/(1-t);
radial[f_]:=D[rr^2 D[f,t]/D[rr,t],t]/(rr^2 D[rr,t]);
lap[f_]:=2(1-t)^4(2t(1+t)D[f,{t,2}]+(3+t)D[f,t]);
require[FullSimplify[36(1+t)^3 radial[y[t]]==lap[y[t]],0<t<1]];
poly[coef_]:=FromDigits[Reverse[coef],t];
(* Bound a polynomial by its absolute majorant, evaluated exactly. *)
major[c_,q_]:=FromDigits[Reverse[Abs[c]],q];
bound[u_,v_,w_]:=Module[{defect},
 defect=CoefficientList[Expand[scale lap[u]-36 (1+t)^3 v w],t];
 require[major[defect,69/100]<36scale^2/10^38]];
(* Direct evaluation on a mesh, no floor arithmetic. *)
Do[deriv=Range[610] Rest[coeff];
   require[major[deriv,69/100]<150scale&&major[deriv,36/100]<18scale];
   samples=Table[FromDigits[Reverse[coeff],j/1000],{j,0,690}];
   require[Max[Abs[samples]]<11scale/10];
   If[First[coeff]==scale,require[Min[Take[samples,361]]>scale/25]],{coeff,data}];
probe[z_,u_,v_]:=Together[({rr,rr u,u+rr D[u,t]/D[rr,t],v,rr^2 D[v,t]/D[rr,t]}/.
   t->z^2)];
verify[n_]:=Module[{u=poly[data[[2n+1]]],v=poly[data[[2n+2]]],p,g=10^-12},
 bound[u,u,v];bound[v,u,u];
 p=probe[#,u/scale,v/scale]&/@{3/5,605466/10^6,605472/10^6,4/5,83/100};
 require[p[[1,4]]>1/3+g&&p[[5,1]]<17&&p[[4,4]]>7/10+g&&g<p[[4,2]]<6/10000-g];
 require[3468255/10^6+g<p[[4,5]]<34682565/10^7-g];
 require[If[n==0,p[[5,2]]< -g,Min[p[[5,2;;3]]]>g]];
 require[p[[2,5]]+g<99/100*3468255/10^6&&p[[3,5]]-g>99/100*3468257/10^6];
 require[p[[2,1]]*3468255/(2*10^6)>99457/10000&&p[[3,1]]*3468257/(2*10^6)<99460/10000];
 p];
require[3^34<10^18&&34682565/10^7+(6/10000)^2/(8/5)<3468257/10^6];
out=Join[verify[0],verify[1]];
Export["build/probes-wolfram.txt",N[out],"Table"];
Print["RADIUS Independent rational substitution verified the residual, central bounds, crossing signs, tail inequality and endpoints."];
