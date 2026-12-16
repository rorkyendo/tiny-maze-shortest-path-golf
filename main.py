from glob import*
f,=glob('/input/*');a,o=iter(open(f).read().split()[1:]),open('/output/'+f[7:-2]+'out','w')
for r in a:
 w=-~int(next(a));g='#'.join(map(next,[a]*int(r)))+'#'*w
 s,e=map(g.index,'SE');u=v={s};d=0
 while v and e not in v:d+=1;v={p+x for p in v for x in(1,-1,w,-w)if g[p+x]>'#'}-u;u|=v
 print(d*(e in v)or-1,file=o)