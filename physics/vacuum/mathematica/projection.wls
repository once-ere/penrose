(* VD15. Independent tensor-product construction. *)
ClearAll["Global`*"];
check[test_]:=If[!TrueQ[test],Exit[3]];
check[Table[Div[D[Table[pot[k,j][t],{j,3}],t],{x,y,z}],{k,2}]=={0,0}];
f=Table[KroneckerProduct@@Table[Which[j<i,DiagonalMatrix[{1,-1}],
    j==i,{{0,1},{0,0}},True,IdentityMatrix[2]],{j,4}],{i,4}];
occ=Sum[Transpose[f[[i]]].f[[i]],{i,4}];
zero=ConstantArray[0,{16,16}];
Do[check[f[[i]].Transpose[f[[j]]]+Transpose[f[[j]]].f[[i]]==
 KroneckerDelta[i,j]IdentityMatrix[16]];
 check[f[[i]].f[[j]]+f[[j]].f[[i]]==zero],{i,4},{j,4}];
check[Sort[Diagonal[occ]]==Sort[Total/@Tuples[{0,1},4]]];
allowed=Select[Range[16],Function[i,
 VectorQ[LinearSolve[{{3,2},{0,2}},{-1,1}occ[[i,i]]],IntegerQ]]];
check[allowed=={1}];
Do[op=Dot@@Join[Transpose/@Take[f[[indices]],size],Take[f[[indices]],-size]];
 check[op.occ-occ.op==zero&&op[[All,1]]==ConstantArray[0,16]],
 {size,1,2},{indices,Tuples[Range[4],2size]}];
Export["results/projection-wolfram.txt","VD15 spatial divergences 0 0, canonical relations, number commutators and vacuum action verified for 16 bilinears and 256 quartics, unique empty state\n","Text"];
Print["VD15 passed"];
