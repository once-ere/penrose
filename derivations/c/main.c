/* Sharp momentum cutoff set to one. Solve the vacuum and pairing equations
   by nested brackets, using long doubles for the accumulated sums. */
#include <stdio.h>
#include <math.h>
static void verify(int n) {
    const double pi=acos(-1.), g=3.155906, h=1./n, factor=h/(2*pi*pi);
    double a=0., b=1., m=0.,d=0.;
    for (int step=0;step<55;step++){
        m=(a+b)/2;
        if (hypot(1,m)-m*m*asinh(1/m)>5./6.) a=m; else b=m;
    }
    long double vac=0, vec=0,omega=0,zt=0;
    for(int i=0;i<n;i++) {
        const double k=h*(i+.5), e=hypot(m,k);
        vac+=k*k*(e-k);
        vec+=k*k/(e*e*e);
    }
    a=0.;b=1.;
    for(int step=0;step<55;step++){
        d=(a+b)/2;
        long double total=0;
        for(int i=0;i<n;i++) {
            const double k=h*(i+.5), e=hypot(m,k);
            total+=k*k*(1/hypot(e+.6,2*d)+1/hypot(e-.6,2*d));
        }
        if (4*factor*total>1/g) a=d; else b=d;
    }
    for(int i=0;i<n;i++) {
        const double k=h*(i+.5), e=hypot(m,k);
        for(int s=-1;s<=1;s+=2) {
            const double r=e+.6*s, x=hypot(r,2*d);
            omega+=k*k*(x-fabs(r));
            zt+=k*k/(x*x*x);
        }
    }
    const double v=m*m/(2.4*pi*pi)-4*factor*vac, all=v-62/(16*pi*pi);
    const double alpha=.04/pi, zs=.539903;
    const double values[]={m,v,sqrt(.36-m*m),m*sqrt(factor*vec),d,2*d,
        d*d/g-2*factor*omega,factor*zt,sqrt(zs/(factor*zt)),.6*d*sqrt(2*zs),
        d*sqrt(2*zs),alpha,-m*alpha*alpha/4,all,2.2404/pow(-v,.25),2.2404/pow(-all,.25),4*d};
    printf("%d",n);
    for(int i=0;i<17;i++) printf(" %.16g",values[i]);
    puts("");
}
int main(void){verify(16384);verify(65536);return 0;}
