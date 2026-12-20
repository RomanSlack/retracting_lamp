import numpy as np
def simulate(n, count, err, mids, seed=123):
 rng=np.random.default_rng(seed)
 a,b=(70+rng.uniform(-err,err,(2,n,count)))
 ca,cb=(rng.uniform(-mids,mids,(2,n,count)))
 def solve(width):
    x=np.full(count,0.)
    z=x.copy()
    min_pitch=np.full(count,200.)
    for i in range(n):
        L1,L2=a[i]/2+ca[i], b[i]/2+cb[i]
        da=(width**2 + L1*L1-L2*L2)/(2*width)
        rise=np.sqrt(np.maximum(0.,L1**2-da**2))
        min_pitch=np.minimum(min_pitch,2*rise)
        q=(b[i]/L2)
        x+=width+(da-width)*q
        z+=rise*q
        width=da*a[i]/L1-(width+(da-width)*q)
    return x,z,width,min_pitch
 for lift in (-1.8,0,236.8):
    target=39+lift
    nominal=np.sqrt(70**2-(target/n)**2)
    lo=np.full(count,nominal-1)
    hi=np.full(count,nominal+1)
    for _ in range(22):
        mid=(lo+hi)/2
        low=solve(mid)[1]>target
        lo=np.where(low,mid,lo)
        hi=np.where(low,hi,mid)
    x,z,w,p=solve(mid)
    print(n,err,mids,lift,'pitch min',np.round(np.percentile(p,[0,1,5,50]),3),'sub5.4',np.mean(p<5.4),'x max',abs(x).max().round(3),'sliders p99',np.percentile(abs(w-nominal),99).round(3))
for n in (5,6):
 for e,m in [(.05,.05),(.02,.02),(.02,.01),(.02,.005),(.02,0)]:
    simulate(n,10000,e,m)
