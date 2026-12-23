// Sum in increasing powers to check the alternative Horner evaluations.
import {readFileSync} from 'node:fs';
const rows=readFileSync('build/rational.txt','utf8').trim().split('\n').map(r=>r.split(' ').map(x=>Number(x)/1e65));
function verify(n){
  for(const s of [.6,.605466,.605472,.8,.83]){
    const t=s*s,r=6*s/(1-t);
    let u=0,v=0,du=0,dv=0,p=1;
    for(let j=0;j<rows.length;j++){
      const a=p*rows[j][2*n],b=p*rows[j][2*n+1];
      u+=a; v+=b; du+=j*a; dv+=j*b;p*=t;
    }
    const factor=2*(1-t)/(1+t);
    console.log(r,r*u,u+factor*du,v,r*factor*dv);
  }
}
verify(0); verify(1);
