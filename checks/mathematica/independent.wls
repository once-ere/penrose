(* Standalone verification from oriented triples and explicit spin matrices.
   No test program or results are read from the Python implementation. *)
ClearAll["Global`*"];
passed={};
zero[x_]:=AllTrue[Flatten[{x}],TrueQ[Cancel[Expand[#]]===0]&];
test[key_,ok_]:=If[TrueQ[ok],AppendTo[passed,key],Print["FAIL ",key," ",Short[ok]];Exit[1]];
check[key_,expr_]:=test[key,zero[expr]];
all[n_,k_,f_]:=AllTrue[Tuples[Range[n],k],TrueQ[f@@#]&];
eye=IdentityMatrix;
basis=eye[8]; e[j_]:=basis[[j+1]];
lines={{1,2,3},{1,4,5},{2,4,6},{3,4,7},{1,7,6},{2,5,7},{3,6,5}};
Do[prod[0,j]=prod[j,0]=e[j],{j,0,7}];
Do[prod[j,j]=-e[0],{j,7}];
Do[With[{a=t[[1]],b=t[[2]],c=t[[3]]},prod[a,b]=e[c];prod[b,a]=-e[c]],
 {t,Flatten[Table[RotateLeft[l,s],{l,lines},{s,0,2}],1]}];
table=Table[prod[i,j],{i,0,7},{j,0,7}];
(* Left multiplication contracted with the second coefficient vector. *)
o[x_,y_]:=y.(x.table);
br[x_,y_]:=o[x,y]-o[y,x];bar[x_]:=2First[x] e[0]-x;
ass[x_,y_,z_]:=o[o[x,y],z]-o[x,o[y,z]];
jac[x_,y_,z_]:=br[br[x,y],z]+br[br[y,z],x]+br[br[z,x],y];
laws[x_,y_,z_]:={o[x,o[y,o[x,z]]]-o[o[o[x,y],x],z],
 o[o[o[z,x],y],x]-o[z,o[x,o[y,x]]],o[o[x,y],o[z,x]]-o[o[x,o[y,z]],x]};
q[x_]:=PadRight[x,8];f[x_]:=Take[x,4];h[x_]:=Take[x,-4];ch[x_]:=Join[{0,0,0,0},f[x]];
a=q[{2,1,4,-3}];b=q[{3,-2,1,5}];d=a+I b;
u=Array[uu,8];w=Array[ww,8];r=Array[rr,8];x=q[f[u]];y=q[f[w]];z=q[f[r]];
p={eye[2],{{0,1},{1,0}},{{0,-I},{I,0}},DiagonalMatrix[{1,-1}]};
pa[t_]:=t.p;
m[t_]:=pa[f[t] {1,-I,-I,-I}];coeff[A_]:=q[({1,I,I,I} (Tr[#.A]& /@ p))/2];
g=(5e[0]+3I e[1])/4;v=(3e[0]+4e[3])/5;rot=m[v];
check["C-Q01",{o[a,e[0]]-a,o[e[0],a]-a}];
check["C-Q02",{br[e[2],e[3]]-2e[1],br[e[1],e[2]]-2e[3]}];
check["C-Q03",{bar[o[x,y]]-o[bar[y],bar[x]],o[x,bar[x]]-(x.x)e[0]}];
check["C-Q04",o[a,b].o[a,b]-(a.a)(b.b)];
check["C-Q05",{o[bar[a],o[a,b]],o[o[b,a],bar[a]]}-(a.a){b,b}];
check["C-Q06",ass[x,y,z]];
check["C-Q07",o[x-x[[1]]e[0],y-y[[1]]e[0]]-q[Join[{-Rest[f[x]].Rest[f[y]]},Cross[Rest[f[x]],Rest[f[y]]]]]];
check["P-B01",{ass[x,y,z],o[x,y].o[x,y]-(x.x)(y.y)}];
check["C-Q08",m[o[d,a]]-m[d].m[a]];
check["C-Q09",{ConjugateTranspose[rot].rot-eye[2],Det[rot]-1}];
check["C-Q10",{Det[m[d]]-d.d,m[Conjugate[bar[d]]]-ConjugateTranspose[m[d]]}];
check["C-Q11",o[e[0]+I e[1],e[0]-I e[1]]];
check["C-Q12",{Det[m[g]]-1,o[g,bar[g]]-e[0]}];
check["C-Q13",coeff[m[x]]-x];
check["P-B02",{m[o[x,y]]-m[x].m[y],Det[m[x]]-x.x}];
check["C-O01",Table[o[e[j],e[j]]+e[0],{j,7}]];
check["C-O02",Table[o[e[j],e[k]]+o[e[k],e[j]],{j,1,7},{k,j+1,7}]];
check["C-O03",Table[ass@@(e/@l),{l,lines}]];
check["C-O04",o[e[3],e[4]]-e[7]];check["C-O05",ass[e[1],e[2],e[4]]-2e[7]];
check["C-O06",{ass[u,u,w],ass[w,u,u]}];check["C-O07",ass[u,w,r]+ass[r,w,u]];
check["C-O08",laws[a+ch[b],b+ch[d],d+ch[a]]];
test["C-O09",Count[ass@@#& /@ Tuples[basis,3],Except[ConstantArray[0,8]]]==168];
check["C-O10",o[u,bar[u]]-(u.u)e[0]];
check["C-O11",{o[bar[u],o[u,w]],o[o[w,u],bar[u]]}-(u.u){w,w}];
check["C-O12",jac[u,w,r]-6ass[u,w,r]];
check["C-O13",o[e[0]+I e[4],e[0]-I e[4]]];
check["C-O14",Table[(I e[j]).(I e[j])+1,{j,4,7}]];
dm=Array[dd,{8,8}];conditions=Flatten[Table[dm.o[i,j]-o[dm.i,j]-o[i,dm.j],{i,basis},{j,basis}]];
test["C-O15",Length[NullSpace[Last[CoefficientArrays[conditions,Flatten[dm]]]]]==14];
check["P-A02",o[u,w]-Join[f[o[q[f[u]],q[f[w]]]-o[bar[q[h[w]]],q[h[u]]]],f[o[q[h[w]],q[f[u]]]+o[q[h[u]],bar[q[f[w]]]]]]];
check["P-B03",{ass[u,u,w],bar[o[u,w]]-o[bar[w],bar[u]]}];
check["P-B04",o[u,w].o[u,w]-(u.u)(w.w)];check["P-B05",laws[u,w,r]];
check["P-B06",jac[u,w,r]-6ass[u,w,r]];
(* Independent enumeration by row permutations. *)
fail[t_]:=Count[Flatten[Table[t[[t[[i,j]],k]]!=t[[i,t[[j,k]]]],{i,Length[t]},{j,Length[t]},{k,Length[t]}]],True];
latin[n_]:=Module[{rows=Permutations[Range[n]],pool={ {Range[n]} }},
 Do[pool=Select[Flatten[Table[Append[t,row],{t,pool},{row,Select[rows,First[#]==i&]}],1],
 AllTrue[Transpose[#],DuplicateFreeQ]&],{i,2,n}];{Length[pool],Count[fail/@pool,0]}];
check["C-L01",fail[1+{{0,1,2,3,4},{1,0,3,4,2},{2,3,4,0,1},{3,4,1,2,0},{4,2,0,1,3}}]-51];
test["C-L02",Table[latin[n],{n,5}]=={{1,1},{1,1},{1,1},{4,4},{56,6}}];
test["C-L03",AllTrue[Flatten[table,1],MemberQ[Join[basis,-basis],#]&]&&!zero[ass[e[1],e[2],e[4]]]];
perm=Permutations[Range[3]];items=Tuples[{perm,{0,1}}];
double[{a_,i_},{b_,j_}]:=With[{c=If[i==0,b,Ordering[b]]},{If[j==0,a[[c]],c[[a]]],Mod[i+j,2]}];
test["C-L04",AllTrue[Tuples[items,3],Function[t,With[{a=t[[1]],b=t[[2]],c=t[[3]]},double[double[a,b],double[c,a]]==double[double[a,double[b,c]],a]]]]];
unit=(3g+4ch[v])/5;check["C-L05",{unit.unit-1,o[bar[unit],o[unit,u]]-u}];
check["C-L06",ass[e[1],e[2],e[4]]-2e[7]];
check["C-L07",jac[u,w,br[u,r]]-br[jac[u,w,r],u]];check["C-L08",ass[u,w,o[u,w]]];
Print["Algebra and loops ",Length[passed]];
(* Solve the two parameter family without using precomputed roots. *)
twist[i_,j_]:=Which[Max[i,j]<=3,1,Min[i,j]>=4,sl,True,-tw/2];
bt[i_,j_]:=bt[i,j]=twist[i,j] Rest[br[e[i],e[j]]];
bb=Table[bt[i,j],{i,7},{j,7}];
bbprod[x_,y_]:=y.(x.bb);
jj[i_,j_,k_]:=jj[i,j,k]=Expand[bt[i,j].bb[[All,k,All]]+bt[j,k].bb[[All,i,All]]+bt[k,i].bb[[All,j,All]]];
jt=Table[jj[i,j,k],{i,7},{j,7},{k,7}];
defect[i_,j_,k_,l_]:=bt[l,k].jt[[i,j]]+bt[i,k].jt[[l,j]]-jj[i,j,k].bb[[All,l,All]]-jj[l,j,k].bb[[All,i,All]];
gb[list_]:=GroebnerBasis[DeleteDuplicates[Flatten[list]],{tw,sl}];
ja=gb[jt];ma=gb[Table[defect[i,j,k,l],{i,7},{j,7},{k,7},{l,7}]];
Print["Jacobi and Malcev bases ",{ja,ma}];
test["P-B14",ja==gb[{tw(tw-1),sl}]&&ma==gb[{tw(tw-1)(tw+2),sl(tw+2)}]];
(* Real forms, infinitesimal actions and the two commuting spin factors. *)
cyc=Table[RotateLeft[{1,2,3},i],{i,0,2}];
jset=Take[basis,{2,4}]/2; kset=I jset;al=Join[jset,kset]; ss=Join[Drop[basis,4],I Drop[basis,4]];
rank[vs_]:=MatrixRank[Join[Re[#],Im[#]]& /@ vs];
cm[x_,y_]:=x.y-y.x;
check["C-S01",Table[With[{j=t[[1]],k=t[[2]],l=t[[3]]},
 {br[jset[[j]],jset[[k]]]-jset[[l]],br[jset[[j]],kset[[k]]]-kset[[l]],br[kset[[j]],kset[[k]]]+jset[[l]]}],{t,cyc}]];
check["C-S02",(rank/@{al,ss,Join[al,ss]})-{6,8,14}];
check["C-S03",br[e[1],ch[y]]-2ch[o[y,e[1]]]];
check["C-S04",{br[ch[x],ch[y]]-o[bar[x],y]+o[bar[y],x],rank[br@@#&/@Tuples[ss,2]]-6}];
right[t_]:=Transpose[Table[-f[o[l,t]],{l,Take[basis,4]}]];
test["C-S05",zero[cm[right[x],right[y]]-right[br[x,y]]]&&!zero[6right[e[1]]]];
check["C-S06",{jac[e[1],e[2],ch[z]]-6ch[o[z,br[e[1],e[2]]]],jac[e[4],e[5],e[6]]+12e[7]}];
act[t_,s_,b_]:=o[o[t,q[f[b]]],bar[t]]+ch[o[o[s,q[h[b]]],bar[t]]];
check["C-S07",{act[g,v,o[u,w]]-o[act[g,v,u],act[g,v,w]],act[g,v,u].act[g,v,u]-u.u,
 act[g,v,act[v,v,u]]-act[o[g,v],o[v,v],u]}];
check["C-S08",act[-e[0],e[0],u]-Join[f[u],-h[u]]];
eps=I p[[3]];col[b_]:=-eps.Transpose[m[b]];
check["C-S09",col[o[o[v,x],bar[g]]]-m[g].col[x].Transpose[rot]];
dv[t_,b_]:=ch[o[t,q[h[b]]]];dl[t_,b_]:=br[t,q[f[b]]]-ch[o[q[h[b]],t]];
lin[op_,t_]:=Transpose[Table[op[t,b],{b,basis}]];
ti=I Table[lin[dv,t],{t,jset}];ji=I Table[lin[dl,t],{t,jset}];
cas[ls_]:=Total[(#.#)&/@ls];
check["C-S10",{cm[ti[[1]],ti[[2]]]-I ti[[3]],cas[ti]-DiagonalMatrix[{0,0,0,0,3,3,3,3}]/4,
 CharacteristicPolynomial[ti[[3]],zz]-zz^4(zz^2-1/4)^2}];
check["C-S11",{Table[op[t,o[u,w]]-o[op[t,u],w]-o[u,op[t,w]],{op,{dv,dl}},{t,jset}],
 dl[e[1],dv[e[2],u]]-dv[e[2],dl[e[1],u]]}];
check["C-S12",{o[o[g,ch[y]],bar[g]],o[g,o[ch[y],bar[g]]]}-ConstantArray[ch[o[y,o[g,g]]],2]];
par[b_]:=o[o[e[4],b],-e[4]];
check["C-S13",par[x]-bar[x]];
test["C-S14",!zero[cm[lin[o,e[1]],lin[o,e[4]]]-lin[o,br[e[1],e[4]]]]];
check["C-S15",rank[jac@@#&/@Subsets[Join[al,ss],{3}]]-14];
check["C-S16",{cas[ji]-DiagonalMatrix[{0,8,8,8,3,3,3,3}]/4,CharacteristicPolynomial[ji[[3]],zz]-zz^2(zz^2-1)(zz^2-1/4)^2,
 Table[lin[dl,t],{t,kset}]-ji}];
test["C-S17",par[e[3]]!=o[par[e[1]],par[e[2]]]&&zero[{o[x,ch[y]]-ch[o[y,x]],o[ch[x],y]-ch[o[x,bar[y]]],o[ch[x],ch[y]]+o[bar[y],x]}]];
Print["Actions ",Length[passed]];
(* The real four-vector action by direct matrix congruence. *)
ad=ConjugateTranspose; met=DiagonalMatrix[{1,-1,-1,-1}];
extract[A_]:=Table[Tr[t.A]/2,{t,p}];la[A_]:=Transpose[Table[extract[A.t.ad[A]],{t,p}]];
boost=m[g];ls=la[boost];u4={5,1,2,2};n4={1,0,0,1};col2={1+I,2-I};
dy[x_,y_]:=Outer[Times,x,y];pos[s_]:=dy[s,Conjugate[s]];
check["C-M01",{extract[pa[f[x]]]-f[x],pa[u4]-ad[pa[u4]]}];
check["C-M02",(Det[pa[#]]&/@{u4,n4,eye[4][[2]]})-{16,0,-1}];
check["C-M03",{u4.met.n4-3,Det[pa[u4+n4]]-Det[pa[u4]]-6}];
test["C-M04",p[[2]].p[[3]]!=ad[p[[2]].p[[3]]]];
test["C-M05",AllTrue[{ls,la[rot]},zero[Transpose[#].met.#-met]&&Det[#]==1&&First[First[#]]>=1&]];
check["C-M06",{la[-boost]-ls,la[boost.rot]-ls.la[rot]}];
gen[i_,j_]:=dy[eye[4][[i]],met[[j]]]-dy[eye[4][[j]],met[[i]]];
inf[A_]:=Transpose[Table[extract[A.t+t.ad[A]],{t,p}]];
check["C-M07",Table[{inf[m[jset[[t[[1]]]]]]-gen[1+t[[2]],1+t[[3]]],inf[m[kset[[t[[1]]]]]]-gen[1+t[[1]],1]},{t,cyc}]];
ob=la[Inverse[ad[boost.rot]]];check["C-M08",Transpose[ob].met.ob-met];
test["C-M09",Tr[pos[col2]]>0&&zero[{Det[pos[col2]],pa[ls.extract[pos[col2]]]-pos[boost.col2]}]];
test["C-M10",Length[DeleteDuplicates[{Det[#],#[[1,1]]}&/@{eye[4],-eye[4],met,-met}]]==4];
trans[i_]:=dy[eye[5][[i]],eye[5][[5]]];
check["C-M11",{Table[cm[gen[i,j],gen[k,l]]-met[[j,k]]gen[i,l]+met[[i,k]]gen[j,l]+met[[j,l]]gen[i,k]-met[[i,l]]gen[j,k],{i,4},{j,4},{k,4},{l,4}],
 Table[{cm[trans[i],trans[j]],cm[PadRight[gen[i,j],{5,5}],trans[k]]-met[[j,k]]trans[i]+met[[i,k]]trans[j]},{i,4},{j,4},{k,4}]}];
check["P-A03",m[o[o[g,q[{1,I,I,I}f[x]]],Conjugate[bar[g]]]]-pa[ls.f[x]]];
check["P-B07",Det[pa[f[x]]]-f[x].met.f[x]];
(* Arbitrary real rotation and boost parameters, represented as rational functions. *)
ax={2aa,2bb0,1-aa^2-bb0^2}/(1+aa^2+bb0^2);
cross=Transpose[Cross[ax,#]&/@eye[3]];
res16=Table[With[{ca=(1-s tt^2)/(1+s tt^2),sa=2tt/(1+s tt^2)},
 With[{spin2=ca eye[2]-I If[s==1,1,I]sa ax.Rest[p]},
 Transpose[Table[extract[spin2.t.(ca eye[2]+I If[s==1,1,-I]sa ax.Rest[p])],{t,p}]]-
 If[s==1,ArrayFlatten[{{{{1}},0},{0,(1-2sa^2)eye[3]+2sa^2 dy[ax,ax]+2sa ca cross}}],
 ArrayFlatten[{{{{1+2sa^2}},{2sa ca ax}},{Transpose[{2sa ca ax}],eye[3]+2sa^2 dy[ax,ax]}}]]]],{s,{1,-1}}];check["P-B16",Map[Together,res16,{3}]];
Print["Space-time ",Length[passed]];
(* Chiral matrices, algebraic mass shell and equal-time products. *)
kp=KroneckerProduct; ga=Prepend[Table[kp[eps,t],{t,Rest[p]}],kp[p[[2]],eye[2]]];
chiral=I Dot@@ga; cmat=I ga[[3]].ga[[1]];con=-I ga[[3]];
blk[A_,B_]:=ArrayFlatten[{{A,0},{0,B}}];
sp[A_]:=blk[Inverse[ad[A]],A];spin=sp[boost.rot];
check["C-F01",Table[{ga[[i]].ga[[j]]+ga[[j]].ga[[i]]-2met[[i,j]]eye[4],ad[ga[[i]]]-met[[i,i]]ga[[i]]},{i,4},{j,4}]];
check["C-F02",{chiral-DiagonalMatrix[{-1,-1,1,1}],chiral.chiral-eye[4],Table[t.chiral+chiral.t,{t,ga}]}];
check["C-F03",{ad[spin].ga[[1]].spin-ga[[1]],Table[Inverse[spin].ga[[i]].spin,{i,4}]-la[boost.rot].ga}];
sg[t_]:=blk[-ad[m[t]],m[t]];
check["C-F04",Table[{sg[jset[[t[[1]]]]]-cm[ga[[1+t[[2]]]],ga[[1+t[[3]]]]]/4,
 sg[kset[[t[[1]]]]]-cm[ga[[1]],ga[[1+t[[1]]]]]/4},{t,cyc}]];
slash[k_]:=(met.k).ga;
mom={5,0,0,4};xx=DiagonalMatrix[{1,3}];
yy=DiagonalMatrix[{3,1}];up=Join[xx,yy];dn=Join[xx,-yy];ref=Join[yy,-xx];
check["C-F05",{(slash[mom]-3eye[4]).up,(slash[mom]+3eye[4]).dn}];
test["C-F06",PositiveDefiniteMatrixQ[xx]&&PositiveDefiniteMatrixQ[yy]&&zero[{xx.xx-pa[met.mom],yy.yy-pa[mom],xx.yy-3eye[2]}]];
check["C-F07",{ad[up].ga[[1]].dn,ad[up].ref,Table[With[{b=Join[xx,t yy]},
 {ad[b].b-10eye[2],ad[b].ga[[1]].b-6t eye[2],b.ad[b].ga[[1]]-slash[mom]-3t eye[4]}],{t,{1,-1}}]}];
check["C-F08",up.ad[up]+ref.ad[ref]-10eye[4]];
modes[n_]:=Table[kp@@Table[Which[i<j,p[[4]],i==j,{{0,1},{0,0}},True,eye[2]],{i,n}],{j,n}];
ferm=modes[3];
check["C-F09",{Table[{cm[ferm[[i]],ferm[[j]]]+2ferm[[j]].ferm[[i]],ferm[[i]].ad[ferm[[j]]]+ad[ferm[[j]]].ferm[[i]]-KroneckerDelta[i,j]eye[8]},{i,3},{j,3}],
 Sort[Eigenvalues[Total[ad[#].#&/@ferm]]]-{0,1,1,1,2,2,2,3}}];
check["C-F10",{Transpose[cmat]+cmat,cmat.cmat+eye[4],Table[cmat.t.Inverse[cmat]+Transpose[t],{t,ga}]}];
check["C-F11",{con.Conjugate[con]-eye[4],spin.con-con.Conjugate[spin]}];
forms={cmat,cmat.chiral};check["C-F12",Table[{Transpose[b]+b,Transpose[spin].b.spin-b},{b,forms}]];
ri=kp[eye[4],rot];si=kp[spin,eye[2]];
check["C-F13",Table[With[{z=kp[b,eps.t]}, {Transpose[z]+z,Transpose[kp[b,eps]]-kp[b,eps],
 Transpose[ri].z.ri-kp[b,eps.ad[rot].t.rot],Transpose[si].z.si-z}],{b,forms},{t,Rest[p]}]];
check["C-F14",cm[si,ri]];
check["C-F15",Table[With[{b=Join[eye[2],s eye[2]]},ad[b].kp[eye[2],p[[4]]].b/4-p[[4]]/2],{s,{-1,1}}]];
time=ga[[2]].ga[[4]];check["C-F16",{ga[[1]].spin.ga[[1]]-sp[Inverse[ad[boost.rot]]],time.Conjugate[spin].Inverse[time]-ga[[1]].spin.ga[[1]]}];
check["P-B08",slash[f[x]].slash[f[y]]+slash[f[y]].slash[f[x]]-2(f[x].met.f[y])eye[4]];
(* Denominator-free numerators, reduced by polynomial division in energy. *)
k4={en,px,py,pz};left=pa[met.k4]+mass eye[2];right2=pa[k4]+mass eye[2];den=2(en+mass);
realadj[A_]:=ComplexExpand[ad[A]];
shell[expr_,pol_]:=PolynomialRemainder[Numerator[Together[#]],pol,en]&/@Flatten[expr];
massive[expr_]:=shell[expr,k4.met.k4-mass^2];
check["P-B09",massive[{left.right2-den mass eye[2],left.left-den pa[met.k4],right2.right2-den pa[k4],
 Table[With[{b=Join[left,t right2]},{(slash[k4]-t mass eye[4]).b,b.realadj[b].ga[[1]]-den(slash[k4]+t mass eye[4])}],{t,{-1,1}}]}]];
uu4=Join[left,right2];vv4=Join[right2,-left];
check["P-B10",massive[uu4.realadj[uu4]+vv4.realadj[vv4]-2en den eye[4]]];
check["P-B15",Join[left,-right2].(-eps)-con.ComplexExpand[Conjugate[uu4]]];
Print["Fermions ",Length[passed]];
(* Bosonic polarizations in a frame with the third axis along momentum. *)
check["C-B01",Table[(i ComplexExpand[Conjugate[j]]-ComplexExpand[Conjugate[i]]j)/(2en)-t,
 {i,{1}},{j,{-I en}},{t,{I}}]];
check["C-B02",Table[With[{osc=Normal[SparseArray[Band[{1,2}]->Sqrt[Range[n-1]],{n,n}]]},
 cm[osc,ad[osc]]-eye[n]+n dy[Last[eye[n]],Last[eye[n]]]],{n,2,7}]];
pols=Transpose[{{0,-1,-I,0}/Sqrt[2],{pz,0,0,en}/mass,{0,1,-I,0}/Sqrt[2]}];
vec={en,0,0,pz};tot=pols.realadj[pols];example={en->5,pz->4,mass->3};
proj={realadj[pols].met.pols+eye[3],vec.met.pols,tot+met-dy[vec,vec]/mass^2};
weight=I (en tot[[2;;,2;;]]-dy[tot[[2;;,1]],Rest[vec]])/en;
check["C-B03",proj/.example];check["C-B04",weight-I eye[3]/.example];
turn={{1,0,0,0},{0,cs,-sn,0},{0,sn,cs,0},{0,0,0,1}};
helicity=turn.pols-pols.DiagonalMatrix[{cs-I sn,1,cs+I sn}];
check["C-B05",helicity/.{cs->0,sn->1}];
nd={3,4,0}/5;perp={-4,3,0}/5;check["C-B06",dy[perp,perp]+dy[{0,0,1},{0,0,1}]+dy[nd,nd]-eye[3]];
check["P-B11",shell[proj,en^2-pz^2-mass^2]];check["P-B12",helicity];
check["P-B13",shell[weight-I eye[3],en^2-pz^2-mass^2]];
If[Length[passed]!=104||Sort[passed]=!=Sort[ReadList["identifiers.txt",String]],Print["Identifier mismatch"];Exit[2]];
Export["results/independent.txt",StringJoin[(#<>" PASS\n")&/@Sort[passed]],"Text"];
Print["Independent Wolfram checks ",Length[passed]];
