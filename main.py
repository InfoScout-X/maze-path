from glob import glob
f=glob('/input/*')[0]
l=open(f).read().split()
o='';i=1
while l[i:]:
 r,c=map(int,l[i:i+2]);i+=2
 g='#'.join(l[i:i+r])+'#'*101;i+=r
 s={g.find('S')};v={*s};d=0;e=g.find('E')
 while s and e not in s:
  s={x+y for x in s for y in(1,-1,-~c,~c)if g[x+y]!='#'}-v
  v|=s;d+=1
 o+=str(d*(e in s)or-1)+'\n'
open('/output/'+f[7:-2]+'out','w').write(o)
