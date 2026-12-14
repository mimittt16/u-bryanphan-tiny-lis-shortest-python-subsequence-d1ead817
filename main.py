from bisect import*
from glob import*
f,=glob('/input/*')
o=open(f.replace('in','out'),'w')
for l in[*open(f)][2::2]:
 d=[]
 for x in map(int,l.split()):d[(i:=bisect(d,x-1)):i+1]=[x]
 print(len(d),file=o)