#include <stdint.h>
#include <string.h>
__declspec(dllexport) void repair(uint8_t *b){
 static uint32_t edc[256];
 static uint8_t fw[256],bw[256];
 if (!edc[1]) for(int i=0;i<256;i++){
  uint32_t v=i;
  for(int k=0;k<8;k++) v=(v>>1)^((v&1)?0xd8018001U:0);
  edc[i]=v;
  fw[i]=(2*i)^((i&128)?0x11d:0);
  bw[i^fw[i]]=i;
 }
 uint32_t c=0;
 for(int i=0;i<2064;i++) c=(c>>8)^edc[(c^b[i])&255];
 memcpy(b+2064,&c,4);
 for(int pass=0;pass<2;pass++){
  int n=pass?52:86,m=pass?43:24,step=pass?86:2,inc=pass?88:86,dst=pass?2248:2076;
  for(int j=0;j<n;j++){
   int k=j/2*step+(j&1);
   uint8_t a=0,z=0;
   for(int i=0;i<m;i++){
    uint8_t v=b[12+k];k+=inc;if(k>=m*n)k-=m*n;
    z^=v;a=fw[a^v];
   }
   a=bw[fw[a]^z];b[dst+j]=a;b[dst+n+j]=a^z;
  }
 }
}
