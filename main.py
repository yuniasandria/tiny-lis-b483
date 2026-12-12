from bisect import*
import os
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split());next(a);o=''
for n in a:
 t=[]
 for _ in range(n):j=bisect_left(t,x:=next(a));t[j:j+1]=[x]
 o+=f'{len(t)}\n'
open('/output/'+f[:-2]+'out','w').write(o)