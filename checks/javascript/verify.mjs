// BigInt fractions. Equality uses exact cross products.
import {readFileSync} from 'node:fs';
function rational(a,b) {
  if(b===0n)throw Error("zero denominator");
  let m=a,n=b;
  while(n!==0n)[m,n]=[n,m%n];
  return [a/m,b/m];
}
function verify(program) {
  const v=[[0n,1n]],checks=new Map();
  for(const line of readFileSync(program,"utf8").trim().split("\n")){
    const [op,i,j,k]=line.split(" ").map(Number);
    if(op===0){v.push([BigInt(i),1n]);continue}
    const [a,b]=v[i],[c,d]=v[j];
    switch(op){
      case 1:v.push(rational(a*d+b*c,b*d));break;
      case 2:v.push(rational(a*d-b*c,b*d));break;
      case 3:v.push(rational(a*c,b*d));break;
      case 4:v.push(rational(a*d,b*c));break;
      case 5:case 6:
        if((a*d===b*c)!==(op===5))throw Error("case "+k);
        checks.set(k,(checks.get(k)||0)+1);v.push([0n,1n]);break;
      default:throw Error("bad operation");
    }
  }
  for(const [k,c] of checks)console.log(k,c)
}
verify(process.argv[2]);
