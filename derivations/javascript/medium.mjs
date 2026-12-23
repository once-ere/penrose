// Use the energy derivative of the gap and the explicit density of states.
function state(mu) {
    const {PI,sqrt,sinh,cosh,log,asinh}=Math;
    const k=sqrt(mu*mu-225), p=PI*PI, d=mu*k/p;
    const arg=500*log(9)/(mu*k), gap=1/sinh(arg), c=cosh(arg)*gap;
    const fp=(k+mu*mu/k)/p, fpp=(3*mu/k-(mu/k)**3)/p;
    const free=(mu*k*(2*k*k-675)+151875*asinh(k/15))/(12*p);
    const pressure=free+d*(c-1);
    const slope=c-1+arg*gap**2, curvature=2*arg**2*gap**2*c/d;
    const number=2*k**3/(3*p)+fp*slope;
    return [pressure,number,(mu+15)*number-pressure,gap,2*d+fp**2*curvature+fpp*slope];
}
function verify(mu) {
    const [p,n,r,g,dn]=state(mu);
    return [p,n,r,g,Math.cbrt(state(25)[1]/n),p/r,n/((mu+15)*dn)];
}
for (let j=0;j<=30;j++) {
    const mu=25-j/10;
    console.log(mu,...verify(mu));
}
