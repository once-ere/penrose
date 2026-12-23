(* VD12. Check the polynomial identities used for the convergence argument
   and the classification of all strictly convex tests, without a finite grid. *)
ClearAll["Global`*"];
check[condition_]:=If[!TrueQ[condition],Print["Failed ",condition];Exit[4]];
(* Each scalar square is bounded by the total energy. Introduce the
   nonnegative square root of the energy divided by its self coupling. *)
check[Resolve[ForAll[{r,t,v},Implies[t>=0&&v>0&&2t<v^2&&(r^2-v^2)^2<=4t^2,
  0<v^2-2t<=r^2<=v^2+2t]],Reals]];
check[Resolve[ForAll[{f,a,b,c,d},Implies[f>0&&f (a^2+b^2+c^2+d^2)==0,
  a==b==c==d==0]],Reals]];
(* Vanishing spatial covariant gradients at nonzero radii fix the spatial fields. *)
check[Resolve[ForAll[{u,w,g,h},Implies[g>0&&h>0&&3g u==0&&2(g u+h w)==0,
  u==0&&w==0]],Reals]];
(* A simultaneous choice of the two phases is always possible on this orbit. *)
charge={{3,0},{2,2}};
check[Expand[charge.(-Inverse[charge].{f1,f2})+{f1,f2}]=={0,0}];
(* Displacement cost about a feasible point. The two multipliers
   are half the derivatives of cost. Complete the positive quadratic form. *)
cost[x_,y_]:=a x^2+b y^2+2k x y-2p x-2q y;
delta=a b-k^2;
slopes={a x+k y-p,b y+k x-q};
check[Together[cost[x+l,y+m]-cost[x,y]-2slopes.{l,m}-
  ((a l+k m)^2+delta m^2)/a]==0];
check[Expand[(slopes/.{x->p/a,y->0})-{0,k p/a-q}]=={0,0}];
check[Expand[(slopes/.{x->0,y->q/b})-{k q/b-p,0}]=={0,0}];
check[Together[slopes/.{x->(b p-k q)/delta,y->(a q-k p)/delta}]=={0,0}];
check[Resolve[ForAll[{x,y,X,Y,r,s},Implies[Min[x,y,X,Y,r,s]>=0&&x r+y s==0,
    r(X-x)+s(Y-y)>=0]],Reals]];
(* The radial kinetic and coordinate matrices follow from Laguerre's
   recurrence. Verify the first 160 basis functions by exact coefficients. *)
Do[
 L=LaguerreL[j,z];
 check[Expand[z D[L,{z,2}]+(1-z)D[L,z]+j L]==0];
 check[Expand[z L-(2j+1)L+(j+1)LaguerreL[j+1,z]+If[j>0,j LaguerreL[j-1,z],0]]==0];
 check[Expand[Exp[z/2](-2D[z D[Exp[-z/2]L,z],z]+z Exp[-z/2]L/2)-(2j+1)L]==0],
 {j,0,159}];
check[FullSimplify[Limit[(99+67/B)/(4B),B->Infinity]==0]];
Export["results/certificates.txt","VD12 sublevel bounds, stationary velocities, spatial kernel and phase rotation passed\nVD12 cost difference and four faces passed\nVD12 Laguerre recurrence and oscillator action passed for 0 through 159\n","Text"];
Print["VD12 passed"];
