import os;from bisect import*
f=os.listdir('/input')[0]
*a,=map(int,open('/input/'+f).read().split())
k=0;o='';d=[]
for x in a[1:]+[0]:
 if k:j=bisect_left(d,x);d[j:j+1]=x,;k-=1
 else:o+='%d\n'%len(d);d=[];k=x
open('/output/'+f[:-2]+'out','w').write(o[2:])
