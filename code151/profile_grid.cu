// Compare the integer filters of Section 9, before the geometric exclusions.
// One thread per (g,u,a,ell,j,v) and direct summation in (s,r,t).
#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
void check(cudaError_t e){if(e!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(e)); exit(1);}}
constexpr int total=7*9*17*8*37*15;
__global__ void test(int budget,unsigned *count){
 int x=blockDim.x*blockIdx.x+threadIdx.x;
 if(x>=total)return;
 int v=x%15;x/=15; int j=x%37;x/=37;
 int l=x%8;x/=8; int a=x%17;x/=17; int u=x%9;int g=x/9;
 int C=budget-u,m=36-g-a;
 if(C<6||v>C||a>2*u||a<u+(u>0)||2*l>C||j>m)return;
 int R=g?max(0,5-min(a/g,a/2)):-1;
 if(l<R||(g==2 && a>=4 && 2*(5-l)==a))return;
 const int B[8]={0,3,7,14,20,25,33,36};
 if(j>B[l]||(R==l&&j>3*l))return;
 int Q=(j>=1)+(j>=2)+(j>=4)+(j>=5)+(j>=9)+(j>=11);
 if(g==0&&a==0&&j==m-1)return;
 unsigned sum=0;
 for(int s=max(0,j-2*v);s<=j-v;s++)for(int r=0;r<=l;r++){
  if(r>s||s>B[r]||(l==R&&s>3*r))continue;
  int p=max(Q,v+2*r);
  for(int t=p;t<=C;t++){
   int L=m-3*C+2*l+2*t;
   if(2*(L-j-t+p)>C-t)continue;
   if(!t&&6*L>C)continue;
   if(t==1&&3*(L-j)>C+1-2*p)continue;
   if(l==R&&2*j>3*t)continue;
   if(!l&&!g&&!a&&L>1&&L>t)continue;
   if(j<m&&t==C&&t==v+2*r)continue;
   if(j==m&&t!=C)continue;
   ++sum;
  }
 }
 if(sum)atomicAdd(&count[8*g+l],sum);
}
int main(){
 int runtime;cudaDeviceProp dev;check(cudaGetDeviceProperties(&dev,0));check(cudaRuntimeGetVersion(&runtime));
 printf("%s CUDA %d\n",dev.name,runtime); printf("budget g l0 l1 l2 l3 l4 l5 l6 l7\n");
 unsigned *d,h[56];check(cudaMalloc(&d,sizeof(h)));
 for(int b=12;b<=14;b++){
   check(cudaMemset(d,0,sizeof(h)));
   test<<<(total+127)/128,128>>>(b,d); check(cudaGetLastError());
   check(cudaMemcpy(h,d,sizeof(h),cudaMemcpyDeviceToHost));
   for(int g=0;g<=6;g++){
    printf("%d %d",b,g);for(int i=0;i<8;i++)printf(" %u",h[g*8+i]);
    printf("\n");
   }
 }
 check(cudaFree(d));
}
