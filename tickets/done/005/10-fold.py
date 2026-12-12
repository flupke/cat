"""An independent closing crease. Its two cheeks approach at mid-height."""
import skin
import numpy as np

def geometry(amount,n=24,m=10):
    u,v=np.meshgrid(np.linspace(-.4,.4,n*2+1),np.linspace(-.18,.18,m*2+1),indexing='ij')
    q=np.arange(u.size).reshape(u.shape)
    a=q[:-1,:-1].ravel()
    f=np.vstack([np.column_stack([a,a+2*m+1,a+2*m+2]),np.column_stack([a,a+2*m+2,a+1])])
    # Integrate the unit tangent along an arc. As the fold closes, the far
    # cheeks turn inwards above the curved base then diverge at the rim.
    h=.4/n
    s=(np.arange(n)+.5)*h
    theta0=.5*np.pi*np.sin(.5*np.pi*np.minimum(1,s/.09))
    turn=np.sin(np.pi*np.maximum(0,(s-.09)/.18))
    low,high=0.,1.2
    for _ in range(34):
        a=(low+high)/2
        if h*np.cumsum(np.cos(theta0+a*turn)).min()<.00028: high=a
        else: low=a
    theta=amount*(theta0[:,None]+a*turn[:,None]*(1-.65*(v[n]/.18)**2))
    x=h*np.cumsum(np.cos(theta),axis=0)
    z=h*np.cumsum(np.sin(theta),axis=0)
    zero=np.zeros_like(v[:1])
    pos=np.stack([np.vstack([-x[::-1],zero,x]),v,np.vstack([z[::-1],zero,z])],axis=2)
    return pos.reshape(-1,3),f

def solve(n=24,m=10):
    rest,faces=geometry(0,n,m)
    u,v,_=rest.T
    tether=.04+.14*(np.abs(v)/.18)**2
    sheet=skin.Sheet(rest,faces,tether=tether,slack=.003*(1-(v/.18)**2),margin=.003)
    state=None
    for frame in np.arange(49):
        amount=1-(.5+.5*np.cos(frame*np.pi/24))**2
        support=geometry(amount,n,m)[0]
        state=sheet.solve(support,previous=state,dt=1/24)
        g=state['positions'].reshape(2*n+1,2*m+1,3)
        gap=g[n+n//2:,:,0].min()-g[:n//2+1,:,0].max()
        initial=2*support.reshape(g.shape)[n+n//2:,:,0].min()
        yield sheet,state,support,frame,initial,gap

if __name__=='__main__':
    for sheet,q,s,f,d,gap in solve():
        if f%2==0 or len(q['contact_pairs']):
            print(f,'gap',round(d,5),round(gap,5),'flips',q['flips'],'contacts',len(q['contact_pairs']),'depth',q['depth'],'worst area',round(q['ratio'].min(),4),'slip',round(q['slip'].max(),5))

