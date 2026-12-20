from link_test import solve
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import matplotlib.tri as tri
import numpy as np
fig=plt.figure(figsize=(14,8),facecolor='#faf8f2')
def label(x,y,text,size=12,style='normal',col='#253635',font='DejaVu Sans'):
    fig.text(x,y,text,fontsize=size,color=col,weight=style,family=font)
label(.055,.92,'ORI   /   360       DRIVE ARM     •     80% RISE',11,'bold','#9c4e2d')
label(.055,.835,'A wider shoulder around the drive pin',28,font='DejaVu Serif')
label(.055,.785,'Local stress at full press, with the spring at 105% of its target force. The same colour scale applies to both links.',12)
colors=LinearSegmentedColormap.from_list('stress',['#e2eae8','#acc9bf','#487f7e','#235057','#aa5932','#e0974a','#fbd573'])
for i,width in enumerate([5.2,6.]):
    bottom=[.497,.212][i]
    def plot(v,t,stress):
        ax=fig.add_axes([.053,bottom,.57,.224],facecolor='#faf8f2')
        keep=(v[t].mean(axis=1)[:,0]<27)
        obj=ax.tripcolor(tri.Triangulation(*v.T,t[keep]),facecolors=stress[keep],cmap=colors,vmin=0,vmax=84,rasterized=True)
        ax.set_xlim(-3.6,26.5);ax.set_ylim(-3.4,3.4);ax.set_aspect('equal');ax.set_axis_off()
        label(.66,bottom+.165,['FIRST PASS   /   5.2 mm','REV F   /   6.0 mm'][i],11,'bold','#9c4e2d')
        label(.66,bottom+.085,f'{stress.max():.1f} MPa',25,font='DejaVu Serif')
        label(.66,bottom+.03,'Peak in-plane von Mises stress',11)
        if i:
            cb=fig.colorbar(obj,cax=fig.add_axes([.057,.155,.566,.017]),orientation='horizontal',ticks=[0,14,28,42,56,70,84])
            cb.outline.set_visible(False);cb.ax.tick_params(length=0,labelsize=9)
    next(solve(144,width,plot))
label(.66,.142,'MPa     /     Uniform scale',10,'bold')
label(.055,.059,'Plane stress model with idealised bearing loads. No impact, bolt preload, fatigue or local 3D stresses. Validate on a physical sample.',10)
fig.savefig('watch/prototype-F/Stress-F.png',dpi=140)
