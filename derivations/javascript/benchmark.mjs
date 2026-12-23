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
    const screened=(average(screen)/4-average(combined)-.09*average(.6*hypot(screen,d*sqrt(2*zs))))/8;
    const root=solve(x=>{
        const s=sqrt(x*hypot(m,x)/(2*p));
        const f=y=>Math.log1p(4*x*x/(y*y));
        return f(s)/4-f(mw)-.09*f(.6*s);
    });
    // Precompute the two reference branches. Common weights cancel from w.
    const ref=[], moment=[], weight=[];
    let twist=0;
    for(let i=0;i<n;i++){
        const y=(i+.5)/n,e=hypot(m,y),u=hypot(e-.6,2*d),t=hypot(e+.6,2*d);
        ref.push(u,t);moment.push((e-.6)**2,(e+.6)**2);weight.push(y*y/u,y*y/t);
        twist+=y*y*(1-y*y/(3*e*e))*(.5/e-(1-(4*d*d+.36-e*e)/(u*t))/(2*(u+t)));
    }
    function excess(x){
        let total=0;
        for(let i=0;i<ref.length;i++)total+=weight[i]*(sqrt(moment[i]+4*x*x)-ref[i])**2;
        return total;
    }
    function pressure(a){
        const h=excess(a), b=d+solve(y=>h-excess(y+d)), count=n===16384?64:128;
        let num=0,den=0;
        for(let i=0;i<count;i++){
            const t=PI*(i+.5)/count, x=(b+a)/2+Math.cos(t)*(b-a)/2;
            const y=1-excess(x)/h, w=Math.sin(t)/sqrt(y);
            num+=(2*y-1)*w;den+=w;
        }
        return num/den;
    }
    return [m,v,sqrt(.36-m*m),mw,d,2*d,om,zt,sqrt(zs/zt),.6*d*sqrt(2*zs),
        d*sqrt(2*zs),alpha,-m*alpha*alpha/4,all,2.2404/(-v)**.25,2.2404/(-all)**.25,4*d,screen,combined,
        average(screen)/4-average(combined)-.09*average(.6*d*sqrt(2*zs)),
        energy(8,6.25),energy(12,6.25),energy(16,6.25),energy(16,3.125),screened,root,pressure(.95*d),pressure(.5*d),twist/(2*n*p*d*d)];
}
for(const n of [16384,65536]) console.log(n,...verify(n));
