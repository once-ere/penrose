(* AC06. Exact complex character sums in each residue class and all
   (positive and negative) integer charges using the quotient remainder. *)
z=Exp[I Pi/3];
sums=Table[FullSimplify[Total[Table[z^(h k),{h,0,5}]]],{k,0,5}];
If[sums=!={6,0,0,0,0,0},Print[sums];Exit[1]];
If[!TrueQ[FullSimplify[z^(6m)==1,Element[m,Integers]]],Exit[2]];
If[!TrueQ[FullSimplify[ComplexExpand[Re[z]]==1/2&&ComplexExpand[Im[z]]==Sqrt[3]/2]],Exit[3]];
Print["AC06  Sum of characters in residue classes 0 through 5 = ",sums];
