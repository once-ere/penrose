/* Independent midpoint sums in long double. Mass and cutoff are fixed.
   Column order follows the calculation in verify, for both resolutions. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
static const long double M=0.3656043945143L, mu=0.6L;
static long double pi, w2, screen, f2;
static long double average(long double s) {return log1pl(4*f2/s)/(4*f2);}
static long double coupling(long double d) {
    long double p=2*.539903L*d*d;
    return 3+(average(screen)/4-average(w2+p)-.09L*average(.36L*(p+screen)))/8;
}
static long double solve(int n,long double m,int screened) {
    long double left=.001L,right=.2L;
    for(int j=0;j<54;j++){
        long double d=(left+right)/2,sum=0;
        for(int i=n;i>0;i--){
            long double k=(i-.5L)/n,e=hypotl(k,m);
            sum+=k*k*(1/hypotl(e-mu,2*d)+1/hypotl(e+mu,2*d));
        }
        if(2*sum*(screened?coupling(d):3.155906L)>n*pi*pi) left=d;
        else right=d;
    }
    return (left+right)/2;
}
static void verify(int n){
    long double d=solve(n,M,0),r=solve(n,0,0),s=solve(n,M,1);
    long double slope=0,z=0,chi=0,A=0,B=0,vac=0;
    for(int i=0;i<n;i++){
        long double k=(i+.5L)/n,e=hypotl(k,M),k2=k*k;
        long double x=e-mu,y=-e-mu,a=hypotl(x,2*d),b=hypotl(y,2*d);
        long double l=1/(4*a*(x*x+3*d*d)),h=1/(4*b*(y*y+3*d*d));
        slope+=k2*(x/a-y/b)/e;
        A+=k2*(l+h); B+=k2*(l*x+h*y);
        chi+=k2*(1/(a*a*a)+1/(b*b*b));
        z+=k2*(1-k2/(3*e*e))*(1/e-(a*b-x*y-4*d*d)/(a*b*(a+b)));
        vac+=k2*w2/(sqrtl(k2+w2)+k);
    }
    long double t=1/(2*pi*pi*n);
    printf("%d",n);
    const long double data[]={d,r,5.L/6-slope/n,s,coupling(s),z*t/(2*d*d),chi*8*d*d*t,A*t,B*t,vac*2*t};
    for(int j=0;j<10;j++)printf(" %.16Lg",data[j]);
    puts("");
}
int main(void){
    pi=acosl(-1);
    f2=mu*mu-M*M; screen=mu*sqrtl(f2)/(2*pi*pi);
    w2=M*M*(asinhl(1/M)-1/hypotl(M,1))/(2*pi*pi);
    verify(4096);verify(16384);
    return 0;
}
