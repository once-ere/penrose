(* Signed one-based storage for octonion unit products. *)
SetDirectory[DirectoryName[DirectoryName[$InputFileName]]];
origin={{1,2,3},{1,4,5},{2,4,6},{3,4,7},{1,7,6},{2,5,7},{3,6,5}};
later={{1,2,4},{2,3,5},{3,4,6},{4,5,7},{5,6,1},{6,7,2},{7,1,3}};
images={1,2,3,5,4,7,-8,6};
check[test_]:=If[!TrueQ[test],Print["Failed exact comparison"];Exit[1]];
mult[x_,y_,list_]:=Module[{a=Abs[x]-1,b=Abs[y]-1,s=Sign[x y],triples,t},
 If[a b==0,Return[s (1+a+b)]];
 If[a==b,Return[-s]];
 triples=Flatten[Table[RotateLeft[row,k],{row,list},{k,0,2}],1];
 t=SelectFirst[triples,Take[#,2]=={a,b}&,None];
 If[t===None,-s (1+Last[SelectFirst[triples,Take[#,2]=={b,a}&]]),s (1+Last[t])]];
verify[left_,right_]:=Module[{raw,image,result},
 raw=mult[1+left,1+right,later];
 image=Sign[raw] images[[Abs[raw]]];
 result=mult[images[[1+left]],images[[1+right]],origin];
 check[image==result];{left,right,raw,image,result}];
data=Flatten[Table[verify[left,right],{left,0,7},{right,0,7}],1];
emit[path_,rows_]:=Export[path,StringJoin[Map[StringRiffle[ToString /@ #," "]<>"\n" &,rows]],"Text"];
emit["results/mathematica.txt",data];

(* Independent matrix construction. No arithmetic program or Python output is
   read in this part. In particular u is a symbolic positive boost parameter. *)
id=IdentityMatrix[2]; z=0 id;
p=Table[PauliMatrix[k],{k,1,3}];
block[a_,b_]:=ArrayFlatten[{{a,z},{z,b}}];
d0=ArrayFlatten[{{z,id},{id,z}}];
g=Prepend[ArrayFlatten[{{z,#},{-#,z}}]& /@ p,d0];
ch=I Apply[Dot,g];
check[ch==DiagonalMatrix[{-1,-1,1,1}]];
r=DiagonalMatrix[{u,1/u}];
spin=block[Inverse[r],r]; swapped=Inverse[spin];
boost={{(u^2+u^-2)/2,0,0,(u^2-u^-2)/2},{0,1,0,0},{0,0,1,0},
       {(u^2-u^-2)/2,0,0,(u^2+u^-2)/2}};
Do[check[Simplify[Inverse[spin].g[[k]].spin==boost[[k]].g,u>0]],{k,4}];
check[Simplify[(spin.d0.swapped)[[1,3]]==1/u^2,u>0]];

check[((spin.d0.swapped)[[1,3]]/.u->2)==1/4];
(* Derive the skew blocks from Levi-Civita symbols and Kronecker deltas. *)
tt[h_]:=Table[-Signature[{h,a,b,4}]+KroneckerDelta[h,a] KroneckerDelta[b,4]-
 KroneckerDelta[a,4] KroneckerDelta[b,h],{a,4},{b,4}];
check[MatrixPower[tt[2].tt[1],2]==-IdentityMatrix[4]];
pr=I g[[3]].d0.ch;
check[pr==-KroneckerProduct[id,I p[[2]]]];
Do[q=KroneckerProduct[pr,I p[[2]].s];
 check[Transpose[q]==If[s==id,q,-q]],{s,Prepend[p,id]}];
check[Table[Tr[g[[i]].g[[j]]],{i,4},{j,4}]==4 DiagonalMatrix[{1,-1,-1,-1}]];
(* Independent exact signs, with derivative of an arbitrary invertible two by two matrix. *)
mat={{a,b},{c,d}}; change={{v,w},{x,y}}; conn={{m,n},{k,l}};
Do[after=(mat.conn-sign branch change).Inverse[mat];
 check[Simplify[change+sign (after.mat-mat.conn)==(1-branch) change,Det[mat]!=0]],
 {sign,{-1,1}},{branch,{-1,1}}];
check[Expand[MatrixPower[{{offset,2 delta},{2 delta,-offset}},2]]==
 (offset^2+4 delta^2) id];
metric=DiagonalMatrix[{1,-1,-1,-1}];
check[metric.(rho metric)==rho IdentityMatrix[4]];
check[metric.(-rho metric)==-rho IdentityMatrix[4]];
fixed=Select[Tuples[Range[0,5],2],Mod[{{3,0},{2,2}}.#,6]=={0,0}&];
check[Sort[fixed]==Sort[Table[Mod[{2 h,h},6],{h,0,5}]]];
check[Select[fixed,Mod[{2,-2}.#,6]==0&]=={{0,0},{0,3}}];
(* Retain the condition on the auxiliary variable before comparing the channels. *)
check[FullSimplify[gain op^2-(-aux^2/(4 gain)-aux op)==
 (aux+2 gain op)^2/(4 gain),gain!=0]];
Export["results/independent.txt","Wolfram Language exact checks passed\nWEYL positive diagonal boost family and reversed witness\nCIRCLE PAIR TRACE explicit matrix identities\nCONNECTION symbolic residual for both signs\nSPECTRUM VACUUM symbolic polynomials\nSTABILIZER all 36 grid points\nAUXILIARY complete square for nonzero coupling\n","Text"];
(* Finally execute the shared rational test cases, with a different arity for verify. *)
Get["../../checks/mathematica/verify.wls"];
