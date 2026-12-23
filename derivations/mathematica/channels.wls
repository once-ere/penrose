(* Independent symbolic calculation. All integrals here are static. *)
require[test_]:=If[!TrueQ[test],Print["Failed equality ",test];Exit[2]];
pa=PauliMatrix/@Range[3];kp=KroneckerProduct;id=IdentityMatrix;
op=Total[kp[#,#]&/@pa]/4;
require[Sort[Eigenvalues[op]]=={-3/4,1/4,1/4,1/4}];
even={0,1,1,0}/Sqrt[2];
require[(even.kp[#,#].even/4&/@pa)=={1/4,1/4,-1/4}];
require[{1,2}/(2(1/4-(3/10)^2))=={25/8,25/4}];
Print["TRIPLET eigenvalues -3/4 once and 1/4 three times, conditional repulsion ratios 25/8 and 25/4"];

(* Count phase images for the representation on the doublet. *)
central=Select[Tuples[{{1,-1,I,-I},{1,-1},{1,-1,I,-I}}],(Times@@#)==1&];
require[Length[central]==8];
require[Length[Select[central,#[[1]]^2==1&&#[[3]]==1&]]==2];
Do[
  labs=If[pair,Select[Tuples[{{1,-1},{1,-1},{1,-1,I,-I}}],#[[3]]^2==#[[1]] #[[2]]&],Tuples[{{1,-1},{1,-1},{1}}]];
  orbit[y_]:=Union[({y[[1]],y[[2]] #[[1]]^2,If[pair,y[[3]] #[[3]],1]}&/@central)];
  classes=Union[orbit/@labs];
  require[Length[classes]==2&&(Union@@classes)==Sort[labs]&&Length[labs]==If[pair,8,4]],
  {pair,{False,True}}];
dirac=Prepend[kp[I pa[[2]],#]&/@pa,kp[pa[[3]],id[2]]];
chi=I Apply[Dot,dirac];cc=I dirac[[3]].dirac[[1]];
q=kp[chi,pa[[3]]];b=kp[cc.chi,-pa[[1]]];gen=kp[id[4],I pa[[3]]/2];
require[gen.q==q.gen&&Transpose[gen].b+b.gen==ConstantArray[0,{8,8}]];
flip=-kp[dirac[[1]],pa[[1]]];
require[flip.flip==id[8]&&flip.q==q.flip&&Transpose[flip].b.flip==b];
Print["COMPONENTS The kernel has eight central elements. Two lie in the identity component of the second stabilizer. Each stabilizer has two connected components in its image. The first variations of both tensors under the third hidden isospin generator vanish."];

(* Differentiate the primitives with arbitrary positive gap and
   integrate independently at the rational benchmark gap. *)
en=Sqrt[t^2+d^2];y=t/en;
require[FullSimplify[D[y,t]==d^2/en^3,d>0&&Element[t,Reals]]];
require[FullSimplify[D[y-y^3/3,t]==d^4/en^5,d>0&&Element[t,Reals]]];
gap=9/40;dens=500/Pi^2;speed=4/5;
moments=Table[Integrate[(t^2+gap^2)^(-p/2),{t,0,1}],{p,{3,5}}];
coeff={dens gap^2 moments[[1]]/2,dens speed^2 gap^4 moments[[2]]/4};
masses=Outer[Times,Sqrt[coeff],{1/50,1/50,0,3/100}];
require[FullSimplify[coeff Pi^2=={10000/41,3200/41(1-1600/5043)}]];
require[masses[[All,3]]=={0,0}];
Print["SHELLMASS temporal then spatial contributions ",N[masses]];
(* Subtract the pair bubble from the gap equation and exclude every
   real zero below the pair threshold. *)
require[FullSimplify[1/en-4 t^2/(en(4en^2-w^2))==(4d^2-w^2)/(en(4en^2-w^2)),d>0&&Element[{t,w},Reals]&&-2d<w<2d]];
require[Reduce[d>0&&-2d<w<2d&&(4d^2-w^2<=0||4(t^2+d^2)-w^2<=0),{w,d,t},Reals]===False];
Print["THRESHOLD positive integrand for every real frequency of magnitude less than twice the gap"];

(* Normalize a spherical exponential and integrate the Yukawa term. *)
require[Integrate[4 r^2 Exp[-2r],{r,0,Infinity}]==1];
require[FullSimplify[Integrate[8 r Exp[-(2+s)r],{r,0,Infinity},Assumptions->s>=0]==8/(2+s)^2,s>=0]];
alpha=1/(40000 Pi);unit=15 alpha^2/4;
ranges=2 masses[[1,{1,4}]]/(15 alpha);
require[Min[ranges]>1000&&34/1002^2<34/10^6];
corr=8 {2,9/4}.((2+ranges)^(-2));
require[0<corr<34/1002^2];
require[FullSimplify[2Exp[-s r]-Exp[-s r]+9Exp[-z r]/4>0,s>0&&z>0&&r>0]];
(* Expanding the square of the radial derivative plus the function
   changes the integrand by the derivative of r^2 times its square. *)
require[Expand[r^2 (fun'[r]+fun[r])^2 - D[r^2 fun[r]^2,r] -
  (r^2 fun'[r]^2+(r^2-2r)fun[r]^2)]===0];
Print["BOUND Coulomb energy unit, dimensionless decay rates and fractional trial correction ",N[{unit,ranges,corr}]];
Export["build/reference.txt",List/@N[Flatten[{masses,unit,ranges,corr}]],"Table"];
