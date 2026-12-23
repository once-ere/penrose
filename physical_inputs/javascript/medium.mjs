// Static momentum integrals. All masses and the chemical potential use
// the same momentum cutoff. The optional interaction depends on the gap.
const m=0.3656043945143, mu=0.6, pi2=Math.PI**2;
const f2=mu**2-m**2, screen=mu*Math.sqrt(f2)/(2*pi2);
const w2=m*m*(Math.asinh(1/m)-1/Math.sqrt(1+m*m))/(2*pi2);
const average=u=>Math.log1p(4*f2/u)/(4*f2);
function screened(d) {
  const pair=1.079806*d*d;
  return 3+(.25*average(screen)-average(w2+pair)-.09*average(.36*(screen+pair)))/8;
}
function verify(n){
  const grid=Array.from({length:n},(_,i)=>(i+.5)/n);
  function solve(mass,interaction){
    const one=grid.map(k=>Math.sqrt(k*k+mass*mass));
    let a=.001, b=.2;
    for(let j=0;j<52;j++){
      const d=(a+b)/2;
      let sum=0;
      for(let i=0;i<n;i++)for(const sign of [-1,1]){
        const xi=sign*one[i]-mu;
        sum+=grid[i]**2/Math.sqrt(xi*xi+4*d*d);
      }
      if(2*sum*interaction(d)>pi2*n) a=d; else b=d;
    }
    return (a+b)/2;
  }
  const fixed=()=>3.155906,d=solve(m,fixed),r=solve(0,fixed),s=solve(m,screened);
  let A=0,B=0,z=0,L=0,chi=0,W=0;
  for(const k of grid){
    const e=Math.hypot(k,m),delta=2*d;
    const [a,b]=[e-mu,-e-mu].map((x,i)=>{
      const t=Math.hypot(x,delta),h=k*k/(4*t*(t*t-d*d));
      A+=h; B+=x*h; L+=(i===0?1:-1)*k*k*x/(t*e);
      chi+=k*k/t**3;
      return t;
    });
    z+=k*k*(1-k*k/(3*e*e))*(.5/e-(1-(delta**2+mu**2-e**2)/(a*b))/(2*(a+b)));
    W+=k*k*(Math.sqrt(k*k+w2)-k);
  }
  const t=1/(2*pi2*n);
  console.log(n,d,r,5/6-L/n,s,screened(s),z*t/d**2,8*d*d*t*chi,A*t,B*t,2*t*W);
}
verify(4096);verify(16384);
