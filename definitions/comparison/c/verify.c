/* All values encode ±e_j by ±(j+1). Context rows follow the printed table. */
#include <stdio.h>
#include <stdlib.h>
static const int product[8][8] = {
    {1,2,3,4,5,6,7,8},{2,-1,4,-3,6,-5,-8,7},
    {3,-4,-1,2,7,8,-5,-6},{4,3,-2,-1,8,-7,6,-5},
    {5,-6,-7,-8,-1,2,3,4},{6,5,-8,7,-2,-1,-4,3},
    {7,8,5,-6,-3,4,-1,-2},{8,-7,6,5,-4,-3,2,-1}
};
static const int map[8]={1,2,3,5,4,7,-8,6};
static int sign(int x){return x<0?-1:1;}

/* On the imaginary units use cyclic offsets from the first factor. */
static int verify(int left,int right){
    int raw;
    if(!left || !right) raw=left+right+1;
    else if(left==right) raw=-1;
    else {
        const int offsets[7]={0,3,6,1,5,4,2};
        int d=(right-left+7)%7;
        int orientation=(d==1||d==2||d==4)?1:-1;
        raw=orientation*(2+(left-1+offsets[d])%7);
    }
    int a=map[left], b=map[right];
    int result=sign(a*b)*product[abs(a)-1][abs(b)-1];
    int mapped=sign(raw)*map[abs(raw)-1];
    printf("%d %d %d %d %d\n",left,right,raw,mapped,result);
    return result==mapped;
}
int main(void){
    for(int i=0;i<8;++i) for(int j=0;j<8;++j)
        if(!verify(i,j)) return EXIT_FAILURE;
    return EXIT_SUCCESS;
}
