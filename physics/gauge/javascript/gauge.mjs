// Each angle is an integer number of sixths of a complete turn.
const mod = x => (x % 6 + 6) % 6;
function gauge(a,b,j,k) {
    const r=mod(2*a+b);
    const order = new Set(Array.from({length:6},(_,i)=>mod(r*i))).size;
    const [s,t]=[[3,0],[2,2]].map(([x,y])=>mod(j*x+k*y));
    // Determine the two numerator coefficients by evaluating the adjugate
    // of z I + D at z=0 and z=1, where D is four times the mass matrix.
    const numerator=z=>a*((4+z)*a-4*b)+b*((13+z)*b-4*a);
    return [r,mod(-2*a-b),order,mod(j*a+k*b),s,t,Number(s===0&&t===0),
        numerator(1)-numerator(0),numerator(0),13*4-4*4];
}
for (let a=-3;a<=3;a++) for(let b=-3;b<=3;b++)
for(let j=0;j<6;j++) for(let k=0;k<6;k++)
    console.log([a,b,j,k,...gauge(a,b,j,k)].join(','));
