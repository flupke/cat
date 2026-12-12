"""Plot measured strain. Usage: python3 01-plot.py 01-strain.csv plot.png [candidate.csv]."""
import sys, csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

def load(path):
    with open(path) as f:
        return list(csv.DictReader(f))

data=[load(sys.argv[1])]
if len(sys.argv)>3:
    data.append(load(sys.argv[3]))
ink,mint,gold,white,gray = '#0c191f','#75e0ce','#ffba71','#f4f2e9','#aec1c9'
plt.rcParams.update({'text.color':white,'xtick.color':gray,'ytick.color':gray,'font.size':14})
fig,axs = plt.subplots(2,2,figsize=(16,9),dpi=120,facecolor=ink,sharex=True,sharey=True)
fig.subplots_adjust(left=.085,right=.97,top=.81,bottom=.115,wspace=.10,hspace=.32)
for ax,key in zip(axs.ravel(),['axilla','chest','flank','thigh']):
    ax.set_facecolor(ink)
    ax.spines[:].set_visible(False)
    ax.set_title('Left '+key,loc='left',size=17,weight='bold',pad=10)
    ax.yaxis.set_major_formatter(PercentFormatter(1))
    ax.set_xticks([27,30,34,37,40,43,47,51,55,59])
    ax.set_yticks([.5,.75,1,1.25,1.5])
    ax.tick_params(length=0,pad=8,labelleft=True,labelbottom=True)
    ax.grid(axis='y',color='#37474f')
    ax.axvspan(34,37,color='#21343e')
    for i,series in enumerate(data):
        rows = [r for r in series if r['patch']==key]
        for col,color,tag in [('median_major',mint,'Major stretch'),('median_minor',gold,'Minor stretch'),('ratio',white,'Surface area')]:
            ax.plot([int(r['frame']) for r in rows],[float(r[col]) for r in rows],
                    color=color,lw=2.3 if i==len(data)-1 else 1.5,ls='-' if i==len(data)-1 else '--',
                    alpha=1 if i==len(data)-1 else .55,label=tag)
    ax.set_xlim(27,59)
    ax.margins(y=.05)
fig.text(.083,.933,'Stroll    /    Skin deformation',weight='bold',fontsize=23)
fig.text(.083,.884,'Relative to frame 27. Stretch values are the medians of both principal directions across each patch.',size=14,color=gray)
fig.text(.083,.027,'Stroll frame    /    24 fps     •     Highlighted range covers frames 34 to 37',size=13,color=gray)
if len(data)>1:
    fig.text(.97,.027,'Original dashed    /    Updated solid',ha='right',size=13)
else:
    fig.text(.97,.027,'005.01    /    Original',ha='right',size=13)
fig.legend(*[x[:3] for x in axs[0,0].get_legend_handles_labels()],loc='upper right',ncol=3,frameon=False,bbox_to_anchor=(.98,.978))
fig.savefig(sys.argv[2])

