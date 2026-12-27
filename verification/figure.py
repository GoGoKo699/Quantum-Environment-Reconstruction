"""Rebuild the illustration with Python 3 and Matplotlib, using the scalar minimum."""
from math import sqrt
from pathlib import Path

def ratio(p, n):
    if p == 0:
        return 2*(1 - 1/n)
    q, h, k = 1-p, 4*p*(1-1/n)/n, 1-2*p+2*p/n
    def value(a):
        leak = h*(1-a)
        e = max(0, sqrt(p*q)-k*sqrt(a*(1-a)))
        return (leak+sqrt((2*(q-a)-leak)**2+4*e**2))/(4*p*p)
    # The objective is convex by mixing feasible flag states.
    lo, hi = 0., 1.
    for _ in range(95):
        u, v = (2*lo+hi)/3, (lo+2*hi)/3
        if value(u) < value(v):
            hi = v
        else:
            lo = u
    return value((lo+hi)/2)

def draw():
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter
    fig, ax = plt.subplots(figsize=(10,4.5))
    fig.patch.set_facecolor('#f8fafc')
    ax.set_facecolor('#f8fafc')
    fig.subplots_adjust(top=.79,bottom=.16,left=.096,right=.968)
    fig.text(.042,.89,'Reconstruction error ratio',fontsize=16,weight='bold',color='#16314e')
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=7,labelsize=11,colors='#344860')
    ax.grid(color='#dfe5ec',lw=.8)
    ax.axhline(2,color='#7b899a',ls=':',lw=2)
    ax.set_xlim(0,.16)
    ax.set_ylim(1.5,2.2)
    ax.xaxis.set_major_formatter(PercentFormatter(1,0))
    ax.set_xlabel('Total probability of a Pauli error',labelpad=9,fontsize=12)
    ax.set_ylabel(r'$\eta/\varepsilon^2$',rotation=0,labelpad=18,fontsize=14)
    for n,label,color,ls in [(11,'5 qubits','#af4a16','--'),(13,'6 qubits','#007368','-'),(float('inf'),'Limit','#3656af','-')]:
        x = [i/1000 for i in range(161)]
        y = [ratio(p,n) for p in x]
        ax.plot(x,y,label=label,color=color,lw=2.6,ls=ls)
        ax.scatter([.08],[y[80]],s=47,color=color,edgecolors='white',zorder=5)
    ax.legend(loc='upper right',bbox_to_anchor=(1.015,1.24),ncol=3,fontsize=11,frameon=False)
    fig.savefig(Path(__file__).parent/'error-ratio.png',dpi=170)

if __name__=='__main__':
    draw()
