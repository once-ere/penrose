// VD07. Search the entire integer lattice within the stationary-point bounds.
// In this finite grid the common denominator clears every possible minimum.
// For fixed X optimize Y exactly by comparing the two nearest lattice points.
function selectVacuum(a,b,k,p,q) {
  const delta = a*b-k*k, d = a*b*delta;
  if (!(a>0 && b>0 && delta>0)) throw Error("unstable form");
  const xmax = Math.max(0,p*d/a,(b*p-k*q)*a*b);
  let best = Infinity, pair;
  for (let x=0; x<=xmax; ++x) {
    const y0 = Math.max(0,Math.floor((q*d-k*x)/b));
    for (const y of [y0,y0+1]) {
      const value = a*x*x+b*y*y+2*k*x*y-2*d*(p*x+q*y);
      if (!Number.isSafeInteger(value)) throw Error("grid overflow");
      if (value < best) { best = value; pair = [x,y]; }
    }
  }
  const [x,y] = pair;
  return [x,y,d,Number(x>0)+Number(y>0),(x?3:1)*(y?2:1)];
}
for (const [a,b,k] of [[1,1,0],[2,3,-2],[2,3,-1],[2,3,0],[2,3,1],[2,3,2]]) {
  for (let p=-3;p<=3;++p) for (let q=-3;q<=3;++q) {
    console.log([a,b,k,p,q,...selectVacuum(a,b,k,p,q)].join(","));
  }
}
