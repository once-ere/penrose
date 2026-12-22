(* Build the four annihilation operators directly on occupation integers.
   This check uses bit counts rather than tensor products for the Fock basis. *)
ClearAll["Global`*"];
out={}; check[id_,expr_]:=If[AllTrue[Flatten[{expr}],TrueQ[Simplify[#]==0]&],AppendTo[out,id],Print["FAIL ",id];Exit[2]];
eye=IdentityMatrix; ad=ConjugateTranspose;
f=Table[Table[If[BitGet[col,j]==1&&row==col-2^j,
 (-1)^DigitCount[BitShiftRight[col,j+1],2,1],0],{row,0,15},{col,0,15}],{j,3,0,-1}];
par=DiagonalMatrix[Table[(-1)^DigitCount[col,2,1],{col,0,15}]];
ns=Table[ad[x].x,{x,f}]; num=Total[ns]; weights={1,1,-1,-1};
beta=DiagonalMatrix[weights];alpha=Table[KroneckerProduct[PauliMatrix[1],PauliMatrix[j]],{j,3}];
ga=Prepend[Table[beta.u,{u,alpha}],beta];eta=DiagonalMatrix[{1,-1,-1,-1}];
check["D1",Table[With[{x=f[[i]],y=f[[j]],a=ga[[i]],b=ga[[j]]},
{x.par+par.x,x.y+y.x,x.ad[y]+ad[y].x-KroneckerDelta[i,j]eye[16],a.b+b.a-2eta[[i,j]]eye[4]}],{i,4},{j,4}]];
(* Sum unordered distinct pairs with factor two. *)
contact=Sum[2weights[[i]]weights[[j]]ns[[i]].ns[[j]],{i,4},{j,i+1,4}];
density=weights.ns;
rest=m density+coupling contact/(2scale^3);
ham=rest+Sum[( {k1,k2,k3}.alpha )[[i,j]] ad[f[[i]]].f[[j]]/scale,{i,4},{j,4}];
check["D2",{contact-density.density+num,Union[Diagonal[contact]]-{-4,-2,0,2},
 ComplexExpand[ham-ad[ham]],ham.num-num.ham,ham.par-par.ham,rest[[13,13]]-2m-coupling/scale^3,
 rest[[11,11]]+coupling/scale^3,(rest/.m->0)-coupling contact/(2scale^3)}];
check["D3",Table[{D[ham,w],D[eye[4],w]},{w,Array[pot,12]}]];
check["D4",{Sum[ga[[j]].beta.ga[[j]],{j,2,4}]-3beta,
 D[coupling/scale^3,scale]+3coupling/scale^4}];
(* Verify the sign by differentiating an explicit one-parameter spin boost. *)
spin=Cosh[t/2]eye[4]+Sinh[t/2]alpha[[1]];
conn=ga[[3]].ga[[4]];ds=D[spin,t];inv=spin/.t->-t;
check["G1",Table[ds-(spin.conn.inv+sign ds.inv).spin+spin.conn-(1-sign)ds,{sign,{-1,1}}]];
check["G2",Table[Tr[ga[[i]].ga[[j]]]eta[[j,j]]-4KroneckerDelta[i,j],{i,4},{j,4}]];
(* Independent block and occupation checks for the extension. *)
change=KroneckerProduct[{{1,1},{-1,1}},IdentityMatrix[2]]/Sqrt[2];
chiral=Prepend[Table[KroneckerProduct[I PauliMatrix[2],PauliMatrix[i]],{i,3}],
 KroneckerProduct[PauliMatrix[1],IdentityMatrix[2]]];
check["D5",{Table[change.chiral[[i]].ad[change]-ga[[i]],{i,4}],
 Table[f[[i]].contact-contact.f[[i]]-2weights[[i]](density-weights[[i]]ns[[i]]).f[[i]],{i,4}],
 D[m b+coupling b^2/2,b]-m-coupling b}];
(* Use A^2 = K Q to avoid choosing a complex square-root branch. *)
vol=aa tt+kap dust tt^2/4;hub=-D[vol,tt]/(3vol);rho=dust/vol+aa^2/(kap vol^2);
press=aa^2/(kap vol^2);
check["D6",{9hub^2-kap rho,-D[rho,tt]+3hub(rho+press),D[hub,tt]-kap(rho+press)/6,
 Table[2(hub rr+sgn)/rr-2(hub+sgn/rr),{sgn,{-1,1}}],(hub/.{tt->1,kap->1,aa->1,dust->2})+4/9}];
Export["results/dark-wolfram.txt",StringJoin[(#<>" PASS\n")&/@out],"Text"];Print[out];
