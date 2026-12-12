"""Frame 0..32 at 24 fps. Temporary standing rig pose, then out, hold and return.
Use 'with Study() as pose: pose("reach",14)' in a background verification file.
Activation samples are estimates for this task, with no strain feedback.
"""
from contextlib import contextmanager
import math
import numpy as np
from mathutils import Matrix,Vector
import bpy
CASES=('elbow','blade','crouch','reach')
BASE=(.27,.34,.32,.13,.43,.21,.33,.23)
DRIVE={'elbow':(.06,.06,.22,.20,.27,.15,.23,.13),
       'blade':(.16,.18,.33,.34,.30,.15,.27,.12),
       'crouch':(.41,.52,.45,.20,.58,.37,.45,.39),
       'reach':(.18,.22,.28,.33,.16,.07,.19,.06)}

def phase(frame):
    t=min(max(0.,min(frame,32.-frame)/14.),1.)
    return t*t*(3.-2.*t)

def activation(case,frame):
    return np.array(BASE)+phase(frame)*(np.array(DRIVE[case])-BASE)

def curves(case,frame):
    """Rigid offsets in rest-armature space, indexed by visible rig controls."""
    u=phase(frame)
    def shift(y=0.,z=0.,x=0.): return Matrix.Translation(Vector((x*u,y*u,z*u)))
    def roll(xyz,angle):
        tr=Matrix.Translation(Vector(xyz))
        return tr@Matrix.Rotation(math.radians(angle)*u,4,'X')@tr.inverted()
    top=(.387,-.56,2.16)
    elbow=(.387,-.561,1.053)
    paw=(.387,-.82,.235)
    if case=='blade':
        m=shift(-.09,-.03)@roll(top,-11.)
        return {'Shoulder.L':m,'Front.L':m}
    if case=='elbow':
        # The fixed anatomical elbow is displaced from the skinned IK pivot.
        s=np.array([.387,-.84,1.716])
        w=np.array([.387,-.765,.467])
        y=w-s
        d=np.linalg.norm(y)
        y/=d
        z=elbow-s
        z-=y*(y@z)
        a=(.64**2-.67**2+d*d)/(2*d)
        e=s+a*y+math.sqrt(.64**2-a*a)*z/np.linalg.norm(z)
        return {'Front.L':roll(e,-37.)}
    if case=='crouch':
        body=shift(.11,-.36)
        return {'Spine':body, 'Head':body@roll((0.,-1.14,2.27),-5.0),
                **{'Shoulder.'+k:body@shift(-.055,.065)@roll(top,-7.) for k in 'LR'}}
    if case=='reach':
        lift=Matrix.Translation((0.,0.,.135*math.sin(math.pi*u)))
        return {'Front.L':lift@shift(-.73,.14)@roll(paw,-10.),
                'Shoulder.L':shift(-.11,-.025)@roll(top,-14.),
                'Head':roll((0.,-1.14,2.27),6.)}
    raise KeyError(case)

@contextmanager
def Study():
    """Suppress Stroll temporarily. Apply only control matrices. No animation writes."""
    r=bpy.data.objects['Pepper Rig']
    p=r.pose.bones
    saved={b.name:b.matrix_basis.copy() for b in p}
    ad=r.animation_data
    act,slot,travel=ad.action,ad.action_slot,r['Travel']
    try:
        ad.action=None
        r['Travel']=False
        def pose(case,frame):
            for b in p:b.matrix_basis=Matrix.Identity(4)
            offsets=curves(case,frame)
            for name,m in offsets.items():
                b=p[name]
                # Cancel the prescribed parent offset if the child has one too.
                a=next((k for k in b.parent_recursive if k.name in offsets),None)
                base=b.bone.matrix_local
                b.matrix_basis=base.inverted()@(offsets[a.name].inverted()@m if a else m)@base
            r.update_tag()
            bpy.context.view_layer.update()
            return r
        yield pose
    finally:
        for name,m in saved.items():p[name].matrix_basis=m
        ad.action=act
        if slot is not None:ad.action_slot=slot
        r['Travel']=travel
        r.update_tag()
        bpy.context.view_layer.update()
