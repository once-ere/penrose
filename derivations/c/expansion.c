/* Independently integrate the two roots by the composite 3/8 rule.
   Reuse the mass and time coefficient from the fine C benchmark. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
static double mass, d0, zt;
static double integral(int n, double d, int potential) {
    const double pi=acos(-1.);
    double result=0.;
    for(int i=1;i<=3*n;i++){
        const double k=(double)i/(3*n);
        const double weight=i==3*n ? 1 : (i%3==0 ? 2 : 3);
        for(int j=-1;j<=1;j+=2){
            const double b=sqrt(k*k+mass*mass)+j*0.6;
            const double e=hypot(b,2*d), base=hypot(b,2*d0);
            result+=weight*k*k*(potential ? (e-base)*(e-base)/base : 1./e);
        }
    }
    return result/(16*n*pi*pi);
}
/* The stationary function is divided by d on this positive interval. */
static double stationary(int n, double lambda){
    double lo=0.04,hi=0.08;
    for(int i=0;i<53;i++){
        double d=(lo+hi)/2., ratio=4*integral(n,d,0);
        if(1-3.155906*ratio+2*lambda*d*d*ratio*ratio*ratio>0) hi=d;
        else lo=d;
    }
    return (lo+hi)/2.;
}
static void verify(int n){
    printf("%d",n);
    for(int i=0;i<2;i++){
        const double x=i==0 ? 0.5 : 0.95;
        const double u=integral(n,d0*x,1)/(16*zt*pow(d0,4));
        const double grad=x*(integral(n,d0,0)-integral(n,d0*x,0))/(4*zt*d0*d0);
        printf(" %.16g %.16g",u,grad);
    }
    printf(" %.16g %.16g %.16g\n",stationary(n,0),stationary(n,1),stationary(n,10));
}
int main(void){
    FILE *input=fopen("results/values-c.txt","r");
    double row[30];
    if(!input) return EXIT_FAILURE;
    for(int i=0;i<60;i++) if(fscanf(input,"%lf",&row[i%30])!=1) return EXIT_FAILURE;
    fclose(input);
    if(row[0]!=65536) return EXIT_FAILURE;
    mass=row[1]; d0=row[5]; zt=row[8];
    verify(256); verify(512);
    return EXIT_SUCCESS;
}
