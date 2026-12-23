/* Independent thermodynamic derivatives using the exponential expression
   for the hyperbolic cotangent. Plain double arguments, long double sums. */
#include <math.h>
#include <stdio.h>
typedef struct { long double pressure, number, energy, gap, slope; } State;
static State state(long double u) {
    const long double pi=acosl(-1.L), inv=1/(pi*pi), k=sqrtl(u*u-225);
    const long double d=u*k*inv, q=500*logl(9)/(u*k), t=expl(-2*q);
    const long double h=2*t/(1-t), gap=2*sqrtl(t)/(1-t);
    const long double dp=(k+u*u/k)*inv, dpp=(3*u/k-u*u*u/(k*k*k))*inv;
    const long double f=h+4*q*t/((1-t)*(1-t));
    const long double df=8*q*q*t*(1+t)/(d*powl(1-t,3));
    const long double freep=inv*(u*k*(2*k*k-675)+151875*logl((u+k)/15))/12;
    const long double p=freep+d*h, n=2*k*k*k*inv/3+dp*f;
    return (State){p,n,(u+15)*n-p,gap,2*d+dp*dp*df+dpp*f};
}
static void verify(double mu) {
    const State x=state(mu);
    printf("%.1f %.16Lg %.16Lg %.16Lg %.16Lg %.16Lg %.16Lg %.16Lg\n",mu,
        x.pressure,x.number,x.energy,x.gap,cbrtl(state(25).number/x.number),
        x.pressure/x.energy,x.number/((mu+15)*x.slope));
}
int main(void) {
    for(int j=0;j<=30;j++) verify(25.-j/10.);
    return 0;
}
