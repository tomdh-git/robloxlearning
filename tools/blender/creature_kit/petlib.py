"""v5 pet builder, exec after critterlib.py in the live Blender. Differences from v3/v4: the head and the tail are their own closed shells
(clean break line, no neck skin to crease), shapes are super-ellipsoids plus a few big cones, and weights are set per part."""
def sell(name,c,r,p=2.4,f=None,seg=64,ring=40):
    """super-ellipsoid: p=2 is an egg, 3+ is a soft box. f(unit coords)->unit coords reshapes it"""
    wipe(name); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=ring,radius=1); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); P=getP(me); P=P/((np.abs(P)**p).sum(1)**(1/p))[:,None]
    if f: P=f(P)
    setP(me,P*np.array(r)+np.array(c)); return o
def fuse(name,obs,S,fil=20,sm=6):
    sel(*obs); 
    if len(obs)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active; wipe(name) if o.name!=name else None; o.name=name; o.data.name=name; bpy.context.view_layer.update()
    remesh(o,S['voxel']); b_fillet(o,fil); b_taubin(o,sm); smooth_shade(o); return o
def parts(S):
    """(object, tri key, part id, AO group): 0 body, 6 head, 7 tail, 2 ear, 3 eye, 4 nose, 8 fang/tongue"""
    L=[('Body','body',0,0),('HeadM','head',6,1),('Tail','tail',7,4),('EarL','ear',2,2),('EarR','ear',2,3)]
    return L+[(n,k,p,1) for n,k,p in (('EyeL','eye',3),('EyeR','eye',3),('Nose','nose',4)) if n in bpy.data.objects]
def build_pet(S):
    for o in list(bpy.data.objects):
        if o.name not in ('Ground','KeySun','ShotCam'): bpy.data.objects.remove(o,do_unlink=True)
    S['lm']={}; C=S['chains']; H=S['head']
    fuse('Body',[sell('_b',*S['torso'])]+[tube('_'+k,C[k]['nodes']) for k in C if k.startswith('leg')]+[tube('_x%d'%i,n) for i,n in enumerate(S.get('body_tufts',[]))],S,S.get('body_fillet',30))
    hd=fuse('HeadM',[sell('_h',*H['skull']),sell('_m',*H['muzzle'])]+[tube('_c%d'%i,n,sc) for i,(n,sc) in enumerate(H['tufts'])],S,H.get('fillet',22),H.get('sm',6))
    b_smooth(hd,12,.5,lambda P:ss(.165,.19,np.abs(P[:,0])))
    fuse('Tail',[tube('_t%d'%i,n) for i,n in enumerate([C['tail']['nodes']]+S.get('tail_tufts',[]))],S,S.get('tail_fillet',25),8)
    ray=lambda o,d: BVHTree.FromObject(hd,bpy.context.evaluated_depsgraph_get()).ray_cast(Vector(o),Vector(d))[0]
    E=S['eyes']
    for sx,nm in ((1,'EyeL'),(-1,'EyeR')):
        n=unit((sx*E['n'][0],*E['n'][1:])); p=np.array(ray((sx*E['x'],-1,E['z']),(0,1,0))); c=p-n*E['sink']
        o=ellipsoid(nm,c,n,E['r'][0],E['r'][1],E['depth'],seg=32,ring=20); a=math.radians(E.get('roll',0))*sx
        o.data.transform(Matrix.Translation(Vector(c))@Matrix.Rotation(a,4,Vector(n))@Matrix.Translation(-Vector(c))); S['lm'][nm]=(c.tolist(),n.tolist())
    build_nose(dict(lm=S['lm'],nose=S['nose']),hd); build_ears(S,ray)
def merged(S):
    """untextured joined copy for silhouettes"""
    cp=[]
    for n,*_ in parts(S):
        o=bpy.data.objects[n]; c=o.copy(); c.data=o.data.copy(); bpy.context.collection.objects.link(c); cp.append(c)
    sel(*cp); bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; wipe(S['name']); o.name=S['name']
    m=bpy.data.materials.get('Clay') or bpy.data.materials.new('Clay'); m.use_nodes=True; o.data.materials.clear(); o.data.materials.append(m)
    for n,*_ in parts(S): hide(bpy.data.objects[n])
    return o
def rig_pet(S):
    """same bone names as v3. Head, eyes, nose: rigid on Head. Ears rigid. Tail: blended along its length. Torso and legs: blended over the skin."""
    o=bpy.data.objects[S['name']]; an=S['name']+'Rig'; o.parent=None; o.modifiers.clear(); o.vertex_groups.clear(); wipe(an)
    ad=bpy.data.armatures.new(an); a=bpy.data.objects.new(an,ad); bpy.context.collection.objects.link(a); sel(a); bpy.ops.object.mode_set(mode='EDIT')
    for k,(h,t,p) in S['bones'].items():
        b=ad.edit_bones.new(k); b.head=h; b.tail=t
        if p: b.parent=ad.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT'); ad.display_type='STICK'; a.show_in_front=True
    P=getP(o.data); N=list(S['bones']); ix=N.index; W=np.zeros((len(P),len(N))); pid=np.array([x.value for x in o.data.attributes['pid'].data]).round(); k=S['scale']; e=edges(o.data)
    b=pid==0; W[b,ix('Spine')]=1
    for q in ('FL','FR','BL','BR'):
        nd=S['chains']['leg'+q]['nodes']; up,lo='Leg%s_Upper'%q,'Leg%s_Lower'%q; zt,zk=S['bones'][up][0][2],S['bones'][lo][0][2]
        side=np.sign(nd[-1][0]); fb=-1 if q[0]=='F' else 1; ym=np.mean([S['chains']['legFL']['nodes'][-1][1],S['chains']['legBL']['nodes'][-1][1]])
        w=b*ss(zt+.012,zt-.03,P[:,2])*(P[:,0]*side>0)*((P[:,1]-ym)*fb>0); l=ss(zk+.016,zk-.016,P[:,2])
        W[:,ix('Spine')]-=w; W[:,ix(up)]+=w*(1-l); W[:,ix(lo)]+=w*l
    for _ in range(5): W=np.where(b[:,None],W*.5+nbavg(W,e)*.5,W)
    t=pid==7; u=chain_d(P,S['chains']['tail']['nodes'])[1]; c=S['tail_u']; s1=ss(c[0]-.12,c[0]+.12,u); s2=ss(c[1]-.12,c[1]+.12,u)
    W[t]=0; W[t,ix('Tail1')]=(1-s1)[t]; W[t,ix('Tail2')]=(s1*(1-s2))[t]; W[t,ix('Tail3')]=(s1*s2)[t]
    W[(pid==6)|(pid==3)|(pid==4),ix('Head')]=1
    for nm in ('EarL','EarR'): m=(pid==2)&(np.sign(P[:,0])==np.sign(S['lm'][nm][0][0])); W[m]=0; W[m,ix(nm)]=1
    q=np.sort(W,1)[:,-4][:,None]; W[(W<q)|(W<.02)]=0; W/=W.sum(1,keepdims=True)
    for j,n in enumerate(N):
        g=o.vertex_groups.new(name=n)
        for i in np.nonzero(W[:,j])[0].tolist(): g.add([i],float(W[i,j]),'REPLACE')
    o.parent=a; o.modifiers.new('Armature','ARMATURE').object=a; return a

def uv_dense(S):
    """give eyes and face more texels: small hard-edged shapes need them. Scales whole UV islands, then repacks"""
    o=bpy.data.objects[S['name']]; me=o.data; nl=len(me.loops); u=np.zeros(nl*2); lay=me.uv_layers.active.data; lay.foreach_get('uv',u); u=u.reshape(-1,2)
    vi=np.zeros(nl,int); me.loops.foreach_get('vertex_index',vi); P=getP(me); N=getN(me); pid=np.array([x.value for x in me.attributes['pid'].data]).round(); k=S['scale']
    par={}
    def f(x):
        par.setdefault(x,x)
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    key=[(int(v),round(float(a),5),round(float(b),5)) for v,(a,b) in zip(vi,u)]
    for t in range(0,nl,3): par[f(key[t])]=f(key[t+1]); par[f(key[t+1])]=f(key[t+2])
    isl={}
    for i,q in enumerate(key): isl.setdefault(f(q),[]).append(i)
    for ix in isl.values():
        v=vi[ix]; p=pid[v[0]]; s=2.4 if p==3 else 1.3 if p==4 else 1.9 if p==6 and N[v][:,1].mean()<-.45 else 1.5 if p in (6,2) else 1.
        c=u[ix].mean(0); u[ix]=c+(u[ix]-c)*s
    lay.foreach_set('uv',u.ravel()); sel(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.select_all(action='SELECT') if bpy.ops.uv.select_all.poll() else None
    bpy.ops.uv.pack_islands(margin=.006); n=uv_overlaps(o); bpy.ops.object.mode_set(mode='OBJECT'); print('uv islands',len(isl),'overlap after pack',n)
def full(S):
    build_pet(S); finalize(S); build_low(S); uv_dense(S); bake(S)
def paint(S,D):
    exec(open(D+S['file']+'_paint.py').read(),globals())
