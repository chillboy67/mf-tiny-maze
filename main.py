a=open(0).read().split();i=1;o=[]
for _ in[0]*int(a[0]):
 r,c=map(int,a[i:i+2]);i+=2;g='#'.join(a[i:i+r]);i+=r;w=c+1
 s=g.index('S');e=g.index('E');v=q={s};d=0
 while q and e not in q:q={y for x in q for y in(x+1,x-1,x+w,x-w)if-1<y<len(g)and g[y]!='#'}-v;v|=q;d+=1
 o+=[d,-1][e not in q],
print(*o,sep='\n')