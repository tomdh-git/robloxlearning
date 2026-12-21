"""petlib6: shared builder for every v5 creature after the first. exec after critterlib.py, petlib.py, petlib5b.py (all in the live Blender).
Rule that keeps this simple: the species dict S stays in RAW units for ever. Only meshes and bones are scaled to S['height'].
raw(P) converts final metres back to raw units, so paint and weights use the same numbers as the shape."""
import tempfile
build_fox=build_pet; finalize_fox=finalize; parts_fox=parts   # fox versions, kept before the overrides below
TMP=tempfile.gettempdir()
def rays(hd):
    t=BVHTree.FromObject(hd,bpy.context.evaluated_depsgraph_get()); return lambda o,d:t.ray_cast(Vector(o),Vector(d))[0]
def spl(Q,m=44,t=None):
    """Catmull-Rom through rows of Q"""
    Q=np.array(Q,float); n=len(Q); t=np.linspace(0,n-1,m) if t is None else np.array(t)*(n-1); i=np.clip(t.astype(int),0,n-2); f=(t-i)[:,None]; p=lambda k:Q[np.clip(k,0,n-1)]; a,b,c,d=p(i-1),p(i),p(i+1),p(i+2)
    a=np.where((i==0)[:,None],2*b-c,a); d=np.where((i==n-2)[:,None],2*c-b,d)
    return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3)
def leaf_frames(L,m=44):
    """a third of the rings sit in the round tip, so its outline survives decimation"""
    r=L.get('round',.82); j=int(m*.66); u=np.concatenate([np.linspace(0,r,j,endpoint=False),r+(1-r)*np.sin(np.linspace(0,np.pi/2,m-j))]); C=spl(L['nodes'],t=u)
    T=np.gradient(C[:,:3],u,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]
    if 'W' in L: q=u[:,None]; W=np.array(L['W'],float)*(1-q)+np.array(L.get('W2',L['W']),float)*q; W-=T*(W*T).sum(1)[:,None]
    else: F=np.tile(unit(L['F']),(len(C),1)); W=np.cross(T,F)
    W/=np.linalg.norm(W,axis=1)[:,None]; F=np.cross(W,T); w=np.maximum(C[:,3],.004)*np.sqrt(np.clip(1-np.clip((u-r)/(1-r),0,1)**2,.0,1)); w=np.maximum(w,.004)
    return C[:,:3],T,W,F,w,u
def leaf(name,L,seg=28):
    """ear or flipper: a flat blade swept along nodes (x,y,z,halfwidth). W=constant width axis (use for folds) or F=front hint. t=half thickness, cup=depth of the hollow in front"""
    wipe(name); C,T,W,F,w,u=leaf_frames(L); m=len(C); V=[]; th=np.linspace(0,2*np.pi,seg,endpoint=False)
    for i in range(m):
        t=min(L['t'],w[i]*.9)
        for a in th:
            l=math.cos(a); s=math.sin(a); n=t*math.copysign(abs(s)**.8,s)
            if s>0: n-=L.get('cup',0)*math.exp(-(l/.55)**2)*float(ss(.04,.22,u[i])*ss(.97,.78,u[i]))*s
            V.append(C[i]+W[i]*l*w[i]+F[i]*n)
    Fc=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(m-1) for j in range(seg)]; e=m*seg; V+=[C[0]-T[0]*.004,C[-1]+T[-1]*.003]
    Fc+=[(e,(j+1)%seg,j) for j in range(seg)]+[(e+1,(m-1)*seg+j,(m-1)*seg+(j+1)%seg) for j in range(seg)]
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V],[],Fc); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); b_taubin(o,4); smooth_shade(o); return o
def leaf_uv(L,P):
    """for points P in raw units: position along 0..1, sideways offset / half width, front offset"""
    C,T,W,F,w,u=leaf_frames(L,260); P=P.reshape(-1,3); out=np.zeros((len(P),3))
    for s in range(0,len(P),15000):
        q=P[s:s+15000]; i=((q[:,None]-C[None])**2).sum(-1).argmin(1); r=q-C[i]; out[s:s+15000]=np.stack([u[i],(r*W[i]).sum(1)/w[i],(r*F[i]).sum(1)],1)
    return out
EYE_IN=.05   # raw metres a hidden eye sits inside the head; move bone along its own +Y / -Y by this much (times S['scale'])
def eyes6(S,hd):
    """open eyes (lens) plus hidden closed-eye arcs on their own bones. Blink = open eyes slide in, arcs slide out, one frame"""
    ray=rays(hd); E=S['eyes']; S['lm']=S.get('lm',{})
    for sx,q in ((1,'L'),(-1,'R')):
        n=unit((sx*E['n'][0],*E['n'][1:])); p=np.array(ray((sx*E['x'],-1,E['z']),(0,1,0))); c=p-n*E['sink']
        o=ellipsoid('Eye'+q,c,n,E['r'][0],E['r'][1],E['depth'],seg=28,ring=18); a=math.radians(E.get('roll',0))*sx
        o.data.transform(Matrix.Translation(Vector(c))@Matrix.Rotation(a,4,Vector(n))@Matrix.Translation(-Vector(c))); S['lm']['Eye'+q]=(c,n)
        fx=unit(np.cross([0,0,1],n)); fy=np.cross(n,fx); N=[]
        for t in np.linspace(-1,1,9):
            g=p+fx*t*E['r'][0]*1.02+fy*E['r'][1]*(-.32+.42*t*t); h=ray(g+n*.1,-n); h=np.array(h) if h is not None else g; N.append((*(h+n*.001),.0035+.0035*(1-t*t)))
        o=tube('Shut'+q,N,seg=10); P=getP(o.data); setP(o.data,P-n*EYE_IN); smooth_shade(o)
PID=dict(Body=0,HeadM=6,EarL=2,EarR=2,EyeL=3,EyeR=3,Nose=4,Beak=4,Teeth=8,ShutL=9,ShutR=9,FlipperL=2,FlipperR=2,FootL=5,FootR=5)
def parts(S):
    """object, tri key, part id, AO group (each moving part is its own group)"""
    L=[]
    for i,n in enumerate(S['parts']): L.append((n,n,PID[n],0 if n=='Body' else 1 if n in('HeadM','Nose','Teeth') else 2+i))
    return L
def finalize(S):
    obs=[bpy.data.objects[n[0]] for n in parts(S)]; A=np.vstack([getP(o.data) for o in obs]); S['z0']=A[:,2].min(); S['scale']=S['height']/(A[:,2].max()-S['z0'])
    for (_,_,p,g),o in zip(parts(S),obs): setP(o.data,(getP(o.data)-np.array([0,0,S['z0']]))*S['scale']); set_pid(o,p); set_pid(o,g,'grp')
raw=lambda S,P:P/S['scale']+np.array([0,0,S['z0']])
fin=lambda S,p:(np.array(p)-np.array([0,0,S['z0']]))*S['scale']
def uv6(S):
    """give each island the density the species asks for, then repack"""
    o=bpy.data.objects[S['name']]; me=o.data; nl=len(me.loops); u=np.zeros(nl*2); lay=me.uv_layers.active.data; lay.foreach_get('uv',u); u=u.reshape(-1,2)
    vi=np.zeros(nl,int); me.loops.foreach_get('vertex_index',vi); P=raw(S,getP(me)); N=getN(me); pid=np.array([x.value for x in me.attributes['pid'].data]).round(); par={}
    def f(x):
        par.setdefault(x,x)
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    key=[(int(v),round(float(a),5),round(float(b),5)) for v,(a,b) in zip(vi,u)]
    for t in range(0,nl,3): par[f(key[t])]=f(key[t+1]); par[f(key[t+1])]=f(key[t+2])
    isl={}
    for i,q in enumerate(key): isl.setdefault(f(q),[]).append(i)
    for ix in isl.values(): v=vi[ix]; s=S['dens'](int(pid[v[0]]),P[v].mean(0),N[v].mean(0)); c=u[ix].mean(0); u[ix]=c+(u[ix]-c)*s
    lay.foreach_set('uv',u.ravel()); sel(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=.006); n=uv_overlaps(o); bpy.ops.object.mode_set(mode='OBJECT'); print('islands',len(isl),'uv overlap',n)
def smooth_w(o,W,b,it):
    e=edges(o.data)
    for _ in range(it): W=np.where(b[:,None],W*.5+nbavg(W,e)*.5,W)
    return W
def rig6(S):
    """S['bones'] raw; S['weights'](S,P,pid,W,ix) fills body weights; every other part is rigid or blade-blended here"""
    o=bpy.data.objects[S['name']]; an=S['name']+'Rig'; o.parent=None; o.modifiers.clear(); o.vertex_groups.clear(); wipe(an); B=dict(S['bones'])
    for q in 'LR':
        for k in ('Eye','Shut'): c,n=S['lm']['Eye'+q]; c=c-n*(EYE_IN if k=='Shut' else 0); B[k+q]=(c,c+n*.05,'Head')
    for nm,L in S.get('blades',{}).items():
        q=leaf_frames(L); C=q[0]; j=int(np.searchsorted(q[5],L['fold'])); i=int(np.searchsorted(q[5],L.get('pivot',.12))); B[nm]=(C[i],C[j],L['bone']); B[nm+'_Tip']=(C[j],C[-1],nm)
    S['allbones']=B; ad=bpy.data.armatures.new(an); a=bpy.data.objects.new(an,ad); bpy.context.collection.objects.link(a); sel(a); bpy.ops.object.mode_set(mode='EDIT')
    for k,(h,t,p) in B.items():
        b=ad.edit_bones.new(k); b.head=fin(S,h); b.tail=fin(S,t)
        if p: b.parent=ad.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT'); ad.display_type='STICK'; a.show_in_front=True
    P=raw(S,getP(o.data)); N=list(B); ix=N.index; W=np.zeros((len(P),len(N))); g=np.array([x.value for x in o.data.attributes['grp'].data]).round()
    W=S['weights'](S,o,P,g==0,W,ix)
    for n,_,_,gg in parts(S):
        m=g==gg
        if n=='Body': continue
        W[m]=0
        if n in S.get('blades',{}): L=S['blades'][n]; f=ss(L['fold']-.14,L['fold']+.14,leaf_uv(L,P[m])[:,0]); W[m,ix(n)]=1-f; W[m,ix(n+'_Tip')]=f
        elif n in B: W[m,ix(n)]=1
        else: W[m,ix('Head')]=1
    q=np.sort(W,1)[:,-4][:,None]; W[(W<q)|(W<.02)]=0; W/=W.sum(1,keepdims=True)
    for j,n in enumerate(N):
        vg=o.vertex_groups.new(name=n)
        for i in np.nonzero(W[:,j])[0].tolist(): vg.add([i],float(W[i,j]),'REPLACE')
    o.parent=a; o.modifiers.new('Armature','ARMATURE').object=a; return a
def pose6(S,rots):
    """rotation: {bone:(axis,deg)}; movement: {bone:('T',(x,y,z))} world raw metres; 'shut':True or 'L'/'R' closes eyes"""
    r=dict(rots); sh=r.pop('shut',None); mv={k:v[1] for k,v in r.items() if v[0]=='T'}; pose(S,{k:v for k,v in r.items() if v[0]!='T'}); a=bpy.data.objects[S['name']+'Rig']
    for k,t in mv.items(): a.pose.bones[k].location=a.data.bones[k].matrix_local.to_3x3().inverted()@Vector(np.array(t)*S['scale'])
    for q in 'LR':
        if sh is True or sh==q: a.pose.bones['Eye'+q].location=(0,-EYE_IN*S['scale'],0); a.pose.bones['Shut'+q].location=(0,EYE_IN*S['scale'],0)
    bpy.context.view_layer.update()
def checks6(S):
    o=bpy.data.objects[S['name']]; P=getP(o.data); bm=bmesh.new(); bm.from_mesh(o.data); nm=sum(not e.is_manifold for e in bm.edges); bm.free(); L=[sum(1 for g in v.groups if g.weight>0) for v in o.data.vertices]
    return dict(tris=len(o.data.polygons),height=round(float(np.ptp(P[:,2])),4),width=round(float(np.ptp(P[:,0])),3),minz=round(float(P[:,2].min()),4),parts=len(islands(o)),want=len(S['parts']),nonmanifold=nm,influences=(min(L),max(L)) if L else None)
def begin6(S):
    pos,nr,pid,ao,empty=maps(); p=pos/S['scale']+np.array([0,0,S['z0']]); nc=lambda n:(pid==PID[n])
    return dict(pos=p,nr=nr,pid=pid,ao=blur(blur(ao,4),4),empty=empty,x=p[...,0],y=p[...,1],z=p[...,2],NX=nr[...,0],NY=nr[...,1],NZ=nr[...,2],zero=np.zeros(pos.shape),snz=np.array(bpy.data.images['bk_snz'].pixels[:]).reshape(RES,RES,4)[...,0]*2-1,top=S['height']/S['scale']+S['z0'],plain_deep=S.get('plain_deep'),grp=np.rint(np.array(bpy.data.images['bk_grp'].pixels[:]).reshape(RES,RES,4)[...,0]).astype(int))
hard=lambda d,e=.0012:ss(-e,e,d)
def eyes_paint(S,M,c,INK,hl=((.22,.36,.36),(-.3,-.36,.15))):
    """two round highlights, both leaning the same way on both eyes"""
    for q in 'LR':
        ce,n=S['lm']['Eye'+q]; fx=unit(np.cross([0,0,1],n)); fy=np.cross(n,fx); d=M['pos']-ce; r=S['eyes']['r']; u,v=(d@fx)/r[0],(d@fy)/r[1]; t=M['zero']+INK; as_=r[1]/r[0]
        for a,b,s in hl: t=mix(t,M['zero']+1.,hard((s-np.hypot(u+a,(v-b)*as_))*r[0]))
        m=(M['pid']==3)&(np.sign(M['x'])==np.sign(ce[0])); c[m]=t[m]
    c[M['pid']==9]=INK; return c
def shade6(M,col,tint,k=.42):
    d=k*(1-ss(.1,.95,M['ao']))*(~np.isin(M['pid'],(3,8,9))); col=mix(col,col*hx(tint),d); col[M['empty']]=col[~M['empty']].mean(0); return np.clip(col,0,1)
def png(col,path):
    h,w=col.shape[:2]; px=np.ones((h,w,4),np.float32); px[...,:3]=col; n=bpy.data.images.new('_png',w,h); n.pixels.foreach_set(px.ravel()); n.filepath_raw=path; n.file_format='PNG'; n.save(); bpy.data.images.remove(n)
# ---------- finishes: same paint function, other palettes. Roles: LIGHT (face, belly), COAT, MID (shaded underside), DEEP, ACCENT, INK
def finish_palettes(M,p=None):
    """hard-edged, flat finishes: one with a pale layer settled on top, one clean yellow and amber, one with four wavy bands"""
    x,y,z=M['x'],M['y'],M['z']; H=lambda h:M['zero']+hx(h)
    snow=hard(M['snz']*.06-.0285-.004*np.sin(np.arctan2(x,y)*5),.0016); frost=lambda h:mix(H(h),H('DDF5FF'),snow)
    t=(z+.016*np.sin(x*19+y*9)+.010*np.sin(x*33-y*25+1.3))/M.get('top',.64); cols=[hx(h) for h in ('FF6FD0','A07CFF','38C6FF','35F0B4')]; au=M['zero']+cols[0]
    for i,e in ((1,.20),(2,.42),(3,.64)): au=mix(au,cols[i],hard((t-e)*.6,.0016))
    return dict(Frosted=dict(LIGHT=H('C8F5FC'),COAT=frost('54D3EA'),MID=H('7ADDEE'),DEEP=H('118FB4') if M.get('plain_deep') else frost('118FB4'),ACCENT=H('2468D8'),INK=hx('0E2F4F'),TINT='5CB6D8'),
      Golden=dict(LIGHT=H('FFF6BE'),COAT=H('FFD21F'),MID=H('FFE266'),DEEP=H('E88A00'),ACCENT=H('FF6A1F'),INK=hx('3B1A08'),TINT='F0A040'),
      Aurora=dict(LIGHT=H('E9FFF8'),COAT=au,MID=H('A9F5E2'),DEEP=H('3B1E93'),ACCENT=H('FF6FD0'),INK=hx('17103A'),TINT='7A66E0'))
def paint6(S,only=None):
    M=begin6(S); t=S['paint'](S,M,S['pal'](M)); write_albedo(S,shade6(M,t,S['tint']))
    for n,p in finish_palettes(M).items(): png(shade6(M,S['paint'](S,M,p),p['TINT'],.36),os.path.join(S['out'],S['name']+'_'+n+'.png'))
def base6(S):
    for o in list(bpy.data.objects):
        if o.name not in ('Ground','KeySun','ShotCam'): bpy.data.objects.remove(o,do_unlink=True)
    S['lm']={}; S['shape'](S)
    for n,L in S.get('blades',{}).items(): leaf(n,L)
    finalize(S)
def bake_snz(o):
    """smoothed up-facing amount, baked to bk_snz: the settled-layer edge follows it, so it stays clean on a decimated mesh. Needs the CritterBake material that bake() makes"""
    me=o.data; n=getN(me); e=edges(me)
    for _ in range(10): n=n*.4+nbavg(n,e)*.6
    n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; a=me.attributes.get('snz') or me.attributes.new('snz','FLOAT','POINT'); a.data.foreach_set('value',(n[:,2]*.5+.5).tolist())
    mat=bpy.data.materials['CritterBake']; nt=mat.node_tree; em=next(q for q in nt.nodes if q.type=='EMISSION'); tx=next(q for q in nt.nodes if q.type=='TEX_IMAGE'); at=nt.nodes.new('ShaderNodeAttribute'); at.attribute_name='snz'
    i=bpy.data.images.get('bk_snz'); i and bpy.data.images.remove(i); tx.image=bpy.data.images.new('bk_snz',RES,RES,float_buffer=True,is_data=True); nt.nodes.active=tx
    for l in list(em.inputs[0].links): nt.links.remove(l)
    nt.links.new(at.outputs['Fac'],em.inputs[0]); keep=list(me.materials); me.materials.clear(); me.materials.append(mat); hr=o.hide_render; o.hide_render=False; o.hide_set(False)
    bpy.context.scene.render.engine='CYCLES'; sel(o); bpy.ops.object.bake(type='EMIT',margin=10,use_selected_to_active=False); o.hide_render=hr; me.materials.clear(); [me.materials.append(m) for m in keep]
def lows6(S): build_low(S); uv6(S); bake(S); bake_snz(bpy.data.objects[S['name']])
def setmat(S,path=None):
    """show a finish on the model (None = normal)"""
    m=bpy.data.materials[S['name']+'Mat']; t=next(n for n in m.node_tree.nodes if n.type=='TEX_IMAGE'); t.image=bpy.data.images.load(path,check_existing=False) if path else bpy.data.images[S['name']+'Albedo']
def clay(S):
    """flat palette-free look at the shape before any paint"""
    return merged(S)
def grid(S,out,views=('front','threequarter','side','rear34'),size=330,sil=True,dist=1.75,**kw):
    ps=[]
    for v in views: p=os.path.join(TMP,'g_%d.png'%len(ps)); shoot(S,p,v,size,dist=dist,samples=20,**kw); ps.append(p)
    if sil:
        for v in views: p=os.path.join(TMP,'g_%d.png'%len(ps)); shoot(S,p,v,size,sil=True,dist=dist,samples=4); ps.append(p)
    sheet(ps,out,len(views))
def poses6(S,out,P=None,size=320):
    ps=[]
    for k,r in (P or S['poses']).items():
        r=dict(r); v=r.pop('view','threequarter'); pose6(S,r); mz=float(getP(bpy.data.objects[S['name']].evaluated_get(bpy.context.evaluated_depsgraph_get()).data)[:,2].min()); print(k,'| stretch p99.9,max',stretch(S),'| lowest z %.3f'%mz)
        p=os.path.join(TMP,'p6_%d.png'%len(ps)); shoot(S,p,v,size,dist=1.8,samples=16); ps.append(p)
    pose6(S,{}); sheet(ps,out,4)
def save6(S):
    for t in ('critterlib.py','petlib.py','petlib5b.py','petlib6.py',S['file']+'_species.py'):
        x=bpy.data.texts.get(t) or bpy.data.texts.new(t); x.from_string(open(os.path.join(S['out'],t),encoding='utf-8').read())
    for i in bpy.data.images:
        if i.name.startswith('bk_') or i.name==S['name']+'Albedo': i.pack()
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(S['out'],S['name']+'.blend'))
def fox_finishes(D,name='ArcticFox_v5c'):
    """run from stage.blend after the fox species files. Re-bakes on the mesh stored in the fox .blend, so the UVs match the shipped GLB. Returns the mean difference between a repaint with normal colours and the shipped albedo (must be ~0)"""
    g=globals(); S=g['make'](); bpb=g['build_fox']; q=g['parts']; g['parts']=parts_fox; bpb(S); g['finalize_fox'](S); g['parts']=q
    for p in parts_fox(S): hide(bpy.data.objects[p[0]])   # visible copies would blotch the AO bake
    with bpy.data.libraries.load(D+name+'.blend') as (a,b): b.objects=[name,'High']
    o=b.objects[0]; bpy.context.scene.collection.objects.link(o); o.parent=None; o.modifiers.clear(); o.matrix_world=Matrix(); h=b.objects[1]; bpy.context.scene.collection.objects.link(h); h.name='High'; o.name=name; bake(S); bake_snz(o); k=S['scale']; pos,nr,pid,ao,empty=maps()
    M=dict(x=pos[...,0]/k,y=pos[...,1]/k,z=pos[...,2]/k+S['z0'],NZ=nr[...,2],zero=np.zeros(pos.shape),snz=np.array(bpy.data.images['bk_snz'].pixels[:]).reshape(RES,RES,4)[...,0]*2-1,top=S['height']/k+S['z0'])
    src=open(D+'arcticfox_v5c_paint.py',encoding='utf-8').read(); i=src.index('WHITE,MID,BLUE'); j=src.index('\n',i); src=src[:i]+'WHITE,MID,BLUE,PINK,INK=_PAL'+src[j:]; res={}
    def run(pal,tint,st):   # the fox paint file works on globals, so run it there; use a fresh G afterwards
        g.update(S=S,_PAL=pal,finish=lambda col,t,s:res.update(c=shade6(dict(ao=g['ao'],pid=g['pid'],empty=g['empty']),col,tint or t,st or s))); exec(src,g); return res['c']
    c=run([hx(h) for h in ('EAF2FF','A0BEF1','2B4BB5','FF8FA3','17173A')],None,None); i=bpy.data.images.load(D+name+'_albedo.png'); A=np.array(i.pixels[:]).reshape(RES,RES,4)[...,:3]; d=float(np.abs(A-c)[~empty].mean())
    for n,p in finish_palettes(M).items():
        ps=[p['LIGHT'],p['COAT'],p['DEEP'],p['ACCENT'],p['INK']]; png(run(ps,p['TINT'],.36),os.path.join(D,name+'_'+n+'.png'))
    return d

# ---------- family check, on the re-imported GLBs (needs exec of readtest.py for Stage)
def set_tex(mesh,path):
    t=next(q for q in mesh.data.materials[0].node_tree.nodes if q.type=='TEX_IMAGE'); t.image=bpy.data.images.load(path,check_existing=True); t.image.colorspace_settings.name='sRGB'
def family_sheets(D,R,M,tag='family'):
    """R={name:(armature,mesh)}. Writes <tag>_lineup.png (4 angles x 3 lights), <tag>_finishes.png, <tag>_60px.png (black and colour at 60 px, shown 3x)"""
    N=list(R); Y={'front':0,'34':38,'side':90,'rear':200}; mats={n:R[n][1].data.materials[0] for n in N}
    for n in N: next(q for q in mats[n].node_tree.nodes if q.type=='BSDF_PRINCIPLED').inputs['Roughness'].default_value=.6; set_tex(R[n][1],D+n+'_albedo.png')
    def place(dx,yaw):
        for i,n in enumerate(N): a=R[n][0]; a.rotation_mode='XYZ'; a.location=((i-(len(N)-1)/2)*dx,0,0); a.rotation_euler=(0,0,math.radians(yaw))
    with Stage() as s:
        for n in N: R[n][1].hide_render=False
        rows=[]
        for l in ('snow','dusk','bright'):
            s.light(l); r=[]
            for y in Y.values(): place(.74,y); r.append(s.shot((0,-1,.27),480,170,200,(0,0,.27)))
            rows.append(np.concatenate([np.concatenate(r[:2],1),np.concatenate(r[2:],1)],0) if 0 else np.concatenate(r,1))
        _save(np.concatenate(rows,0),os.path.join(M,tag+'_lineup.png')); rows=[]; s.light('snow')
        for f in ('albedo','Frosted','Golden','Aurora'):
            for n in N: set_tex(R[n][1],D+n+'_'+f+'.png')
            r=[]
            for y in (38,200): place(.74,y); r.append(s.shot((0,-1,.27),660,230,290,(0,0,.28)))
            rows.append(np.concatenate(r,1))
        _save(np.concatenate(rows,0),os.path.join(M,tag+'_finishes.png')); rows=[]
        for f in ('black','albedo','Frosted','Golden','Aurora'):
            for n in N:
                if f=='black':
                    b=bpy.data.materials.get('Blk') or bpy.data.materials.new('Blk'); b.use_nodes=True; nt=b.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(0,0,0,1); nt.links.new(e.outputs[0],o.inputs[0]); R[n][1].data.materials[0]=b
                else: R[n][1].data.materials[0]=mats[n]; set_tex(R[n][1],D+n+'_'+f+'.png')
            r=[]
            for y in (0,38,90): place(.74,y); r.append(s.shot((0,-1,.27),240,76,60/.56,(0,0,.28)))
            rows.append(np.concatenate(r,1))
        _save(np.kron(np.concatenate(rows,0),np.ones((2,2,1))),os.path.join(M,tag+'_60px.png'))
    for n in N: set_tex(R[n][1],D+n+'_albedo.png')
    place(0,0)
