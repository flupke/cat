import numpy as np

def cubic(A,B):
    """Power coefficients of det(A + u(B-A)) for linear vertex interpolation."""
    d=B-A
    def inner(x,y):
        return np.einsum('ij,ij->i',x,y)
    a,b,c=A.transpose(1,0,2)
    x,y,z=d.transpose(1,0,2)
    v0=np.cross(b,c)
    v1=np.cross(y,c)+np.cross(b,z)
    v2=np.cross(y,z)
    return np.stack((inner(a,v0),inner(a,v1)+inner(x,v0),inner(a,v2)+inner(x,v1),inner(x,v2)),1)

def extrema(C):
    """Worst signed deviation from one, index, fraction within interval."""
    x,y,z,w=C.T
    discr=z*z-3*w*y
    q=-(z+np.copysign(np.sqrt(np.maximum(discr,0.)),z))
    use=discr>=0.
    a=np.divide(q,3*w,where=use&(w!=0),out=np.zeros_like(w))
    b=np.divide(y,q,where=use&(q!=0),out=np.zeros_like(q))
    U=np.stack([np.zeros_like(x),np.ones_like(x),np.clip(a,0,1),np.clip(b,0,1)])
    D=(((w*U+z)*U+y)*U+x)-1.
    i,j=np.unravel_index(abs(D).argmax(),D.shape)
    return float(D[i,j]),int(j),float(U[i,j])

def measure(B,X,Y):
    C=[cubic(m.strain(x),m.strain(y)) for m,x,y in zip(B,X,Y,strict=True)]
    H=[(m.V/m.V.sum())@c for m,c in zip(B,C)]
    local,e,u=extrema(np.vstack(C))
    total,o,t=extrema(np.stack(H))
    offsets=np.cumsum([0]+[len(c) for c in C])
    i=np.searchsorted(offsets,e,side='right')-1
    return dict(local=local,body=B[i].name,element=e-offsets[i],fraction=u,
                whole=total,group=B[o].name,at=t)

