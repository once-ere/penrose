(* Independent construction. First build the two-fermion exterior power of
   the eight component hopping matrix. Then take products with link shifts. *)
ClearAll["Global`*"];
id=IdentityMatrix;
pairs=Subsets[Range[8],{2}];ns=Length[pairs];
unit=SparseArray[id[ns]];pairsLeft=Count[#,k_/;k<=4]&/@pairs;
bg=DiagonalMatrix[pairsLeft-1];
sigma=KroneckerProduct[PauliMatrix[1],PauliMatrix[1]];
hop=ArrayFlatten[{{0,-I sigma},{ConstantArray[0,{4,4}],0}}];
(* Differentiate the antisymmetrized two-body transformation at identity. *)
lift[z_]:=With[{a=id[8]+eps z},Table[Coefficient[Det[a[[p,q]]],eps,1],{p,pairs},{q,pairs}]];
transfer=SparseArray[lift[hop]];
basisSigns={1,1,-1,-1,1,1,-1,-1};
onsite=DiagonalMatrix[Table[2Total[basisSigns[[p]]]+If[Ceiling[p[[1]]/4]==Ceiling[p[[2]]/4],
 Times@@basisSigns[[p]],0],{p,pairs}]];
build[limit_,fault_]:=Module[{dim=2limit+1,values,flux,up,link,one,kin,a,b,left,H,gauss,good},
 values=Range[-limit,limit];flux=SparseArray[DiagonalMatrix[values]];
 up=SparseArray[Band[{2,1}]->1,{dim,dim}];one=SparseArray[id[dim]];
 link=KroneckerProduct[transfer,up,If[fault,up,Transpose[up]]];
 a=KroneckerProduct[unit,flux,one]; b=KroneckerProduct[unit,one,flux];
 left=KroneckerProduct[SparseArray[bg],one,one];
 gauss={a-left,b+left,-a+left,-b-left};
 kin=(a.a+b.b)/2;
 H=link+ConjugateTranspose[link]+kin+KroneckerProduct[SparseArray[onsite],one,one];
 good=Flatten[Position[Normal[Total[Diagonal[#]^2&/@gauss]],0]];
 {Length[good],Table[Count[Flatten[Normal[gg.H-H.gg]],Except[0]],{gg,gauss}],Normal[H[[good,good]]]}];
{d,defects,proj}=build[2,False];bad=build[2,True][[2]];other=build[1,False][[3]];
traces=Table[Tr[MatrixPower[proj,j]],{j,4}];
Print[{d,defects,bad,traces}];
If[!TrueQ[d==28&&defects=={0,0,0,0}&&bad=={0,768,0,768}&&proj==other&&
 ConjugateTranspose[proj]==proj&&traces=={8,256,464,6528}],Exit[2]];
(* Retain the full polynomial in descending powers to compare both bases. *)
coefficients=Reverse[CoefficientList[CharacteristicPolynomial[proj,z],z]];
Export["results/link-wolfram.txt","DG09 sector 700 physical "<>ToString[d]<>" wrong-sign violations "<>
 StringRiffle[ToString/@bad," "]<>"\nDG10 physical traces "<>StringRiffle[ToString/@traces," "]<>
 " and equal projections for cutoffs 1 and 2\nDG11 characteristic polynomial coefficients "<>StringRiffle[ToString/@coefficients," "]<>"\n","Text"];
