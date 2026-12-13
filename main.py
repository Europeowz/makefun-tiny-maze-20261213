import glob
p=glob.glob('/input/*')[0];t=open(p).read().split();i=1;o=[]
for _ in range(int(t[0])):
 R=int(t[i]);C=int(t[i+1]);i+=2;W=C+1;g='#'*W+'#'.join(t[i:i+R])+'#'*W;i+=R;s=g.index('S');e=g.index('E');d={s:0};q=[s];h=0
 while h<len(q):
  x=q[h];h+=1
  if x==e:break
  for y in(x-1,x+1,x-W,x+W):
   if'#'!=g[y]and y not in d:d[y]=d[x]+1;q.append(y)
 o.append(str(d.get(e,-1)))
open(p.replace('input','output').rsplit('.',1)[0]+'.out','w').write('\n'.join(o)+'\n')
