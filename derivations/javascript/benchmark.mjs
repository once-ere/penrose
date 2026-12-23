// The vacuum uses elementary antiderivatives. Both paired branches are
// evaluated at every radial midpoint with the three-dimensional measure.
function solve(f){
    let l=0,r=1;
    for (let i=0;i<54;i++){
        let x=(l+r)/2;
        if(f(x)>0) l=x; else r=x;
    }
    return (l+r)/2;
}
function verify(n){
    const {PI,sqrt,hypot,asinh,abs}=Math, p=PI*PI;
    const m=solve(x=>hypot(1,x)-x*x*asinh(1/x)-5/6);
    const v=(m*m/.6+2-(2+m*m)*hypot(1,m)+m**4*asinh(1/m))/(4*p);
    const mw=m*sqrt((asinh(1/m)-1/hypot(1,m))/(2*p));
    const G=3.155906;
    function sums(d){
        let a=0,b=0,c=0;
        for(let i=n;i>0;i--){
            const k=(i-.5)/n,e=hypot(k,m),q=k*k/(2*n*p);
            for(const x of [e-.6,e+.6]){
                const y=hypot(x,2*d);
                a+=q/y;
                // Rationalize the energy shift to avoid cancellation.
                b+=4*q*d*d/(y+abs(x));
                c+=q/(y*y*y);
            }
        }
        return [4*a-1/G,d*d/G-2*b,c];
    }
    const d=solve(x=>sums(x)[0]);
    const [,om,zt]=sums(d),zs=.539903;
    const alpha=.04/PI, all=v-62/(16*p);
    return [m,v,sqrt(.36-m*m),mw,d,2*d,om,zt,sqrt(zs/zt),.6*d*sqrt(2*zs),
        d*sqrt(2*zs),alpha,-m*alpha*alpha/4,all,2.2404/(-v)**.25,2.2404/(-all)**.25,4*d];
}
for(const n of [16384,65536]) console.log(n,...verify(n));
