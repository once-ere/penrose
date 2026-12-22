// Exact rational arithmetic with signed overflow trapping, including release mode.
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
typedef struct { __int128 n,d; } Q;
static Q reduce(__int128 n,__int128 d) {
    if (!d) {fprintf(stderr,"failure at %d\n",__LINE__);exit(2);}
    if (d<0) {n=-n;d=-d;}
    __int128 a=n<0?-n:n,b=d;
    while (b) {__int128 r=a%b;a=b;b=r;}
    return (Q){n/a,d/a};
}
static void verify(const char *program) {
    FILE *f=fopen(program,"r"); if(!f){fprintf(stderr,"failure at %d\n",__LINE__);exit(2);}
    int count[4096]={0},op,i,j,k;size_t len=1,cap=1024;
    Q *v=calloc(cap,sizeof *v);if(!v){fprintf(stderr,"failure at %d\n",__LINE__);exit(2);}v[0].d=1;
    while(fscanf(f,"%d%d%d%d",&op,&i,&j,&k)==4) {
        if(k<0||(op>=5&&k==0)||k>=4096){fprintf(stderr,"failure at %d\n",__LINE__);exit(2);}
        if(len==cap){cap*=2;v=realloc(v,cap*sizeof *v);if(!v){fprintf(stderr,"failure at %d\n",__LINE__);exit(2);}}
        Q r={i,1};
        if(op) {
            if((size_t)i>=len||(size_t)j>=len){fprintf(stderr,"failure at %d\n",__LINE__);exit(2);}
            Q a=v[i],b=v[j];
            switch(op) {
            case 1:case 2:r=reduce(a.n*b.d+(op==1?1:-1)*b.n*a.d,a.d*b.d);break;
            case 3:r=reduce(a.n*b.n,a.d*b.d);break;
            case 4:r=reduce(a.n*b.d,a.d*b.n);break;
            case 5:case 6:
                if((a.n==b.n && a.d==b.d)!=(op==5)){fprintf(stderr,"case %d failed\n",k);exit(1);}
                count[k]++;r=(Q){0,1};break;
            default:{fprintf(stderr,"failure at %d\n",__LINE__);exit(2);}
            }
        }
        v[len++]=r;
    }
    if(!feof(f)||ferror(f))exit(2);
    free(v);fclose(f);
    for(int t=1;t<4096;t++)if(count[t])printf("%d %d\n",t,count[t]);
}
int main(int argc,char **argv){if(argc!=2)return 2;verify(argv[1]);return 0;}
