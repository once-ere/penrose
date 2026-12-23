(* Independent real-variable proof using quantifier elimination and Hessians. *)
ClearAll["Global`*"];
pass=True;
check[id_,test_]:=If[!TrueQ[test],Print[id," failed ",test];pass=False];
pos=a>0&&b>0&&v>0&&z>0;
pot=a (x^2-v^2)^2/4+b (y^2-z^2)^2/4;
check[1,Resolve[ForAll[{a,b,v,z,x,y},Implies[pos,pot>=0&&
    Equivalent[pot==0,x^2==v^2&&y^2==z^2]]],Reals]];
grad=D[pot,{{x,y}}];
check[1,Expand[grad-{a x (x^2-v^2),b y (y^2-z^2)}]=={0,0}];
check[1,Expand[D[grad,{{x,y}}]-DiagonalMatrix[{a(3x^2-v^2),b(3y^2-z^2)}]]==ConstantArray[0,{2,2}]];
check[1,FullSimplify[(pot/.{x->v,y->z})==0]];
check[1,Expand[(pot/.x->0)-a v^4/4-b(y^2-z^2)^2/4]==0];
check[1,Expand[(pot/.y->0)-b z^4/4-a(x^2-v^2)^2/4]==0];
(* Find the full kernel of the two rows, in one fundamental cell. *)
states=Solve[{0<=i<6,0<=j<6,3i==6r,2(i+j)==6s},{i,j,r,s},Integers];
pairs=Sort[{i,j}/.states];
check[2,pairs==Sort[Table[Mod[{2k,k},6],{k,0,5}]]];
check[2,Sort[Mod[#[[1]]-#[[2]],6]&/@pairs]==Range[0,5]];
check[2,Mod[{{1,-1},{-1,1},{3,0},{2,2},{2,-2}}.{2,1},6]=={1,5,0,0,2}];
check[2,Select[Range[0,5],Mod[2#,6]==0&]=={0,3}];
check[2,6Inverse[{{3,0},{2,2}}]=={{2,0},{-2,3}}];
check[2,{GCD[3,0],GCD[2,2],Det[{{3,0},{2,2}}]}=={3,2,6}];
spatial=((3g u x)^2+(2(g u+h w)y)^2)/2;
mass=D[spatial,{{u,w},2}];
check[2,Expand[Det[mass]-36g^2 h^2 x^2 y^2]==0];
check[2,Expand[mass[[1,1]]-g^2(9x^2+4y^2)]==0];
(* Temporal gauge. Vary the temporal potentials before setting them to zero. *)
kin=(dx^2+dy^2+du^2+dw^2+(3g p x)^2+(2(g p+h l)y)^2)/2;
check[3,(D[kin,{{p,l}}]/.{p->0,l->0})=={0,0}];
check[3,(D[spatial,{{u,w}}]/.{u->0,w->0})=={0,0}];
coordinates={x,y,u,w};rates={dx,dy,du,dw};
lag=(kin/.{p->0,l->0})-pot-spatial;
force=D[lag,{coordinates}];
check[3,Expand[force-Join[-grad-{9g^2 u^2 x,4(g u+h w)^2 y},-mass.{u,w}]]=={0,0,0,0}];
en=rates.D[lag,{rates}]-lag;
check[3,Expand[D[en,{coordinates}].rates+D[en,{rates}].(force-fr rates)+fr rates.rates]==0];
check[3,(force[[1]]/.x->0)==0&&(force[[2]]/.y->0)==0];
check[3,(force/.Thread[coordinates->0])=={0,0,0,0}];
If[!pass,Exit[1]];
Export["results/minimum-wolfram.txt",StringRiffle[{"VD01 minimum 0, stationary axes and curvatures verified",
 "VD02 sixths "<>ToString[pairs,InputForm]<>" scalar residues 0 0, pair kernel {0,3}",
 "VD03 temporal sources 0 0, transverse and axis forces 0, energy residual 0"},"\n"]<>"\n","Text"];
Print["VD01 VD02 VD03 passed"];
