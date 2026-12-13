import os
f=os.listdir('/input')[0];a=open('/input/'+f).read().split();i=1;o=[]
for _ in[0]*int(a[0]):
 R,C=map(int,a[i:i+2]);g='#'.join(a[i+2:i+2+R])+'#';i+=2+R;C+=1
 q=[g.index('S')];d={q[0]:0}
 for x in q:
  for y in x-1,x+1,x-C,x+C:
   if 0<=y<len(g)and y not in d and g[y]!='#':d[y]=d[x]+1;q+=[y]
 o+=str(d.get(g.index('E'),-1)),
os.makedirs('/output',exist_ok=1);open('/output/'+f[:-2]+'out','w').write('\n'.join(o))
