(* AC01 through AC04. Direct angle enumeration and exact polynomial values. *)
aMat={{3,0},{2,2}};
angles=Select[Tuples[Range[0,5],2],Mod[aMat.#,6]=={0,0}&];
If[Sort[angles]=!=Sort[Table[Mod[h {2,1},6],{h,0,5}]],Exit[1]];
sector[a_,b_]:=Mod[{a,b}.{2,1},6];
order[k_]:=Length[Select[angles,Mod[k {1,-1}.#,6]==0&]];
energy[i_,j_,k_]:=With[{r=i/8,s=j/8},512 ((r-1)^2+(s-1)^2+k (r^2 s+r s^2))];
out=OpenWrite["build/wolfram.csv"];
emit[x_]:=WriteString[out,StringRiffle[ToString/@x,","],"\n"];
Do[With[{rem=sector[a,b]},emit[{"Q",a,b,rem,order[rem]}]],{a,-6,6},{b,-6,6}];
Do[emit[{"V",k,i,j,energy[i,j,k]}],{k,{0,4}},{i,0,16},{j,0,16}];
Close[out];
(* AC05. Real-domain certificate, independent of the finite grid. *)
v=(r-1)^2+(s-1)^2+4r s(r+s);
test={
  Det[aMat]==6,
  {-1,1}.aMat+2{1,-1}=={1,0},
  {-1,1}.aMat+{1,-1}=={0,1},
  Expand[v-1-(r+s-1)^2-(4(r+s)-2)r s]===0,
  Resolve[ForAll[{r,s},Implies[r>=0&&s>=0,v>=1]],Reals],
  Resolve[ForAll[{r,s},Implies[r>=0&&s>=0,Equivalent[v==1,(r==0&&s==1)||(r==1&&s==0)]]],Reals],
  Expand[(v-(r-1)^2-(s-1)^2)/.{r->t^2 r,s->t^2 s}]===Expand[4t^6 r s(r+s)],
  order[1]==1,order[2]==2,order[0]==6,
  4-4(4-1)/2==-2,
  Resolve[ForAll[{r,s},Equivalent[(r-1)^2+(s-1)^2==0,r==1&&s==1]],Reals],
  Resolve[ForAll[{a,b},Equivalent[Mod[2a+b,6]==0,Mod[a-b,3]==0&&Mod[b,2]==0]],Integers]
};
If[!TrueQ[And@@test],Print[test];Exit[2]];
Print["AC05 verified ",Length[test]," identities and real-domain statements"];
