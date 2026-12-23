// AC01 to AC04. Find a representative by subtracting spinor weights.
function sector(a,b) {
  for(let r=0;r<6;r++) if((b+r)%2===0 && (a-b-2*r)%3===0) return r;
  throw new Error("No representative");
}
// The greatest common divisor gives the number of surviving powers.
function order(k) {
  let x=6,y=Math.abs(k);
  while(y) [x,y]=[y,x%y];
  return x;
}
// Powers of two in the denominator give exact binary values on this grid.
function energy(i,j,k) {
  const x=i/8,y=j/8;
  return 512*((x-1)**2+(y-1)**2+k*x*y*(x+y));
}
for(let a=-6;a<=6;a++) for(let b=-6;b<=6;b++){
  const r=sector(a,b);
  console.log(["Q",a,b,r,order(r)].join(","));
}
for(const k of [0,4]) for(let i=0;i<=16;i++) for(let j=0;j<=16;j++)
  console.log(["V",k,i,j,energy(i,j,k)].join(","));
