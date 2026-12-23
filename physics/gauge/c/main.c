/* Exact sixth-turn characters for the two scalar condensates.
   The input ranges below bound the magnitude of every integer product. */
#include <stdio.h>

typedef struct { int entry[10]; } Result;
static int residue(int n) { return (n % 6 + 6) % 6; }

static Result gauge(int a,int b,int j,int k) {
    const int r=residue(2*a+b);
    int order=1;
    while(residue(order*r)!=0) ++order;
    const int p=residue(3*j), q=residue(2*j+2*k);
    /* D = 4 M^2. The last three quantities are the leading numerator,
       constant numerator and determinant of the scaled propagator. */
    const int d11=3*3+2*2, d12=2*2, d22=2*2;
    return (Result){{r,residue(-r),order,residue(a*j+b*k),p,q,
        p==0 && q==0, a*a+b*b,
        d22*a*a-2*d12*a*b+d11*b*b,d11*d22-d12*d12}};
}
int main(void){
    for(int a=-3;a<=3;++a) for(int b=-3;b<=3;++b)
    for(int j=0;j<6;++j) for(int k=0;k<6;++k) {
        Result out=gauge(a,b,j,k);
        printf("%d,%d,%d,%d",a,b,j,k);
        for(int i=0;i<10;++i) printf(",%d",out.entry[i]);
        putchar('\n');
    }
    return ferror(stdout);
}
