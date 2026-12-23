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
// Compute the lowest variational energy by trying successive Cholesky
// decompositions of the shifted Hamiltonian. Use the lower triangle only.
function binding(size,beta,mass){
    const t=Array.from({length:size},(_,i)=>250**(i/(size-1)));
    return -solve(x=>{
        const L=t.map(()=>new Float64Array(size));
        for(let i=0;i<size;i++)for(let j=0;j<=i;j++){
            const s=t[i]+t[j];
            let y=2*(t[i]*t[j]+x-s)/s**3+2*beta/(s+mass)**2;
            for(let k=0;k<j;k++)y-=L[i][k]*L[j][k];
            if(i===j && y<=0)return 1;
            L[i][j]=i===j?Math.sqrt(y):y/L[j][j];
        }
        return -1;
    });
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
    const k=sqrt(.36-m*m),screen=sqrt(.6*k/(2*p)),combined=hypot(mw,d*sqrt(2*zs));
    const average=y=>Math.log1p((2*k/y)**2)/(4*k*k);
    const energy=(size,beta)=>m*alpha**2/4*binding(size,beta,2*mw/(m*alpha));
    return [m,v,sqrt(.36-m*m),mw,d,2*d,om,zt,sqrt(zs/zt),.6*d*sqrt(2*zs),
        d*sqrt(2*zs),alpha,-m*alpha*alpha/4,all,2.2404/(-v)**.25,2.2404/(-all)**.25,4*d,screen,combined,
        average(screen)/4-average(combined)-.09*average(.6*d*sqrt(2*zs)),
        energy(8,6.25),energy(12,6.25),energy(16,6.25),energy(16,3.125)];
}
for(const n of [16384,65536]) console.log(n,...verify(n));
