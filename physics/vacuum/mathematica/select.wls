(* VD07. Minimize the quadratic exactly under the two inequality constraints.
   Compute stabilizer factors directly from the selected charge rows. *)
selectVacuum[a_Integer,b_Integer,k_Integer,p_Integer,q_Integer]:=Module[
 {x,y,d=a b (a b-k^2),point,rows,order},
 If[d<=0||a<=0||b<=0,Exit[1]];
 point={x,y}/.Last[Minimize[{a x^2+b y^2+2k x y-2p x-2q y,x>=0&&y>=0},{x,y}]];
 rows=Pick[{{3,0},{2,2}},Positive/@point,True];
 order=Switch[Length[rows],0,1,1,GCD@@First[rows],2,Abs[Det[rows]]];
 Join[d point,{d,Length[rows],order}]];
inputs=Join[{{1,1,0}},Table[{2,3,k},{k,-2,2}]];
grid=Flatten[Table[Join[r,{p,q}],{r,inputs},{p,-3,3},{q,-3,3}],2];
result=Table[Join[row,selectVacuum@@row],{row,grid}];
If[Dimensions[result]!={294,10}||!MatrixQ[result,IntegerQ],Exit[2]];
Export["results/minima-wolfram.csv",StringJoin[(StringRiffle[ToString/@#,","]<>"\n")&/@result],"Text"];
Print["VD07 ",Length[result]," minima"];
