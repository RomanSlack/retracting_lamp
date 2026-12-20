"""Planar single-bank sensitivity. A single trial contains independent links.
Centres are rigid without pin float. The cap and second bank are not imposed.
A failed screen calls for measurement. The distributions are hypothetical.
"""
import csv
from pathlib import Path
import numpy as np
from motion import OPEN,PRESS,L,H
def screen(n,count,tip,mid,normal,seed):
    rng=np.random.default_rng(seed)
    shape=(2,n,count)
    pitch=L+rng.uniform(-tip,tip,shape)
    local=pitch/2+rng.uniform(-mid,mid,shape)+1j*rng.uniform(-normal,normal,shape)
    a,b=np.abs(local)**2
    ratio=pitch/local
    def solve(w,report=False):
        left=np.zeros(count,complex)
        right=w.astype(complex)
        bad=np.zeros(count,bool)
        if report:
            ends=[(left,right)]
        for i in range(n):
            axis=right-left
            w2=np.abs(axis)**2
            u=(w2+a[i]-b[i])/(2*w2)
            vsq=a[i]/w2-u*u
            bad|=vsq<=0
            centre=left+axis*(u+1j*np.sqrt(np.maximum(0,vsq)))
            left,right=right+(centre-right)*ratio[1,i],left+(centre-left)*ratio[0,i]
            if report:ends.append((left,right))
        if report:return ends,bad
        return (left.imag+right.imag)/2
    for lift in (PRESS,0,OPEN/2,OPEN):
        target=H+lift
        nominal=np.sqrt(L*L-(target/n)**2)
        lo=np.full(count,nominal-2)
        hi=np.full(count,nominal+2)
        for _ in range(27):
            w=(lo+hi)/2
            need_wider=solve(w)>target
            lo=np.where(need_wider,w,lo)
            hi=np.where(need_wider,hi,w)
        ends,bad=solve(w,True)
        l,r=ends[-1]
        bad|=abs((l.imag+r.imag)/2-target)>.001
        # Minimum signed spacing on adjacent same-plane bar centre lines.
        # Reject crossed or non-overlapping projections conservatively.
        gap=np.full(count,200.)
        for j in range(n-1):
            for k in (0,1):
                A,B=ends[j][k],ends[j+1][1-k]
                C,D=ends[j+1][k],ends[j+2][1-k]
                for vertex,origin,axis in [(C,A,B-A),(D,A,B-A),(A,C,C-D),(B,C,C-D)]:
                    sep=((vertex-origin)*np.conj(axis)).imag/abs(axis)*(1-2*k)
                    gap=np.minimum(gap,sep-(5.63 if n==5 and j==k==0 else 5.23))
        head_span=abs(r-l)
        tilt=abs((r-l).imag)
        slide=np.maximum(abs(w-nominal),abs(head_span-nominal))
        if tip==mid==normal==0:
            assert max(tilt)<1e-6 and max(slide)<1e-5 and max(abs(l.real))<1e-6
        yield [n,count,tip,mid,normal,lift,int(bad.sum()),int(((gap<.15)|bad).sum()),
               *[round(v,5) for v in (np.percentile(gap,1),np.percentile(abs(l.real),99),
                 np.percentile(tilt,99),np.percentile(slide,99),np.percentile(abs(w-head_span),99))]]
if __name__=='__main__':
    report=Path('cad/bore-study.csv')
    headers=['stages','bank_trials','pitch_plusminus','midpoint_plusminus','cross_track_plusminus','lift','unreachable','under_0.15_web_gap_or_unreachable','p01_signed_gap','p99_head_pivot_x_drift','p99_head_rail_end_z_difference','p99_slider_error','p99_span_disagreement']
    with report.open('w') as file:
        out=csv.writer(file)
        out.writerow(headers)
        for n in [6,5]:
            for tolerances in [(0,0,0),(.05,.05,.05),(.02,.02,.02),(.02,.01,.01),(.01,.005,.005)]:
                for row in screen(n,100 if not any(tolerances) else 20000,*tolerances,seed=8026):
                    out.writerow(row)
                    file.flush()
                    if row[5] in (PRESS,OPEN):print(row,flush=True)
