// One thread per choice of unfixed coordinates. Nullity of a restricted
// Jacobian equals k minus rank of the kernel restricted to its frozen rows.
#include <cuda_runtime.h>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <cassert>
#define GPU(x) do{auto e=(x);if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}}while(0)
constexpr int p=101, N=25, R=11, width=12, total=1<<N;
__constant__ int K[N][R], inv[p];
__global__ void count_all(int r,unsigned *hist) {
    unsigned j=blockIdx.x*blockDim.x+threadIdx.x;
    if(j>=total)return;
    unsigned frozen=(total-1)^j;
    int mat[R][R],used=0,rank=0;
    while(frozen && rank<r){
        int t=__ffs(frozen)-1;
        frozen &= frozen-1;
        int v[R];
        for(int a=0;a<r;a++)v[a]=K[t][a];
        for(int a=0;a<r;a++)if(v[a]){
            if((used>>a)&1){
                for(int b=a+1;b<r;b++)v[b]=(v[b]+(p-v[a])*mat[a][b])%p;
            }else{
                used|=1<<a;
                ++rank;
                for(int b=a+1;b<r;b++)mat[a][b]=v[b]*inv[v[a]]%p;
                break;
            }
        }
    }
    atomicAdd(hist+__popc(j)*width+r-rank,1u);
}
int main(int argc,char **argv){
    std::ifstream in(argc>1?argv[1]:"kernel25.txt");
    int q,root,n; if(!(in>>q>>root>>n)||q!=p||n!=3)return 2;
    cudaDeviceProp dev;GPU(cudaGetDeviceProperties(&dev,0));
    int invs[p]={0,1};for(int i=2;i<p;i++)invs[i]=p-p/i*invs[p%i]%p;
    GPU(cudaMemcpyToSymbol(inv,invs,sizeof(invs)));
    unsigned host[26][width],*d;
    GPU(cudaMalloc(&d,sizeof(host)));
    printf("backend=cuda fallback=false device=%s compute=%d.%d runtime=%d blocks=%d threads=128\n",dev.name,dev.major,dev.minor,CUDART_VERSION,total/128);
    for(int c=0;c<n;c++){
        int tag,r,k[N][R]={};in>>tag>>r;
        if(!in||tag!=c||r<1||r>R)return 3;
        for(auto &row:k)for(int b=0;b<r;b++)if(!(in>>row[b])||row[b]<0||row[b]>=p)return 4;
        GPU(cudaMemcpyToSymbol(K,k,sizeof(k)));GPU(cudaMemset(d,0,sizeof(host)));
        auto begin=std::chrono::steady_clock::now();
        count_all<<<total/128,128>>>(r,d);GPU(cudaGetLastError());GPU(cudaDeviceSynchronize());
        double sec=std::chrono::duration<double>(std::chrono::steady_clock::now()-begin).count();
        GPU(cudaMemcpy(host,d,sizeof(host),cudaMemcpyDeviceToHost));
        unsigned all=0,bad=0,tight=0;
        for(int m=0;m<=N;m++)for(int u=0;u<=r;u++)if(host[m][u]){
            unsigned v=host[m][u]; all+=v;if(2*u>m)bad+=v;if(m && 2*u==m)tight+=v;
            printf("bin %d %d %d %u\n",c,m,u,v);
        }
        printf("model=%d prime=%d root=%d subsets=%u strict_violations=%u tight_nonempty=%u seconds=%.6f\n",c,p,root,all,bad,tight,sec);
        if(all!=total)return 5;
    }
    GPU(cudaFree(d));
}
