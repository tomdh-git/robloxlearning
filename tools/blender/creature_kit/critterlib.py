"""critterlib: species-independent creature builder (run inside the live Blender via the Blender MCP).
Stages: build_high(S) -> build_low(S) -> bake(S) -> paint (species file) -> rig(S) -> checks(S) -> export(S).
S is the species dict (see examples/template_quadruped_species.py). Metres, Z up, faces -Y, animal's left = +X."""
import bpy, bmesh, numpy as np, math, json, struct, os
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
RES=1024
# ---------- helpers
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def unit(v): v=np.array(v,float); return v/np.linalg.norm(v)
def getP(me):
    a=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',a); return a.reshape(-1,3)
def getN(me):
    a=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('normal',a); return a.reshape(-1,3)
def setP(me,P): me.vertices.foreach_set('co',P.reshape(-1)); me.update()
def edges(me):
    e=np.zeros(len(me.edges)*2,np.int64); me.edges.foreach_get('vertices',e); return e.reshape(-1,2)
def nbavg(A,e):
    s=np.zeros_like(A); c=np.zeros(len(A))
    np.add.at(s,e[:,0],A[e[:,1]]); np.add.at(s,e[:,1],A[e[:,0]]); np.add.at(c,e.ravel(),1)
    return s/np.maximum(c,1)[:,None]
def wipe(n):
    if n in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[n],do_unlink=True)
def sel(*obs):
    bpy.context.view_layer.update()   # joined/deleted objects leave None entries until the layer refreshes
    for x in bpy.context.view_layer.objects:
        if x: x.select_set(False)
    for o in obs: o.hide_set(False); o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]
def hide(o): o.hide_set(True); o.hide_render=True
def smooth_shade(o):
    o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.data.update()
def islands(o):
    """vertex index lists, largest first"""
    p=list(range(len(o.data.vertices)))
    def f(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    for a,b in edges(o.data).tolist(): p[f(a)]=f(b)
    d={}
    for i in range(len(p)): d.setdefault(f(i),[]).append(i)
    return sorted(d.values(),key=len,reverse=True)
def remesh(o,vs):
    sel(o); o.data.remesh_voxel_size=vs; bpy.ops.object.voxel_remesh()
    isl=islands(o)
    if len(isl)>1:   # drop inner shells left by overlapping tubes
        kill=set(sum(isl[1:],[])); bm=bmesh.new(); bm.from_mesh(o.data)
        bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index in kill],context='VERTS'); bm.to_mesh(o.data); bm.free()
# ---------- sculpt brushes (all act on the whole mesh, masked)
def b_smooth(o,it=1,f=.5,mask=None):
    P=getP(o.data); e=edges(o.data); m=1 if mask is None else mask(P)[:,None]
    for _ in range(it): P=P+(nbavg(P,e)-P)*f*m
    setP(o.data,P)
def b_taubin(o,it=8):
    P=getP(o.data); e=edges(o.data)
    for _ in range(it):
        P=P+(nbavg(P,e)-P)*.5; P=P-(nbavg(P,e)-P)*.53
    setP(o.data,P)
def b_fillet(o,it=20,f=.8,mask=None):
    """fill concave creases only; convex tips survive"""
    e=edges(o.data)
    for _ in range(it):
        P=getP(o.data); N=getN(o.data); d=((nbavg(P,e)-P)*N).sum(1); d=np.clip(d,0,None)*f
        if mask is not None: d=d*mask(P)
        setP(o.data,P+N*d[:,None])
def b_grab(o,c,d,r,it=4):
    for _ in range(it):
        P=getP(o.data); w=np.exp(-(np.linalg.norm((P-np.array(c))/np.array(r),axis=1))**2)
        setP(o.data,P+np.outer(w/it,np.array(d)))
def b_inflate(o,c,r,amt,it=4):
    for _ in range(it):
        P=getP(o.data); N=getN(o.data); w=np.exp(-(np.linalg.norm((P-np.array(c))/np.array(r),axis=1))**2)
        setP(o.data,P+N*(w*amt/it)[:,None])
# ---------- geometry
def tube(name,nodes,scale=(1,1,1),seg=48):
    """swept limb: spline through nodes=[(x,y,z,r)...], round caps. Always closed, any radius/length ratio
    (the Skin modifier collapses when a radius is longer than its segment)."""
    wipe(name); Q=np.array(nodes,float); n=len(Q); t=np.linspace(0,n-1,max(24,n*14)); i=np.clip(t.astype(int),0,n-2); f=(t-i)[:,None]
    p=lambda k:Q[np.clip(k,0,n-1)]; a,b,c,d=p(i-1),p(i),p(i+1),p(i+2)
    a=np.where((i==0)[:,None],2*b-c,a); d=np.where((i==n-2)[:,None],2*c-b,d)
    C=.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3); C[:,3]=np.maximum(C[:,3],.003)
    T=np.gradient(C[:,:3],axis=0); T/=np.linalg.norm(T,axis=1)[:,None]
    an=np.radians([80,60,40,20]); r0,r1=C[0,3],C[-1,3]
    ce=[C[0,:3]-T[0]*r0*math.sin(q) for q in an]+list(C[:,:3])+[C[-1,:3]+T[-1]*r1*math.sin(q) for q in an[::-1]]
    ra=[r0*math.cos(q) for q in an]+list(C[:,3])+[r1*math.cos(q) for q in an[::-1]]; TT=[T[0]]*4+list(T)+[T[-1]]*4
    u=np.cross(TT[0],(1,0,0) if abs(TT[0][0])<.8 else (0,0,1)); u/=np.linalg.norm(u); V=[]
    th=np.linspace(0,2*np.pi,seg,endpoint=False)
    for q,r,tt in zip(ce,ra,TT):
        u=u-tt*(u@tt); u/=np.linalg.norm(u); w=np.cross(tt,u); V+= [q+r*(math.cos(x)*u+math.sin(x)*w) for x in th]
    m=len(ce); F=[(k*seg+j,k*seg+(j+1)%seg,(k+1)*seg+(j+1)%seg,(k+1)*seg+j) for k in range(m-1) for j in range(seg)]
    V+= [C[0,:3]-T[0]*r0,C[-1,:3]+T[-1]*r1]; e=m*seg
    F+=[(e,(j+1)%seg,j) for j in range(seg)]+[(e+1,(m-1)*seg+j,(m-1)*seg+(j+1)%seg) for j in range(seg)]
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V],[],F); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    c=Q[:,:3].mean(0); setP(me,(getP(me)-c)*np.array(scale)+c); return o
def ellipsoid(name,c,n,sx,sy,sz,seg=20,ring=12):
    wipe(name); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=ring,radius=1)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    z=Vector(n).normalized(); x=Vector((0,0,1)).cross(z).normalized(); y=z.cross(x)
    me.transform(Matrix.Translation(Vector(c))@Matrix((x,y,z)).transposed().to_4x4()@Matrix.Diagonal((sx,sy,sz,1))); smooth_shade(o); return o
def set_pid(o,k,at='pid'):
    a=o.data.attributes.get(at) or o.data.attributes.new(at,'FLOAT','POINT'); a.data.foreach_set('value',[float(k)]*len(o.data.vertices))
def chain_d(P,nodes):
    """(signed distance, 0..1 position along) to a tapered node chain"""
    best=np.full(len(P),9.); u=np.zeros(len(P)); n=len(nodes)-1
    for i in range(n):
        a=np.array(nodes[i],float); b=np.array(nodes[i+1],float); ab=b[:3]-a[:3]
        h=np.clip(((P-a[:3])@ab)/(ab@ab),0,1); d=np.linalg.norm(P-a[:3]-h[:,None]*ab,axis=1)-(a[3]+(b[3]-a[3])*h)
        k=d<best; best[k]=d[k]; u[k]=(i+h[k])/n
    return best,u
def build_body(S):
    wipe('Body'); bpy.context.view_layer.update()
    obs=[tube('_t_'+k,c['nodes'],c.get('scale',(1,1,1))) for k,c in S['chains'].items()]
    sel(*obs); bpy.ops.object.join(); o=bpy.context.view_layer.objects.active
    o.name='Body'; bpy.context.view_layer.update(); remesh(o,S['voxel']); b_fillet(o,S.get('fillet',25)); b_taubin(o,8)
    S['sculpt'](o); remesh(o,S['voxel']); b_taubin(o,8); smooth_shade(o); return o
def build_parts(S):
    """eyes (with socket), nose, ears. Writes measured landmarks to S['lm']"""
    body=bpy.data.objects['Body']; lm=S['lm']={}
    ray=lambda o,d: BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get()).ray_cast(Vector(o),Vector(d))[0]
    E=S['eyes']
    for sx,nm in ((1,'EyeL'),(-1,'EyeR')):
        # lens eye: a shallow cap whose rim sinks into a fitted socket with a soft lip. r = visible half-width, half-height
        n=unit((sx*E['n'][0],*E['n'][1:])); p=np.array(ray((sx*E['x'],-1,E['z']),(0,1,0))); rx,ry=E['r'][:2]
        fx=unit(np.cross([0,0,1],n)); fy=np.cross(n,fx); P=getP(body.data); q=P-p; h=q@n; rr=np.hypot(q@fx/rx,q@fy/ry)
        e=h[(np.abs(rr-1)<.12)&(np.abs(h)<.05)].mean(); so=E['socket']
        goal=e-so*(1-ss(.92,1.1,rr))+E.get('lip',.002)*np.exp(-((rr-1.18)/.12)**2); w=(1-ss(1.05,1.55,rr))*.85*(np.abs(h)<.06)
        setP(body.data,P+np.outer(w*(goal-h),n)); D=(E['bulge']-e+so)/.473; c=p+n*(E['bulge']-D)
        ellipsoid(nm,c,n,rx/.85,ry/.85,D,seg=32,ring=20); lm[nm]=(c.tolist(),n.tolist())
    b_taubin(body,4)
    if S.get('nose'): build_nose(S,body)
    for nm,x in S.get('extras',{}).items(): build_extra(S,nm,x)
    build_ears(S,ray)
def build_nose(S,body):
    lm=S['lm']; N=S['nose']; P=getP(body.data); m=np.abs(P[:,0])<.03; i=np.where(m)[0][P[m][:,1].argmin()]; n=unit(N['n']); c=P[i]*(0,1,1)+np.array(N['off'])
    o=ellipsoid('Nose',c,n,*N['r'],seg=16,ring=10)
    for v in o.data.vertices:
        lz=v.co.z-c[2]
        if lz<0: v.co.x=c[0]+(v.co.x-c[0])*(1+lz/(N['r'][1]*2.2))
    lm['Nose']=(c.tolist(),n.tolist())
def build_extra(S,nm,x):
    """any separate rigid part (beak, flipper, foot): tubes fused into one skin, optionally flattened along a vector"""
    obs=[tube('_x%d'%i,c,x.get('scale',(1,1,1))) for i,c in enumerate(x['chains'])]; sel(*obs)
    if len(obs)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active; wipe(nm); o.name=nm; o.data.name=nm; bpy.context.view_layer.update(); remesh(o,x.get('voxel',.003)); b_fillet(o,x.get('fillet',15))
    if 'flat' in x:
        n=unit(x['flat'][0]); P=getP(o.data); best=np.full(len(P),9.); off=np.zeros(len(P)); Q=np.array(x['chains'][0],float)
        for a,b in zip(Q[:-1],Q[1:]):
            ab=b[:3]-a[:3]; h=np.clip((P-a[:3])@ab/(ab@ab),0,1); q=P-a[:3]-h[:,None]*ab; d=np.linalg.norm(q,axis=1); k=d<best; best[k]=d[k]; off[k]=(q@n)[k]
        setP(o.data,P-np.outer(off*(1-x['flat'][1]),n))
    if 'sculpt' in x: x['sculpt'](o)
    b_taubin(o,8); smooth_shade(o)
def build_ears(S,ray):
    lm=S['lm']
    for nm,e in S.get('ears',{}).items():
        d=unit(e['dir']); q=unit(e['at']); hc=np.array(S['head_c']); base=np.array(ray(hc+q*.6,-q))-d*e['sink']
        o=tube(nm,e['nodes']); P=getP(o.data); zt=P[:,2].max(); P[:,0]*=e['wx']; P[:,1]*=e['dy']
        # cup the front face (local -Y is the front)
        r=np.interp(P[:,2],[n[2] for n in e['nodes']],[n[3] for n in e['nodes']])*e['wx']
        w=np.exp(-(P[:,0]/(r*.55+1e-6))**2)*ss(0,.012,-P[:,1])*ss(zt*.88,zt*.45,P[:,2]); P[:,1]+=w*e['cup']; P[:,1]+=.15*P[:,0]**2/.06
        P[:,1]+=e.get('bend',0)*np.clip(P[:,2]/zt,0,1)**2; P[:,0]+=e.get('lean',0)*np.clip(P[:,2]/zt,0,1)**2
        setP(o.data,P); b_smooth(o,14,.5,lambda Q:ss(zt*.5,zt*.75,Q[:,2]))   # melts the knob a round cap leaves on the tip
        z=Vector(d); f=Vector(unit(e['face'])); f=(f-z*f.dot(z)).normalized(); y=-f; x=y.cross(z)
        o.data.transform(Matrix.Translation(Vector(base))@Matrix((x,y,z)).transposed().to_4x4()); smooth_shade(o)
        lm[nm]=(base.tolist(),d.tolist(),(base+d*zt).tolist(),list(f))
def parts(S):
    """[(object, tri-budget key, part id, AO group)]. Group 0 never moves against the body; every moving part has its own group"""
    L=[('Body','body',0,0)]+[(n,'ear',2,1+i) for i,n in enumerate(S.get('ears',{}))]+[('EyeL','eye',3,0),('EyeR','eye',3,0)]
    if S.get('nose'): L.append(('Nose','nose',4,0))
    return L+[(n,x.get('tris',n),x['pid'],x.get('group',0)) for n,x in S.get('extras',{}).items()]
def finalize(S):
    """ground the model, scale it to S['height'], move every landmark/chain/bone with it, join to High"""
    obs=[bpy.data.objects[n[0]] for n in parts(S)]; A=np.vstack([getP(o.data) for o in obs]); z0=A[:,2].min(); s=S['height']/(A[:,2].max()-z0)
    T=lambda p:[p[0]*s,p[1]*s,(p[2]-z0)*s]
    for o in obs: setP(o.data,(getP(o.data)-np.array([0,0,z0]))*s)
    for c in S['chains'].values(): c['nodes']=[(*T(n),n[3]*s) for n in c['nodes']]
    for x in S.get('extras',{}).values(): x['chains']=[[(*T(n),n[3]*s) for n in c] for c in x['chains']]
    S['z0']=z0
    for k,v in S['lm'].items(): S['lm'][k]=tuple([T(v[0]),v[1]]+([T(v[2]),v[3]] if len(v)>2 else []))
    S['bones']={k:(T(a),T(b),p) for k,(a,b,p) in S['bones'].items()}; S['scale']=s
    for n,e in S.get('ears',{}).items():   # pivot at the scalp, not at the buried root, so a flick opens no gap
        b,t=np.array(S['lm'][n][0]),np.array(S['lm'][n][2]); h=b+np.array(S['lm'][n][1])*e['sink']*s*.6; m=h+(t-h)*.45
        S['bones'][n]=(h.tolist(),(m if e.get('tip') else t).tolist(),'Head')
        if e.get('tip'): S['bones'][n+'_Tip']=(m.tolist(),t.tolist(),n)
    for (_,_,pid,grp),o in zip(parts(S),obs): set_pid(o,pid); set_pid(o,grp,'grp')
def uv_overlaps(o,R=512):
    """texel centres covered by more than one triangle (call in edit mode)"""
    bpy.ops.object.mode_set(mode='OBJECT'); u=np.zeros(len(o.data.loops)*2); o.data.uv_layers.active.data.foreach_get('uv',u); T=u.reshape(-1,3,2)*R; C=np.zeros((R+1,R+1),int)
    for a,b,c in T:
        x0,y0=np.floor(np.minimum(np.minimum(a,b),c)).astype(int); x1,y1=np.ceil(np.maximum(np.maximum(a,b),c)).astype(int)
        gx,gy=np.meshgrid(np.arange(max(x0,0),min(x1,R)+1),np.arange(max(y0,0),min(y1,R)+1)); px,py=gx+.5,gy+.5
        d=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(d)<1e-9: continue
        w1=((px-a[0])*(c[1]-a[1])-(c[0]-a[0])*(py-a[1]))/d; w2=((b[0]-a[0])*(py-a[1])-(px-a[0])*(b[1]-a[1]))/d; m=(w1>1e-4)&(w2>1e-4)&(w1+w2<1-1e-4)
        np.add.at(C,(np.minimum(gy[m],R),np.minimum(gx[m],R)),1)
    bpy.ops.object.mode_set(mode='EDIT'); return int((C>1).sum())
def build_low(S):
    cp=[]
    wipe('High'); wipe(S['name'])
    def dup(n):
        o=bpy.data.objects[n]; c=o.copy(); c.data=o.data.copy(); bpy.context.collection.objects.link(c); c.hide_render=False; return c
    PN=[p[0] for p in parts(S)]; hi=[dup(n) for n in PN]; sel(*hi); bpy.ops.object.join(); hi=bpy.context.view_layer.objects.active; hi.name='High'
    lo=[dup(n) for n in PN]
    for o,t in zip(lo,[S['tris'].get(p[1],p[1]) for p in parts(S)]):
        n=sum(len(p.vertices)-2 for p in o.data.polygons)
        if n>t: m=o.modifiers.new('D','DECIMATE'); m.ratio=t/n; sel(o); bpy.ops.object.modifier_apply(modifier='D')
    sel(*lo); bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=S['name']; o.data.name=S['name']
    m=o.modifiers.new('T','TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='T'); smooth_shade(o)
    bm=bmesh.new(); bm.from_mesh(o.data)   # decimation can leave a few non-manifold edges: cut those faces out and refill
    bad=[e for e in bm.edges if not e.is_manifold]; print('repairing',len(bad),'edges')
    if bad:
        bmesh.ops.delete(bm,geom=list({v for e in bad for v in e.verts}),context='VERTS'); f=bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=0)['faces']; bmesh.ops.triangulate(bm,faces=f); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data)
    bm.free(); smooth_shade(o)
    for l in list(o.data.uv_layers): o.data.uv_layers.remove(l)
    o.data.uv_layers.new(name='UVMap'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    # folded skin can project onto itself: painted shards. Pick the angle with the fewest overlapping faces, then give any leftovers their own charts
    best=None
    for ang in (60,50,42,66,35):
        bpy.ops.uv.smart_project(angle_limit=math.radians(ang),island_margin=.006); n=uv_overlaps(o)
        if best is None or n<best[0]: best=(n,ang)
        if n==0: break
    if best[0]: bpy.ops.uv.smart_project(angle_limit=math.radians(best[1]),island_margin=.006)
    print('uv overlap (texel hits, angle)',best); bpy.ops.object.mode_set(mode='OBJECT')
    for n in PN: hide(bpy.data.objects[n])
    hide(hi); return o
# ---------- bake position / normal / part id / AO as float maps
def bake(S):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; lo=bpy.data.objects[S['name']]; hi=bpy.data.objects['High']
    mat=bpy.data.materials.get('CritterBake') or bpy.data.materials.new('CritterBake'); mat.use_nodes=True; nt=mat.node_tree; nt.nodes.clear()
    out=nt.nodes.new('ShaderNodeOutputMaterial'); em=nt.nodes.new('ShaderNodeEmission'); nt.links.new(em.outputs[0],out.inputs[0])
    g=nt.nodes.new('ShaderNodeNewGeometry'); at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='pid'; ag=nt.nodes.new('ShaderNodeAttribute'); ag.attribute_name='grp'; tx=nt.nodes.new('ShaderNodeTexImage'); nt.nodes.active=tx
    def img(n):
        i=bpy.data.images.get(n)
        if i: bpy.data.images.remove(i)
        return bpy.data.images.new(n,RES,RES,float_buffer=True,is_data=True)
    keep=list(lo.data.materials); lo.data.materials.clear(); lo.data.materials.append(mat)
    def vec(src):   # v*0.5+0.5 keeps negatives
        v=nt.nodes.new('ShaderNodeVectorMath'); v.operation='MULTIPLY_ADD'; nt.links.new(src,v.inputs[0]); v.inputs[1].default_value=(.5,)*3; v.inputs[2].default_value=(.5,)*3; return v.outputs[0]
    sel(lo); sc.cycles.samples=4
    for n,src in (('bk_pos',vec(g.outputs['Position'])),('bk_nrm',vec(g.outputs['Normal'])),('bk_pid',at.outputs['Fac']),('bk_grp',ag.outputs['Fac'])):
        tx.image=img(n)
        for l in list(em.inputs[0].links): nt.links.remove(l)
        nt.links.new(src,em.inputs[0]); bpy.ops.object.bake(type='EMIT',margin=10,use_selected_to_active=False)
    # AO: each moving part is baked alone, so ears/flippers leave no shadow behind when they rotate
    sc.cycles.samples=96; sc.world.light_settings.distance=.12; hi.hide_render=True
    gv=np.array([x.value for x in lo.data.attributes['grp'].data]).round(); gm=np.rint(np.array(bpy.data.images['bk_grp'].pixels[:]).reshape(RES,RES,4)[...,0]); ao=np.ones((RES,RES))
    lo.hide_render=True
    for g_ in np.unique(gv):
        c=lo.copy(); c.data=lo.data.copy(); bpy.context.collection.objects.link(c); c.hide_render=False
        bm=bmesh.new(); bm.from_mesh(c.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[v for v in bm.verts if gv[v.index]!=g_],context='VERTS'); bm.to_mesh(c.data); bm.free()
        tx.image=img('_ao'); nt.nodes.active=tx; sel(c); bpy.ops.object.bake(type='AO',margin=10,use_selected_to_active=False)
        a=np.array(tx.image.pixels[:]).reshape(RES,RES,4)[...,0]; ao[gm==g_]=a[gm==g_]; bpy.data.objects.remove(c,do_unlink=True)
    lo.hide_render=False; im=img('bk_ao'); px=np.ones((RES,RES,4),np.float32); px[...,:3]=ao[...,None]; im.pixels.foreach_set(px.ravel()); im.update()
    lo.data.materials.clear()
    for m in keep: lo.data.materials.append(m)
def maps():
    L=lambda n: np.array(bpy.data.images[n].pixels[:]).reshape(RES,RES,4)[...,:3]
    p=L('bk_pos'); return p*2-1, L('bk_nrm')*2-1, np.rint(L('bk_pid')[...,0]).astype(int), L('bk_ao')[...,0], p.sum(-1)<1e-5
def blur(a,k):
    for ax in (0,1):
        c=np.cumsum(np.pad(a,[(k+1,k) if i==ax else (0,0) for i in range(a.ndim)],mode='edge'),axis=ax)
        a=(np.take(c,range(2*k+1,c.shape[ax]),axis=ax)-np.take(c,range(0,c.shape[ax]-2*k-1),axis=ax))/(2*k+1)
    return a
def hx(h): return np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])
def mix(a,b,t): return a*(1-t[...,None])+b*t[...,None]
def write_albedo(S,col):
    n=S['name']+'Albedo'; im=bpy.data.images.get(n)
    if not im: im=bpy.data.images.new(n,RES,RES)
    px=np.ones((RES,RES,4),np.float32); px[...,:3]=np.clip(col,0,1); im.pixels.foreach_set(px.ravel()); im.update()
    im.filepath_raw=os.path.join(S['out'],S['name']+'_albedo.png'); im.file_format='PNG'; im.save()
    mat=bpy.data.materials.get(S['name']+'Mat') or bpy.data.materials.new(S['name']+'Mat'); mat.use_nodes=True; nt=mat.node_tree
    bs=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); bs.inputs['Roughness'].default_value=.55
    t=next((x for x in nt.nodes if x.type=='TEX_IMAGE'),None) or nt.nodes.new('ShaderNodeTexImage'); t.image=im; nt.links.new(t.outputs[0],bs.inputs['Base Color'])
    o=bpy.data.objects[S['name']]; o.data.materials.clear(); o.data.materials.append(mat)
# ---------- rig
def rig(S,smooth_it=12):
    o=bpy.data.objects[S['name']]; an=S['name']+'Rig'; o.parent=None; o.modifiers.clear(); o.vertex_groups.clear(); wipe(an)
    ad=bpy.data.armatures.new(an); a=bpy.data.objects.new(an,ad); bpy.context.collection.objects.link(a); sel(a); bpy.ops.object.mode_set(mode='EDIT')
    for k,(h,t,p) in S['bones'].items():
        b=ad.edit_bones.new(k); b.head=h; b.tail=t; b.use_deform=True
        if p: b.parent=ad.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT'); ad.display_type='STICK'; a.show_in_front=True
    P=getP(o.data); names=list(S['bones']); W=np.zeros((len(P),len(names))); pid=np.array([x.value for x in o.data.attributes['pid'].data]).round()
    # 1) each skin vertex belongs to the nearest construction chain, 2) then to that chain's nearest bone, 3) blend over the surface
    ch=list(S['chains'].values()); D=np.stack([chain_d(P,c['nodes'])[0] for c in ch],1); own=D.argmin(1)
    for ci,c in enumerate(ch):
        idx=np.where((own==ci)&(pid==0))[0]
        if not len(idx): continue
        seg=np.stack([chain_d(P[idx],[(*S['bones'][b][0],0),(*S['bones'][b][1],0)])[0] for b in c['bones']],1).argmin(1)
        W[idx,[names.index(c['bones'][s]) for s in seg]]=1
    e=edges(o.data); sk=pid==0
    for _ in range(S.get('weight_it',smooth_it)): W=np.where(sk[:,None],W*.4+nbavg(W,e)*.6,W)
    # fur belongs to the chest or head: limb weight fades out near pinned fur and above the shoulder, as smooth fields (no tear line)
    limb=[j for j,n in enumerate(names) if n.startswith('Leg')]; si=names.index('Spine')
    if limb:
        pins=[c for k,c in S['chains'].items() if k.startswith(tuple(S.get('pin',('bib','ruff','nape'))))]; tot=W.sum(1); keep=np.ones(len(P)); to=np.full(len(P),si)
        if pins:
            pd=np.stack([chain_d(P,c['nodes'])[0] for c in pins],1); near=pd.min(1); keep=ss(-.002,.03,near); to=np.where(near<.03,np.array([names.index(c['bones'][0]) for c in pins])[pd.argmin(1)],si)
        for j in limb:
            up=names[j].replace('_Lower','_Upper'); zs=S['bones'][up][0][2]; W[:,j]*=keep*(1-ss(zs-.015,zs+.04,P[:,2]))
        W[np.arange(len(P)),to]+=np.where(sk,tot-W.sum(1),0)
    W[(pid==3)|(pid==4),names.index('Head')]=1
    for nm,e_ in S.get('ears',{}).items():
        m=(pid==2)&(np.sign(P[:,0])==np.sign(S['lm'][nm][0][0])); W[m]=0; W[m,names.index(nm)]=1
        if e_.get('tip'):
            h,t=[np.array(q) for q in S['bones'][nm][:2]]; L=np.linalg.norm(t-h); f=ss(-.35,.35,((P-t)@((t-h)/L))/L)[m]; W[m,names.index(nm+'_Tip')]=f; W[m,names.index(nm)]=1-f
    gv=np.array([x.value for x in o.data.attributes['grp'].data]).round()
    for n,x in S.get('extras',{}).items():
        if x.get('group'): W[gv==x['group']]=0; W[gv==x['group'],names.index(x['bone'])]=1
    k=np.sort(W,1)[:,-4][:,None]; W[(W<k)|(W<.02)]=0; W/=W.sum(1,keepdims=True)
    for j,n in enumerate(names):
        g=o.vertex_groups.new(name=n)
        for i in np.nonzero(W[:,j])[0].tolist(): g.add([i],float(W[i,j]),'REPLACE')
    o.parent=a; o.modifiers.new('Armature','ARMATURE').object=a; return a
def pose(S,rots):
    """rots={bone:(axis 'X'|'Y'|'Z' in WORLD, degrees)}; {} = rest"""
    a=bpy.data.objects[S['name']+'Rig']
    for b in a.pose.bones: b.rotation_mode='QUATERNION'; b.matrix_basis=Matrix()
    for b,(ax,deg) in rots.items():
        R=a.data.bones[b].matrix_local.to_3x3(); v=R.inverted()@Vector({'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[ax])
        a.pose.bones[b].rotation_quaternion=Matrix.Rotation(math.radians(deg),3,v).to_quaternion()
    bpy.context.view_layer.update()
def stretch(S):
    """worst edge stretch in the current pose (1 = rest)"""
    o=bpy.data.objects[S['name']]; e=edges(o.data); A=getP(o.data); ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); B=getP(ev.data)
    l=lambda P:np.linalg.norm(P[e[:,0]]-P[e[:,1]],axis=1); r=l(B)/np.maximum(l(A),1e-3); return round(float(np.percentile(r,99.9)),2),round(float(r.max()),2)
# ---------- renders
VIEWS={'front':(0,-1,.08),'side':(-1,0,.08),'top':(0,-.02,1),'threequarter':(-.62,-.8,.3),'back':(0,1,.12),'rear34':(.62,.8,.3)}
def shoot(S,path,view,size=512,sil=False,ground=True,bg=(.62,.70,.78),dist=2.2,lens=70,target=None,samples=32):
    sc=bpy.context.scene; cam=bpy.data.objects.get('ShotCam'); d=unit(VIEWS.get(view,view)); o=bpy.data.objects[S['name']]
    t=np.array(target) if target is not None else np.array([0,.04,S['height']*.47])
    if target is None: dist*=max(1,S['height']/.62)   # tall animals stay in frame
    cam.location=t+d*dist; cam.rotation_euler=Vector(-d).to_track_quat('-Z','Y').to_euler(); cam.data.lens=lens; sc.camera=cam
    G=bpy.data.objects['Ground']; w=next(n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND'); gm=G.data.materials[0] if G.data.materials else None
    G.hide_render=sil or not ground; sc.render.resolution_x=sc.render.resolution_y=size; sc.render.resolution_percentage=100; sc.cycles.samples=samples; sc.cycles.use_denoising=True
    w.inputs[0].default_value=(1,1,1,1) if sil else (.95,.96,1,1); w.inputs[1].default_value=1 if sil else .6
    keep=list(o.data.materials)
    if sil:
        bm=bpy.data.materials.get('Black') or bpy.data.materials.new('Black'); bm.use_nodes=True; nt=bm.node_tree; nt.nodes.clear(); q=nt.nodes.new('ShaderNodeOutputMaterial'); em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(0,0,0,1); nt.links.new(em.outputs[0],q.inputs[0]); o.data.materials[0]=bm
    else:
        gm=bpy.data.materials.get('GroundM') or bpy.data.materials.new('GroundM'); gm.use_nodes=True
        next(n for n in gm.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs[0].default_value=(*[c**2.2 for c in bg],1); q=next(n for n in gm.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); q.inputs['Emission Color'].default_value=(.95,.97,1,1); q.inputs['Emission Strength'].default_value=.12 if min(bg)>.9 else 0; G.data.materials.clear(); G.data.materials.append(gm); G.is_shadow_catcher=False; G.scale=(20,20,1)   # a catcher ignores its own colour
    sc.render.filepath=path; sc.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
    if sil: o.data.materials[0]=keep[0]
def sheet(paths,out,cols):
    ims=[]
    for p in paths:
        i=bpy.data.images.load(p,check_existing=False); w,h=i.size; ims.append(np.array(i.pixels[:]).reshape(h,w,4)[::-1]); bpy.data.images.remove(i)
    h,w=ims[0].shape[:2]; rows=math.ceil(len(ims)/cols); A=np.ones((h*rows,w*cols,4),np.float32)
    for k,i in enumerate(ims): r,c=divmod(k,cols); A[r*h:(r+1)*h,c*w:(c+1)*w]=i
    n=bpy.data.images.new('_sheet',w*cols,h*rows); n.pixels.foreach_set(A[::-1].astype(np.float32).ravel()); n.filepath_raw=out; n.file_format='PNG'; n.save(); bpy.data.images.remove(n)
# ---------- checks and export
def checks(S):
    o=bpy.data.objects[S['name']]; P=getP(o.data); pid=np.array([x.value for x in o.data.attributes['pid'].data]).round(); isl=islands(o)
    r={'tris':len(o.data.polygons),'height':round(float(np.ptp(P[:,2])),4),'minz':round(float(P[:,2].min()),4),'islands':{int(pid[i[0]]):sum(pid[j[0]]==pid[i[0]] for j in isl) for i in isl}}
    bm=bmesh.new(); bm.from_mesh(o.data); r['nonmanifold']=sum(not e.is_manifold for e in bm.edges); bm.free()
    r['leg_slices']={}
    for z in S['leg_slices']:
        b=bpy.data.objects['Body'].data; bm=bmesh.new(); bm.from_mesh(b); c=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,z),plane_no=(0,0,1))['geom_cut']
        E=[g for g in c if isinstance(g,bmesh.types.BMEdge)]; par={v:v for g in E for v in g.verts}
        def f(x):
            while par[x]!=x: x=par[x]
            return x
        for g in E: par[f(g.verts[0])]=f(g.verts[1])
        r['leg_slices'][z]=len({f(v) for v in par}); bm.free()
    L=[sum(1 for g in v.groups if g.weight>0) for v in o.data.vertices]; r['influences']=(min(L),max(L)) if L else None
    return r
def export(S):
    pose(S,{}); o=bpy.data.objects[S['name']]; a=bpy.data.objects[S['name']+'Rig']; sel(a,o); f=os.path.join(S['out'],S['name']+'.glb')
    bpy.ops.export_scene.gltf(filepath=f,export_format='GLB',use_selection=True,export_yup=True,export_skins=True,export_animations=False,export_def_bones=False,export_attributes=False)
    d=open(f,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; J=json.loads(d[20:20+n])
    ac=J['accessors']; pr=J['meshes'][0]['primitives'][0]; p=ac[pr['attributes']['POSITION']]
    return {'bytes':len(d),'skins':len(J.get('skins',[])),'joints':[J['nodes'][j]['name'] for j in J['skins'][0]['joints']],'attrs':list(pr['attributes']),'tris':ac[pr['indices']]['count']//3,'min':p['min'],'max':p['max'],'materials':len(J['materials']),'images':len(J['images']),'prims':len(J['meshes'][0]['primitives'])}
def deliver(S,poses):
    """GLB, .blend, renders, silhouettes, pose sheet, thumb on a pale ground. Poses the rig, then returns it to rest."""
    M=S['media']; n=S['name']; J=lambda s:os.path.join(M,n+'_'+s+'.png'); V=('front','side','top','threequarter','back','rear34'); pose(S,{})
    for v in V: shoot(S,J(v),v,512,dist=1.75,samples=48); shoot(S,J('sil_'+v),v,512,sil=True,dist=1.75,samples=4)
    sheet([J(v) for v in V],J('renders_sheet'),3); sheet([J('sil_'+v) for v in V],J('silhouettes_sheet'),3)
    shoot(S,J('thumb150_on_snow'),(-.5,-.85,.25),150,bg=(.97,.98,1),dist=1.6,samples=64); shoot(S,J('thumb150'),(-.5,-.85,.25),150,dist=1.6,samples=64)
    shoot(S,J('thumb150_rear_on_snow'),(.55,.8,.3),150,bg=(.97,.98,1),dist=1.6,samples=64)
    cs=[]   # extreme-pose crops at every joint
    for i,(r,v,t,d) in enumerate(S.get('closeups',[])):
        pose(S,r); p=J('_c%d'%i); shoot(S,p,v,384,dist=d,target=t,samples=24); cs.append(p)
    if cs: sheet(cs,J('closeups_sheet'),4); [os.remove(p) for p in cs]
    ps=[]
    for i,(k,r) in enumerate(poses.items()):
        pose(S,r); print(k,'stretch p99.9/max',stretch(S)); p=J('_p%d'%i); shoot(S,p,(.75,.55,.3) if 'tail' in k else (-.8,-.6,.25),384,dist=1.8,samples=24); ps.append(p)
    sheet(ps,J('pose_sheet'),4); [os.remove(p) for p in ps]; pose(S,{}); r=export(S)
    for t in ('critterlib.py',S['file']+'_species.py',S['file']+'_paint.py','critter_run.py'):
        x=bpy.data.texts.get(t) or bpy.data.texts.new(t); x.from_string(open(os.path.join(S['out'],t)).read())
    for i in bpy.data.images:
        if i.name.startswith('bk_') or i.name==S['name']+'Albedo': i.pack()   # an unpacked albedo PNG from a later rebuild garbles an older .blend
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(S['out'],n+'.blend')); return r

# ---------- shared paint helpers. A paint file starts with globals().update(paint_begin(S)); these read those names
def paint_begin(S):
    pos,nr,pid,ao,empty=maps(); f=pos.reshape(-1,3); return dict(pos=pos,nr=nr,pid=pid,ao=blur(blur(ao,4),4),empty=empty,X=pos[...,0],Y=pos[...,1],Z=pos[...,2],NX=nr[...,0],NY=nr[...,1],NZ=nr[...,2],k=S['scale'],lm=S['lm'],flat=f,zero=np.zeros(pos.shape))
def zz(z): return (z-S['z0'])*k      # species-file height -> final height
def cd(nodes):
    d,u=chain_d(flat,S['chains'][nodes]['nodes'] if isinstance(nodes,str) else nodes); return d.reshape(Z.shape),u.reshape(Z.shape)
def eyeuv(nm):
    ce,n=map(np.array,lm[nm]); fx=unit(np.cross([0,0,1],n)); fy=np.cross(n,fx); q=pos-ce; r=S['eyes']['r']
    return (q@fx)/(r[0]*k),(q@fy)/(r[1]*k),q@n,np.sign(ce[0]),ce
def paint_face(c,lid,brow,blush,bz=-.056,bx=.108,by=1.42,bl=.6):
    """upper lid, brow stroke and blush on the skin"""
    for nm in ('EyeL','EyeR'):
        u,v,h,s,ce=eyeuv(nm); r=np.hypot(u,v); near=ss(.2,-.1,NY)*(Y<0)*(pid==0)
        c=mix(c,hx(lid),ss(.9,1.0,r)*ss(1.13,1.06,r)*ss(-.2,.35,v)*near*.85)
        if blush is not None: c=mix(c,hx(blush),np.exp(-(((X-s*bx*k)/(.022*k))**2+((Z-ce[2]-bz*k)/(.014*k))**2))*ss(0,-.4,NY)*(Y<0)*bl)
        w=u*s; t=np.clip((w+.38)/.76,0,1); cv=by+(.04 if s>0 else 0)+.16*np.sin(t*np.pi); br=ss(1,.6,np.abs(v-cv)/(.085*np.sin(np.clip(t*.9+.07,0,1)*np.pi)+.015))*(np.abs(w)<.38)
        c=mix(c,hx(brow),br*near*.9)
    return c
def paint_eyes(col,top,bot,glow,dark='2A1A2E',bounce='6A3A5A',gaze=.13,lid=None):
    """gaze turns the pupils inward (eyes set on the sides of the head would look wall-eyed). lid=(colour,height,slope,edge): painted
    upper lid above v=height+slope*outward; slope > 0 is angry, < 0 is sad or sleepy"""
    for nm in ('EyeL','EyeR'):
        u,v,h,s,ce=eyeuv(nm); r=np.hypot(u,v); o=.05*ss(0,.8,u*s)
        c=mix(zero+hx(bot),hx(top),ss(-.7,.7,v)); c=mix(c,hx(glow),ss(-.25,-.85,v)*.65); c=mix(c,hx(dark),ss(.83,.89,r-o)); c=mix(c,hx(dark),ss(.62,.57,np.hypot((u+gaze*s)/.95,v-.04)))
        c=mix(c,hx(bounce),ss(.5,.1,np.hypot(u+gaze*s,(v+.3)*1.2))*.5)
        c=mix(c,np.ones(3),ss(.26,.22,np.hypot(u+.24,v-.34))); c=mix(c,np.ones(3),ss(.12,.09,np.hypot(u-.28,v+.34)))
        if lid: q=v-(lid[1]+lid[2]*u*s); c=mix(c,hx(lid[0]),ss(-.03,.03,q)); c=mix(c,hx(lid[3]),ss(.09,.05,np.abs(q)))
        m=(pid==3)&(np.sign(X)==s); col[m]=c[m]
    return col
def paint_mouth(c,line,tongue=None,w=1.,teeth=False):
    nc=np.array(lm['Nose'][0]); mx=np.abs(X); fr=ss(.25,-.1,NY)*(Y<nc[1]+.07*k)*(pid==0); zn=nc[2]-.013*k
    m1=np.exp(-(mx/.0018)**2)*ss(zn+.004,zn,Z)*ss(zn-.014*k,zn-.009*k,Z); wz=zn-.011*k-.006*k*np.sin(np.clip(mx/(.021*k*w),0,1)*np.pi)+.004*k*ss(.015*k*w,.023*k*w,mx); m2=np.exp(-((Z-wz)/.0019)**2)*ss(.0245*k*w,.0225*k*w,mx)
    if tongue: c=mix(c,hx(tongue),ss(1,.75,np.hypot(mx/(.0075*k),(Z-(zn-.0165*k))/(.0075*k)))*(Z<wz)*fr)
    if teeth:
        q=np.maximum(mx/(.0095*k),np.abs(Z-(zn-.0185*k))/(.0085*k)); c=mix(c,hx(line),ss(1.3,1.12,q)*(Z<wz)*fr); c=mix(c,hx('FFFFFF'),ss(1.02,.9,q)*(Z<wz)*fr); c=mix(c,hx('C9B4BC'),ss(1,.9,q)*np.exp(-(mx/.0011)**2)*(Z<wz)*fr)
    return mix(c,hx(line),np.clip(m1+m2,0,1)*fr)
def paint_ears(col,base,tip,inner,tz=(.66,.95),iz=(.86,.72)):
    for nm,e in S['ears'].items():
        b,d,t,f=[np.array(q) for q in lm[nm]]; L=np.linalg.norm(t-b); h=((pos-b)@d)/L; side=np.cross(d,f)
        hh=np.clip(h*L/k/max(n[2] for n in e['nodes']),0,1)**2; w=np.interp(h*L/k,[n[2] for n in e['nodes']],[n[3] for n in e['nodes']])*e['wx']*k; lat=np.abs((pos-b)@side+(e.get('lean',0)*k*hh*(-1 if np.dot(side,np.cross(d,f))<0 else 1)))/w
        c=zero+hx(base); c=mix(c,hx(tip),ss(*tz,h)); c=mix(c,hx(inner),ss(.72,.56,lat)*ss(.1,.4,nr@f)*ss(*iz,h)); m=(pid==2)&(np.sign(X)==np.sign(b[0])); col[m]=c[m]
    return col
def finish(col,tint,strength=.34,skip=(3,)):
    """one cool AO tint per palette, never brown on pale fur"""
    d=strength*(1-ss(.1,.95,ao))*(~np.isin(pid,skip)); col=mix(col,col*hx(tint),d); col[empty]=col[~empty].mean(0); write_albedo(S,col)

def preview(S,out,extra=None,size=340):
    """quick contact sheet: front, side, 3/4, rear 3/4, face profile, front close"""
    import tempfile
    h=S['height']; ps=[]
    for i,(v,t,d) in enumerate([('front',None,1.75),('side',None,1.75),('threequarter',None,1.75),('rear34',None,1.75)]+(extra or S.get('preview') or [((-1,0,.05),(0,-.03,h*.6),1.),('front',(0,-.05,h*.5),1.05)])):
        p=os.path.join(tempfile.gettempdir(),'crp%d.png'%i); shoot(S,p,v,size,dist=d,target=t,samples=20); ps.append(p)
    sheet(ps,out,3)

# ---------- v4: play-distance markings
def eye_patch(c,color,ring=1.2,wing=((.8,.1),(1.75,.5)),w0=.42,soft=.06,amt=1.):
    """dark surround plus a tapered streak running back from the outer corner; holds the eye together at 48 px and from the side"""
    for nm in ('EyeL','EyeR'):
        u,v,h,s,ce=eyeuv(nm); near=(pid==0)&(Y<.02*k)&(np.sign(X)==s)&(np.abs(h)<.12*k); m=ss(ring+soft,ring-soft,np.hypot(u,v))
        if wing:
            a,b=np.array(wing[0]),np.array(wing[1]); ab=b-a; p=np.stack([u*s,v],-1)-a; t=np.clip((p@ab)/(ab@ab),0,1); d=np.linalg.norm(p-t[...,None]*ab,axis=-1); m=np.maximum(m,ss(soft,-soft,d-w0*(1-t)))
        c=mix(c,hx(color),m*near*amt)
    return c
