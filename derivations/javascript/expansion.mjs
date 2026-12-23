// Integrate at the two Gauss points of each interval. Calculate the
// nonlinear force and the corrected stationary points independently.
import {readFileSync} from "node:fs";
const values=readFileSync("results/values-javascript.txt","utf8")
    .trim().split("\n").at(-1).trim().split(/\s+/).map(Number);
if (values[0]!==65536) throw Error("missing fine grid");
const mass=values[1], d0=values[5], zt=values[8];
function verify(n) {
    const terms=[];
    for(let j=0;j<n;j++) for(const sign of [-1,1]) {
        const k=(j+0.5+sign/Math.sqrt(12))/n;
        for(const branch of [-0.6,0.6]) {
            const b=Math.hypot(mass,k)+branch;
            terms.push([b*b,Math.hypot(b,2*d0),k*k/(4*Math.PI**2*n)]);
        }
    }
    function sums(d) {
        let u=0, s=0, diff=0;
        for(const [b,e0,w] of terms) {
            const e=Math.sqrt(b+4*d*d);
            u+=w*(e-e0)**2/e0;
            diff+=w*(1/e0-1/e);
            s+=w/e;
        }
        return [u/(16*zt*d0**4),d*diff/(4*zt*d0**3),-4*d*s];
    }
    function stationary(lambda) {
        // Secant method on the positive branch.
        const residual=d=>{
            const f=sums(d)[2];
            return d+3.155906*f-2*lambda*f**3;
        };
        let a=.058, b=.07;
        for(let j=0;j<15;j++) {
            const r=residual(b);
            if(Math.abs(r)<1e-15) return b;
            [a,b]=[b,b-r*(b-a)/(r-residual(a))];
        }
        throw Error("no stationary point");
    }
    console.log(n,...sums(.5*d0).slice(0,2),...sums(.95*d0).slice(0,2),
                ...[0,1,10].map(stationary));
}
verify(256);
verify(512);
