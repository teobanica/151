// GPU enumeration of the coarse rank-profile inequalities, before geometric tests.
// CUDA 12.9. Example: nvcc -O3 -std=c++17 -arch=sm_86 budgets.cu -o budgets
#include <cuda_runtime.h>
#include <stdio.h>
#include <stdlib.h>
static void check(cudaError_t e) {
    if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e));exit(1);}
}
constexpr int N = 5*7*15*29*8*7;
__global__ void scan(unsigned int *counts) {
    int i=blockDim.x*blockIdx.x+threadIdx.x;
    if(i>=N)return;
    int r=i%7; i/=7;
    int ell=i%8; i/=8;
    int a=i%29; i/=29;
    int u=i%15; i/=15;
    int g=i%7; i/=7;
    int B=10+i, C=B-u;
    if(a>2*u || ell<r || 2*ell>C)return;
    int m=36-g-a;
    const int bound[7]={0,3,7,15,20,25,33};
    int cap=min(m,bound[r]);
    if(g){
        int R=max(0,5-a/g);
        if(ell<R)return;
        if(ell==R)cap=min(cap,3*ell);
    }
    if(2*(m+2*ell+5*r-cap)<=7*C) atomicAdd(counts+7*i+r,1u);
}
int main(){
    cudaDeviceProp prop;check(cudaGetDeviceProperties(&prop,0));
    int ver;check(cudaRuntimeGetVersion(&ver));
    printf("%s CUDA %d\n",prop.name,ver);
    unsigned int *d,h[35];
    check(cudaMalloc(&d,sizeof(h)));check(cudaMemset(d,0,sizeof(h)));
    scan<<<(N+127)/128,128>>>(d);check(cudaGetLastError());
    check(cudaMemcpy(h,d,sizeof(h),cudaMemcpyDeviceToHost));check(cudaFree(d));
    printf("B r0 r1 r2 r3 r4 r5 r6\n");
    for(int b=0;b<5;b++){
        printf("%d",10+b);
        for(int r=0;r<7;r++)printf(" %u",h[7*b+r]);
        printf("\n");
    }
}
