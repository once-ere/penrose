/* AC01 to AC04. Enumerate both angles directly in sixths of turns. */
#include <stdio.h>
int sector(int a, int b) {
    int x = a+a+b;
    while(x<0) x+=6;
    return x%6;
}
int order(int k) {
    int n=0;
    for(int u=0;u<6;u++) for(int v=0;v<6;v++)
        if((3*u)%6==0 && (2*u+2*v)%6==0 && (k*(u-v))%6==0) ++n;
    return n;
}
/* Expanded polynomial on the integer mesh, scaled by 512. */
int energy(int i,int j,int k) {
    return 1024-128*(i+j)+8*(i*i+j*j)+k*(i*i*j+i*j*j);
}
int main(void) {
    for(int a=-6;a<=6;a++) for(int b=-6;b<=6;b++) {
        int r=sector(a,b);
        printf("Q,%d,%d,%d,%d\n",a,b,r,order(r));
    }
    for(int k=0;k<=4;k+=4) for(int i=0;i<=16;i++) for(int j=0;j<=16;j++)
        printf("V,%d,%d,%d,%d\n",k,i,j,energy(i,j,k));
    return 0;
}
