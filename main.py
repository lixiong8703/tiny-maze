from glob import*;f,=glob('/input/*');a=open(f).read().split()[1:];p=open(f'/output{f[6:-2]}out','w')
while a:
 r,w=map(int,a[:2]);w+=1;g='#'.join(a[2:r+2])+'#'*w;a=a[r+2:];e=g.find('E');q=v={g.find('S')};d=0
 while{e}-q and q:q={p+u for p in q for u in(1,-1,w,-w)if g[p+u]>'#'}-v;v|=q;d+=1
 print(q and d or-1,file=p)
