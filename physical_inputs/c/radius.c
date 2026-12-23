/* Check the five radial evaluations in extended precision. The rational
   residual tests belong to the Python and Wolfram programs. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
static long double coeff[4][611];
static void verify(int n) {
    const long double points[]={.60L,.605466L,.605472L,.8L,.83L};
    for(int j=0;j<5;j++){
        long double s=points[j],t=s*s,r=6*s/(1-t),u=0,v=0,du=0,dv=0;
        for(int k=610;k>=0;k--){
            du=t*du+u; dv=t*dv+v;
            u=t*u+coeff[2*n][k]; v=t*v+coeff[2*n+1][k];
        }
        long double a=2*t*(1-t)/(1+t);
        printf("%.17Lg %.17Lg %.17Lg %.17Lg %.17Lg\n",r,r*u,u+a*du,v,r*a*dv);
    }
}
int main(void) {
    for(int k=0;k<=610;k++)for(int j=0;j<4;j++){
        if(scanf("%Lf",&coeff[j][k])!=1)return 1;
        coeff[j][k]/=1e65L;
    }
    verify(0);verify(1);return 0;
}
