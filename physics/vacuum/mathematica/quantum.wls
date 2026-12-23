(* VD08. Project the uniform charge constraint, then bound the coupled
   scalar and connection energy with an explicitly normalized product state. *)
ClearAll["Global`*"];
verify[flag_]:=If[!TrueQ[flag],Print["Quantum check failed"];Exit[3]];
verify[Reduce[3j+2l+n==0&&2l-n==0&&0<=n<=4,{n,j,l},Integers]//
  (TrueQ[Resolve[ForAll[{n,j,l},Equivalent[#,n==0&&j==0&&l==0]],Integers]]&)];
(* Normalization, second moment, inverse moment and radial kinetic operator. *)
assume=B>0&&Element[B,Integers];
moment[d_]:=Gamma[B+1+d]/(Gamma[B+1] B^d);
verify[FullSimplify[{moment[-1],moment[0],moment[1],moment[2]}==
  {1,1,1+1/B,(1+1/B)(1+2/B)},assume]];
f=r^B Exp[-B r^2/2];
verify[FullSimplify[D[f,r]/f==B(1/r-r),r>0]];
radial=B/2 (moment[-1]-2+moment[1])+B/4 (moment[2]-2moment[1]+1);
(* Three independent spatial components, each of two real fields. *)
normal=Integrate[Sqrt[B/Pi] Exp[-B u^2] {1,u,u^2}, {u,-Infinity,Infinity},Assumptions->B>0];
verify[FullSimplify[normal=={1,0,1/(2B)},B>0]];
vector=6 B normal[[3]]/2+3 B normal[[3]](9/4+1+1)moment[1]/2;
bound=FullSimplify[2radial+vector,assume];
verify[FullSimplify[bound==(99+67/B)/16,assume]];
verify[Limit[4bound/B,B->Infinity]==0];
verify[FullSimplify[(D[g[r^2],{r,2}]+D[g[r^2],r]/r)==
  4(D[rho D[g[rho],rho],rho]/.rho->r^2),r>0]];
Export["results/bound-wolfram.txt","VD08 Gauss solution N=j=l=0. Trial energy "<>
  ToString[bound,InputForm]<>". Mean square bound limit 0.\n","Text"];
(* VD09. Project the radial oscillator onto Laguerre states. Keep one
   extra state before squaring the coordinate to avoid a boundary error. *)
radialSpectrum[B_,n_]:=Module[{diag,J,Y,id,H,vals,vecs,ord,vec,mean,var},
 diag=DiagonalMatrix[2Range[0,n]+1];
 J=diag-DiagonalMatrix[Range[n],1]-DiagonalMatrix[Range[n],-1];
 Y=J/B;id=IdentityMatrix[n+1];
 H=diag-J/2+B (Y-id).(Y-id)/4;
 {vals,vecs}=Eigensystem[N[H[[1;;n,1;;n]]]];
 ord=Ordering[vals,2];vec=Append[vecs[[First[ord]]],0.];
 mean=vec.Y.vec;var=Norm[(Y-mean id).vec]^2;
 {B,n,vals[[First[ord]]],Subtract@@Reverse[vals[[ord]]],mean,var}];
rows=Flatten[Table[radialSpectrum[B,n],{B,{1,4,16,64}},{n,{80,160}}],1];
verify[MatrixQ[rows,NumericQ]];
Export["results/radial-wolfram.csv",Prepend[rows,{"volume","states","energy","gap","mean","variance"}],"CSV"];
Print[rows];
