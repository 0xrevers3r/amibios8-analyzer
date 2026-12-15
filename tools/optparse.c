#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
static unsigned char *data; static int n;
static int c_cost[510], p_cost[14];
static int *head, *prevv;
static unsigned hash3(int p){ return ((data[p]<<16)^(data[p+1]<<8)^data[p+2]) & 0xFFFF; }
int main(int argc,char**argv){
    FILE*f=fopen(argv[1],"rb"); fseek(f,0,SEEK_END); n=ftell(f); fseek(f,0,SEEK_SET);
    data=malloc(n); fread(data,1,n,f); fclose(f);
    f=fopen(argv[2],"r");
    for(int i=0;i<510;i++) fscanf(f,"%d",&c_cost[i]);
    for(int i=0;i<14;i++) fscanf(f,"%d",&p_cost[i]);
    fclose(f);
    int *cost=malloc((n+1)*sizeof(int));
    int *choice_prev=malloc((n+1)*sizeof(int));
    short *choice_sym=malloc((n+1)*sizeof(short));
    short *choice_dist=malloc((n+1)*sizeof(short));
    for(int i=0;i<=n;i++) cost[i]=INT_MAX/2;
    cost[0]=0;
    head=malloc(65536*sizeof(int)); for(int i=0;i<65536;i++) head[i]=-1;
    prevv=malloc(n*sizeof(int));
    for(int pos=0;pos<n;pos++){
        if(cost[pos]<INT_MAX/4){
            int c=cost[pos]+c_cost[data[pos]];
            if(c<cost[pos+1]){cost[pos+1]=c;choice_prev[pos+1]=pos;choice_sym[pos+1]=data[pos];choice_dist[pos+1]=0;}
            if(pos+2<n){
                int cand=head[hash3(pos)]; int tried=0;
                int seen_len[257]={0};
                while(cand>=0 && tried<128){
                    int dist=pos-cand-1;
                    if(dist>=8192) break;
                    int len=0;
                    while(pos+len<n && len<256 && data[cand+len]==data[pos+len]) len++;
                    if(len>=3 && !seen_len[len]){
                        seen_len[len]=1;
                        int p = dist==0?0:32-__builtin_clz(dist);
                        int ebits = p?p-1:0;
                        int base=cost[pos]+p_cost[p]+ebits;
                        for(int l=3;l<=len;l++){
                            int sym=256+l-3;
                            int cc=base+c_cost[sym];
                            if(cc<cost[pos+l]){cost[pos+l]=cc;choice_prev[pos+l]=pos;choice_sym[pos+l]=sym;choice_dist[pos+l]=dist;}
                        }
                    }
                    cand=prevv[cand]; tried++;
                }
            }
        }
        if(pos+2<n){ unsigned h=hash3(pos); prevv[pos]=head[h]; head[h]=pos; }
    }
    // backtrack
    int cap=300000, cnt=0;
    short *syms=malloc(cap*sizeof(short)); short *dists=malloc(cap*sizeof(short));
    int pos=n;
    while(pos>0){
        syms[cnt]=choice_sym[pos]; dists[cnt]=choice_dist[pos]; cnt++;
        pos=choice_prev[pos];
    }
    f=fopen(argv[3],"wb");
    for(int i=cnt-1;i>=0;i--){ fwrite(&syms[i],2,1,f); fwrite(&dists[i],2,1,f); }
    fclose(f);
    fprintf(stderr,"symbols %d cost %d\n",cnt,cost[n]);
    return 0;
}
