/* VD07. Treat each active constraint explicitly on the stated integer grid. */
#include <stdio.h>
#include <stdlib.h>
typedef struct { long long x,y,d,rank,order; } Result;
static Result selectVacuum(long long a, long long b, long long k,
                           long long p, long long q) {
    const long long delta=a*b-k*k, d=a*b*delta;
    if (a<=0 || b<=0 || delta<=0) abort();
    if (p<=0 && q<=0) return (Result){0,0,d,0,1};
    /* The slope towards the other scalar must be nonnegative. */
    if (p>0 && k*p>=a*q) return (Result){p*(d/a),0,d,1,3};
    if (q>0 && k*q>=b*p) return (Result){0,q*(d/b),d,1,2};
    return (Result){(b*p-k*q)*a*b,(a*q-k*p)*a*b,d,2,6};
}
int main(void) {
    for (int row=0;row<6;++row) {
        int a=row?2:1, b=row?3:1, k=row?row-3:0;
        for (int p=-3;p<=3;++p) for (int q=-3;q<=3;++q) {
            Result m=selectVacuum(a,b,k,p,q);
            printf("%d,%d,%d,%d,%d,%lld,%lld,%lld,%lld,%lld\n",a,b,k,p,q,
                   m.x,m.y,m.d,m.rank,m.order);
        }
    }
    return 0;
}
