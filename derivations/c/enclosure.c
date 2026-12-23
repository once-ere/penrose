/* Compute the first two moments of the radial Hamiltonian using
   ordered pairs of exponential basis functions and exact primitives. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
static void verify(double beta, double rate){
    FILE *in=fopen("build/trial.txt","r");
    if(!in) exit(EXIT_FAILURE);
    long double a[20],c[20];
    for(int j=0;j<(beta==3.125?20:40);++j){
        if(fscanf(in,"%Lf%Lf",a+j%20,c+j%20)!=2) exit(EXIT_FAILURE);
        a[j%20]/=10000; c[j%20]/=1.e12L;
    }
    fclose(in);
    long double norm=0,mean=0,second=0,r=rate,v=2*beta;
    for(int i=0;i<20;++i) for(int j=0;j<20;++j){
        const long double t=a[i]+a[j],p=-a[i]*a[i],q=-a[j]*a[j];
        const long double m=2*(a[i]-1),n=2*(a[j]-1),w=c[i]*c[j];
        norm+=2*w/(t*t*t);
        /* Apply H to the right argument for the mean, to both for H squared. */
        mean+=w*(2*q/(t*t*t)+n/(t*t)+v/((t+r)*(t+r)));
        second+=w*(2*p*q/(t*t*t)+(p*n+m*q)/(t*t)+m*n/t+
           v*((p+q)/((t+r)*(t+r))+(m+n)/(t+r))+v*v/(t+2*r));
    }
    mean/=norm;
    long double var=second/norm-mean*mean;
    if(!(norm>0&&var>0&&mean<-.25L)) exit(EXIT_FAILURE);
    printf("%.8g %.8g %.17Lg %.17Lg %.17Lg\n",beta,rate,mean,var,mean-var/(-.25L-mean));
}
int main(void){
    for(int i=1;i<=2;i++) for(int j=0;j<2;j++) verify(i*3.125,(314644+j)/10000.);
    return EXIT_SUCCESS;
}
