(* Direct character and propagator calculation with exact matrices.
   The adjugate is evaluated using the inverse times the determinant. *)
ClearAll["Global`*"];
charges={{3,0},{2,2}};
mat=Transpose[charges].charges;
adj=Det[mat] Inverse[mat];
gauge[a_Integer,b_Integer,j_Integer,k_Integer]:=Module[
 {q={a,b},angles={j,k},r,ph},
 r=Mod[q.{2,1},6]; ph=Mod[charges.angles,6];
 {r,Mod[-r,6],6/GCD[r,6],Mod[q.angles,6],First[ph],Last[ph],
  Boole[ph=={0,0}],q.q,q.adj.q,Det[mat]}];
rows=Table[Join[u,gauge@@u],{u,Tuples[{Range[-3,3],Range[-3,3],Range[0,5],Range[0,5]}]}];
Export["results/characters-wolfram.csv",StringJoin[(StringRiffle[ToString/@#,","]<>"\n")&/@rows],"Text"];
Print["Character rows ",Length[rows]];
