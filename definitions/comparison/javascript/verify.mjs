// Form two full tables independently. Encode signed unit j by ±(1+j).
function table(triangles) {
  const entries = Array.from({length:8},()=>Array(8));
  for(let j=0;j<8;j++){
    entries[j][j]=-1;
    entries[j][0]=entries[0][j]=j+1;
  }
  for(const triple of triangles){
    for(let n=0;n<3;n++){
      const [a,b,c]=triple;
      entries[a][b]=1+c;
      entries[b][a]=-1-c;
      triple.push(triple.shift());
    }
  }
  return entries;
}
const origin=table([[1,2,3],[1,4,5],[2,4,6],[3,4,7],[1,7,6],[2,5,7],[3,6,5]]);
const later=table([[1,2,4],[2,3,5],[3,4,6],[4,5,7],[5,6,1],[6,7,2],[7,1,3]]);
const map=[1,2,3,5,4,7,-8,6];
function verify(left,right){
  const raw=later[left][right], a=map[left], b=map[right];
  const mapped=Math.sign(raw)*map[Math.abs(raw)-1];
  const result=Math.sign(a*b)*origin[Math.abs(a)-1][Math.abs(b)-1];
  if(mapped!==result) throw Error("Product mismatch");
  console.log(left,right,raw,mapped,result);
}
for(let i=0;i<8;i++) for(let j=0;j<8;j++) verify(i,j);
