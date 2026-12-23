/* Sharp momentum cutoff set to one. Solve the vacuum and pairing equations
   by nested brackets, using long doubles for the accumulated sums. */
#include <stdio.h>
#include <math.h>
/* The smallest generalized eigenvalue is the first value at which
   H - energy S ceases to be positive definite. Test by symmetric elimination. */
static double binding(int size,double beta,double mass){
    double lo=-1.,hi=0.,t[16],a[16][16];
    for(int i=0;i<size;i++) t[i]=pow(250.,(double)i/(size-1));
    for(int step=0;step<49;step++){
        const double e=(lo+hi)/2;
        for(int i=0;i<size;i++)for(int j=0;j<size;j++){
            const double s=t[i]+t[j], r=s+mass;
            a[i][j]=2*(t[i]*t[j]-e-s)/(s*s*s)+2*beta/(r*r);
        }
        int k=0;
        for(;k<size&&a[k][k]>0.;k++)
            for(int i=k+1;i<size;i++)for(int j=k+1;j<size;j++)
                a[i][j]-=a[i][k]*a[k][j]/a[k][k];
        if(k<size) hi=e; else lo=e;
    }
    return (lo+hi)/2;
}
static double angular(double k,double m){return log1p(4*k*k/(m*m))/(4*k*k);}
/* Momentum sum of the excess over the stationary grand potential. */
static double excess(int n,double m,double d,double y){
    long double sum=0;
    for(int i=0;i<n;i++){
        double k=(i+.5)/n;
        for(int j=-1;j<=1;j+=2){
            double x=hypot(m,k)+.6*j, r=hypot(x,2*d);
            double delta=4*(y*y-d*d)/(hypot(x,2*y)+r);
            sum+=k*k*delta*delta/r;
        }
    }
    return sum;
}
static double pressure(int n,double m,double d,double a){
    double h=excess(n,m,d,a),l=d,r=2*d;
    for(int i=0;i<54;i++){
        double x=(l+r)/2;
        if(excess(n,m,d,x)>h)r=x;else l=x;
    }
    int count=n==16384?64:128;
    double num=0,den=0;
    for(int i=0;i<count;i++){
        double t=acos(-1.)*(i+.5)/count, x=a+(r-a)*pow(sin(t/2),2);
        double p=sqrt(1-excess(n,m,d,x)/h);
        num+=sin(t)*p;den+=sin(t)/p;
    }
    return 2*num/den-1;
}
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
    const double kf=sqrt(.36-m*m),screen=sqrt(.6*kf/(2*pi*pi));
    const double mw=m*sqrt(factor*vec),combined=hypot(mw,d*sqrt(2*zs));
    const double energy=m*alpha*alpha/4, mass=2*mw/(m*alpha);
    /* Combine two independent squared masses only in the dense example. */
    const double screened=(angular(kf,screen)/4-angular(kf,combined)
                         -.09*angular(kf,hypot(.6*screen,.6*d*sqrt(2*zs))))/8;
    a=.001;b=.1;
    for(int j=0;j<54;j++){
        double x=(a+b)/2,s=sqrt(x*hypot(m,x)/(2*pi*pi));
        if(angular(x,s)/4>angular(x,mw)+.09*angular(x,.6*s))a=x;else b=x;
    }
    long double twist=0;
    for(int i=0;i<n;i++){
        double k=(i+.5)/n,e=hypot(k,m),u=hypot(e-.6,2*d),t=hypot(e+.6,2*d);
        double mix=(1-(4*d*d+.36-e*e)/(u*t))/2;
        twist+=k*k*(1-k*k/(3*e*e))*(.5/e-mix/(u+t));
    }
    const double values[]={m,v,sqrt(.36-m*m),m*sqrt(factor*vec),d,2*d,
        d*d/g-2*factor*omega,factor*zt,sqrt(zs/(factor*zt)),.6*d*sqrt(2*zs),
        d*sqrt(2*zs),alpha,-m*alpha*alpha/4,all,2.2404/pow(-v,.25),2.2404/pow(-all,.25),4*d,
        screen,combined,angular(kf,screen)/4-angular(kf,combined)-.09*angular(kf,.6*d*sqrt(2*zs)),
        energy*binding(8,6.25,mass),energy*binding(12,6.25,mass),
        energy*binding(16,6.25,mass),energy*binding(16,3.125,mass),screened,a,
        pressure(n,m,d,.95*d),pressure(n,m,d,.5*d),factor*twist/(d*d)};
    printf("%d",n);
    for(int i=0;i<29;i++) printf(" %.16g",values[i]);
    puts("");
}
int main(void){verify(16384);verify(65536);return 0;}
