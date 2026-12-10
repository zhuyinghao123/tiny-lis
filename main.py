import os
from bisect import*
e=os.environ.get
I=e('MAKEFUN_INPUT_DIR','/input')+'/'
O=e('MAKEFUN_OUTPUT_DIR','/output')+'/'
f=os.listdir(I)[0]
a=[*map(int,open(I+f).read().split())]
t,k,o=a[0],1,[]
for _ in range(t):
 n=a[k];k+=1;d=[]
 for v in a[k:k+n]:
  j=bisect_left(d,v);d[j:j+1]=[v]
 k+=n;o.append(str(len(d)))
open(O+f[:-2]+'out','w').write('\n'.join(o)+'\n')
