import math
import os
def main():
 i=os.environ.get("MAKEFUN_INPUT_DIR","/input")
 s=os.listdir(i)[0]
 f=open(os.environ.get("MAKEFUN_OUTPUT_DIR","/output")+"/"+s[:-2]+"out","w")
 for n in map(int,list(open(i+"/"+s))[1:]):
  a=1
  while n>1:
   for p in range(2,38):
    if not n%p:break
   else:
    p=n
    while 1:
     d=p-1
     s=0
     while not d&1:
      d>>=1
      s+=1
     for b in range(2,38):
      x=pow(b,d,p)
      if x>1:
       for i in range(s):
        if x==p-1:break
        x=x*x%p
       else:break
     else:break
     g=math.isqrt(p)
     if g*g<p:
      s=16
      for b in range(1,p):
       y=b
       t=g=1
       while g<2:
        x=y
        for i in range(t*s):
         y=(y*y+b)%p
        for i in range(t):
         d=1
         for i in range(s):
          y=(y*y+b)%p
          d*=x-y
         g=math.gcd(d,p)
         if g>1:break
        t*=2
       if g<p:break
       s=1
     p=g
   t=1
   while not n%p:
    n//=p
    t=t*p+1
   a*=t
  print(a,file=f)
main()