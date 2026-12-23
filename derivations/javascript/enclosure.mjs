// Form the residual directly before integration. Each term [c, n, a]
// represents c x^n exp(-a x) in the reduced radial Hilbert space.
import {readFileSync} from "node:fs";
const data=readFileSync("build/trial.txt","utf8").trim().split("\n")
    .map(line=>line.trim().split(/\s+/).map(Number));
if(data.length!==40)throw Error("Expected two trial states");
function inner(u,v){
    let total=0, correction=0;
    for(const [c,n,a] of u)for(const [d,m,b] of v){
        const term=c*d*(n+m===2?2:1)/(a+b)**(n+m+1)-correction;
        const next=total+term;
        correction=next-total-term;
        total=next;
    }
    return total;
}
function verify(beta,rate){
    const j=beta===3.125?0:20;
    const f=data.slice(j,j+20).map(([a,c])=>[c/1e12,1,a/1e4]);
    const image=f.flatMap(([c,,a])=>[[-c*a*a,1,a],[2*c*(a-1),0,a],[2*beta*c,0,a+rate]]);
    const norm=inner(f,f), mean=inner(f,image)/norm;
    const residual=image.concat(f.map(([c,n,a])=>[-mean*c,n,a]));
    const variance=inner(residual,residual)/norm;
    if(!(norm>0&&variance>0&&mean<-.25))throw Error("Trial state failed");
    console.log(beta,rate,mean,variance,mean-variance/(-.25-mean));
}
for(const beta of [3.125,6.25]) for(const rate of [31.4644,31.4645]) verify(beta,rate);
