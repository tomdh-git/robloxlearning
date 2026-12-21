"""petlib8: helpers added for lynx, seal, walrus, narwhal, bear, golem, dragon. exec after petlib7.py.
start(name) -> G['S'] with libraries and one species file loaded. shape_test(S) -> clay sheet plus a 60 px black line-up with the finished animals."""
DONE=['ArcticFox_v5d','SnowBunny_v5b','PenguinChick_v5b','ReindeerCalf_v5','SnowOwl_v5','FrostLynx_v5','SealPup_v5','TinyWalrus_v5','Narwhal_v5','PolarBearCub_v5','IceGolem_v5','FrostDragon_v5']
PID.update(FistL=16,FistR=16,GemL=12,GemR=12,GemB=12,Tree=17,Core=18,ArmL=15,ArmR=15,StacheL=14,StacheR=14,Extra=12,Horn=10,TuskL=10,TuskR=10,Tongue=13,Teeth=8)
_parts7=parts
def parts(S): return [(n,k,p,1 if n.startswith(('Tongue','Horn','Tusk','Brow')) else g) for n,k,p,g in _parts7(S)]
def flat_eyes(S,top=.35,tilt=0.,bottom=None):
    """flat upper lid (smug, sleepy). top = cut height as a share of the half height; tilt lifts the outer (+) or inner (-) corner"""
    for q,sx in (('L',1),('R',-1)):
        o=bpy.data.objects['Eye'+q]; c,n=S['lm']['Eye'+q]; fx=unit(np.cross([0,0,1],n)); fy=np.cross(n,fx); P=getP(o.data); d=P-c; r=S['eyes']['r']; u,v=d@fx/r[0],d@fy/r[1]; out=u*np.sign(fx[0])*sx
        lim=top+tilt*out; nv=np.where(v>lim,lim+(v-lim)*.10,v)
        if bottom is not None: nv=np.where(nv<bottom,bottom+(nv-bottom)*.1,nv)
        setP(o.data,P+np.outer((nv-v)*r[1],fy)); smooth_shade(o)
def arc_eyes(S,hd,up=.0085,r=None):
    """happy arcs as the normal eyes (EyeL/R) and relaxed sleeping arcs as ShutL/R, on the same bones as every other animal"""
    ray=rays(hd); E=S['eyes']; S['lm']=S.get('lm',{})
    for sx,q in ((1,'L'),(-1,'R')):
        n=unit((sx*E['n'][0],*E['n'][1:])); p=np.array(ray((sx*E['x'],-1,E['z']),(0,1,0))); S['lm']['Eye'+q]=(p,n); fx=unit(np.cross([0,0,1],n)); fy=np.cross(n,fx)
        for nm,k,th in (('Eye',1,up),('Shut',-1,.0062)):
            N=[]
            for t in np.linspace(-1,1,11):
                g=p+fx*t*E['r'][0]+fy*E['r'][1]*(k*(.55-1.15*abs(t)**2.2)*(1 if k>0 else .55)); h=ray(g+n*.1,-n); h=np.array(h) if h is not None else g; N.append((*(h+n*.0015),th*(.62+.38*(1-t*t))))
            o=tube(nm+q,N,seg=12)
            if nm=='Shut': setP(o.data,getP(o.data)-n*EYE_IN)
            smooth_shade(o)
def dent(o,f,depth,n=(0,1,0),it=3):
    """sculpt an open mouth: f(x,z,y)->0..1 inside the lip line; pushes the skin inward"""
    P=getP(o.data); w=f(P[:,0],P[:,2],P[:,1]); P=P+np.outer(w*depth,unit(n)); setP(o.data,P); e=edges(o.data); m=(w>0)&(w<1)
    for _ in range(it): P=np.where(m[:,None],P*.5+nbavg(P,e)*.5,P)
    setP(o.data,P); smooth_shade(o)
def legs_w(S,P,b,W,ix,L):
    """four-leg weights. L[q]=(x side, front?, z where the leg starts to follow, z of full follow, knee z, y split)"""
    for q,(sx,front,z1,z0,zk,ym) in L.items():
        nd=S['chains']['leg'+q]['nodes']; up,lo='Leg%s_Upper'%q,'Leg%s_Lower'%q
        w=b*ss(.05,-.01,chain_d(P,nd)[0])*(ss(ym+.015,ym-.015,P[:,1]) if front else ss(ym-.015,ym+.015,P[:,1]))*ss(z1,z0,P[:,2])*ss(0,.03,P[:,0]*sx); l=ss(zk+.025,zk-.025,P[:,2])
        W[:,ix('Spine')]-=w; W[:,ix(up)]+=w*(1-l); W[:,ix(lo)]+=w*l
    return W
def build(S,D):
    """go() with a short printout, then fitlook()"""
    import io,contextlib
    b=io.StringIO()
    with contextlib.redirect_stdout(b): go(S)
    print('\n'.join(l for l in b.getvalue().splitlines() if l and 'Info' not in l)); print('blink distance %.4f scale %.4f'%(EYE_IN*S['scale'],S['scale'])); return fitlook(D,S['name'])
def blk():
    b=bpy.data.materials.get('Blk') or bpy.data.materials.new('Blk'); b.use_nodes=True; nt=b.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(0,0,0,1); nt.links.new(e.outputs[0],o.inputs[0]); return b
def sil60(S,out,names=None):
    """black line-up at 60 px with every finished animal, shown 3x. The new animal is last"""
    names=[n for n in (names or DONE) if n!=S['name']]; me=bpy.data.objects[S['name']]; tmp=[]; b=blk(); ob=[]
    for n in names:
        old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(S['out'],n+'.glb')); new=[o for o in bpy.data.objects if o not in old]; tmp+=new; m=[o for o in new if o.type=='MESH' and o.find_armature()][0]; m.data.materials[0]=b; ob.append((m.find_armature(),m))
    c=me.copy(); c.data=me.data.copy(); c.parent=None; c.modifiers.clear(); bpy.context.scene.collection.objects.link(c); c.data.materials.clear(); c.data.materials.append(b); tmp.append(c); ob.append((c,c)); N=len(ob); rows=[]
    with Stage() as s:
        s.light('snow')
        for _,m in ob: m.hide_render=False
        for y in (0,38,90,200):
            for i,(a,m) in enumerate(ob): a.rotation_mode='XYZ'; a.location=((i-(N-1)/2)*.85,0,0); a.rotation_euler=(0,0,math.radians(y))
            rows.append(s.shot((0,-1,.27),int(N*91),80,60/.56,(0,0,.30)))
    _save(np.kron(np.concatenate([np.concatenate(rows[:2],1),np.concatenate(rows[2:],1)],0),np.ones((2,2,1))),out)
    for o in tmp: bpy.data.objects.remove(o,do_unlink=True)
def shape_test(S):
    base6(S); merged(S); M=S['media']+'\\'; grid(S,M+S['name']+'_shape.png',size=400); sil60(S,M+S['name']+'_shape60.png'); o=bpy.data.objects[S['name']]; print('width',round(o.dimensions.x,3),'depth',round(o.dimensions.y,3),'islands',len(islands(o)),'want',len(S['parts']))
def closeup(D,n,L,J,R,P,out,size=420):
    """one animal, four versions, front three-quarter / side / rear, from its re-imported GLB with the fitted add-ons"""
    X=dress(R,P,{n:J[n]}); a,m=R[n]; a.rotation_mode='XYZ'; rows=[]
    with Stage() as s:
        s.light('snow'); sky(True); m.hide_render=False
        for fi in (None,'Frosted','Golden','Aurora'):
            surface(D,n,m,fi); r=[]
            for (k,f),O in X.items():
                for q in O: q.hide_render=f!=fi
            for y in (0,32,90,200): a.rotation_euler=(0,0,math.radians(y)); swing_bones(a,OPEN.get(n,{}) if y==200 else {}); r.append(s.shot((0,-1,.27),size,size,size/1.02,(0,0,.36)))
            rows.append(np.concatenate(r,1))
        sky(False)
    _save(np.concatenate(rows,0),out); a.rotation_euler=(0,0,0); swing_bones(a,{}); return X
def fitlook(D,n,out=None):
    """re-imports the GLB into an emptied scene, measures it, fits the add-ons, merges the result into rare_fitting.json and renders the four versions"""
    M=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(D))),'media','models','critters_v5')+'\\'; R,P=load_all(D,[n],M); a,m=R[n]; W=np.array([m.matrix_world@v.co for v in m.data.vertices])
    im=next(q for q in m.data.materials[0].node_tree.nodes if q.type=='TEX_IMAGE').image; A=np.array(im.pixels[:]); B=bpy.data.images.load(D+n+'_albedo.png',check_existing=False); B=np.array(B.pixels[:])
    print('REIMPORT',n,'tris',sum(len(p.vertices)-2 for p in m.data.polygons),'size',np.ptp(W,0).round(3),'min z',W[:,2].min().round(4),'bones',len(a.data.bones),'texture',tuple(im.size),'diff',round(float(np.abs(A-B).mean()),5),'unweighted',sum(1 for v in m.data.vertices if not v.groups))
    T=D+'rare_addons\\_tmp_fit.json'; J=fit_table(R,{n:FIT[n]},T); F=D+'rare_addons\\rare_fitting.json'; old=json.load(open(F)); old.update(json.load(open(T))); json.dump(old,open(F,'w'),indent=1); os.remove(T)
    for fi,L in J[n].items(): print(fi,'add-on tris',sum(sum(len(p.vertices)-2 for p in P[e['piece']].data.polygons) for e in L))
    closeup(D,n,FIT[n],J,R,P,out or M+n+'_versions.png'); return R,P,J
FIT['FrostLynx_v5']=dict(
  Frosted=[('head','Frosted_Crystals','Head',(0,-.05,1),(0,0,-1),.006,(6,8,20),.78),('ruff','Frosted_Icicles','Head',(.168,-.098,.1),(0,0,1),.012,(0,0,10),.62),('ruff','Frosted_Icicles','Head',(-.168,-.098,.1),(0,0,1),.012,(0,0,-10),.5),('back','Frosted_Crystals','Spine',(0,.06,.5),(0,0,-1),.012,(-25,0,40),.95)],
  Golden=[('head','Golden_Crown','Head',(.0,-.065,1),(0,0,-1),.008,(0,11,0),.86),('neck','Golden_Collar','Spine',(0,-.052,.205),None,0,(16,0,0),(1.22,1.1,1.1)),('chest','Golden_Medal','Spine',(0,-.176,.150),None,0,(-8,0,0),1.1)],
  Aurora=[('head','Aurora_Antlers','Head',(0,-.05,1),(0,0,-1),.004,(6,0,0),1.25),('back','Aurora_Zigzag','Head',(0,1,.33),(0,-1,0),.004,(-85,0,0),.8),('float1','Aurora_Star','Spine',(-.25,.13,.30),None,0,(0,15,0),1.2),('float2','Aurora_Star','Spine',(.26,.13,.22),None,0,(0,-12,0),1.4),('float3','Aurora_Star','Spine',(.24,.12,.44),None,0,(0,25,0),1.0)])
FIT['SealPup_v5']=dict(
  Frosted=[('head','Frosted_Crystals','Head',(0,-.05,1),(0,0,-1),.008,(6,8,20),.85),('fluke','Frosted_Icicles','Tail2',(.115,.315,0),(0,0,1),.010,(0,0,20),.7),('fluke','Frosted_Icicles','Tail2',(-.115,.315,0),(0,0,1),.010,(0,0,-20),.6),('back','Frosted_Crystals','Spine',(0,.10,.6),(0,0,-1),.012,(-30,0,40),.95)],
  Golden=[('head','Golden_Crown','Head',(.0,-.065,1),(0,0,-1),.012,(0,13,0),1.12),('neck','Golden_Collar','Spine',(0,-.034,.215),None,0,(20,0,0),(1.42,1.36,1.2)),('chest','Golden_Medal','Spine',(0,-.180,.135),None,0,(-4,0,0),1.15)],
  Aurora=[('head','Aurora_Antlers','Head',(0,-.05,1),(0,0,-1),.006,(6,0,0),1.2),('back','Aurora_Zigzag','Head',(-.032,1,.40),(0,-1,0),.004,(-80,0,0),.55),('float1','Aurora_Star','Spine',(-.26,.10,.30),None,0,(0,15,0),1.2),('float2','Aurora_Star','Spine',(.26,.13,.26),None,0,(0,-12,0),1.4),('float3','Aurora_Star','Spine',(.22,.12,.44),None,0,(0,25,0),1.0)])

def build_light_tusk(out):
    """Aurora_Tusk: a curl of light that grows from the tip of an animal's own tusk or horn. Starts along +Z, bends to +X, star at the end"""
    global ADD; ADD=out; p=Piece(); B=[(0,0,-.014),(.004,0,.030),(.024,0,.072),(.060,0,.100),(.102,0,.108)]; p.rings(B,[.0165,.0175,.0155,.0125,.009],6,0,[0,.25,.5,.75,.95],True); p.star((.128,0,.112),.050,1,.7,5,.4)
    o=piece_make('Aurora_Tusk',p,[('12C9B0','38A8FF'),('FFB400','FFE45C')],dict(glow=.55,rough=.5)); return len(o.data.polygons)
FIT['TinyWalrus_v5']=dict(
  Frosted=[('head','Frosted_Crystals','Head',(0,-.005,1),(0,0,-1),.008,(0,8,20),.82),('moustache','Frosted_Icicles','StacheL',(.195,-.118,.29),(0,0,1),.012,(0,0,10),.62),('moustache','Frosted_Icicles','StacheR',(-.195,-.118,.29),(0,0,1),.012,(0,0,-10),.5),('back','Frosted_Crystals','Spine',(0,1,.225),(0,-1,0),.014,(-52,0,0),.9)],
  Golden=[('head','Golden_Crown','Head',(.0,-.015,1),(0,0,-1),.012,(0,12,0),1.12),('neck','Golden_Collar','Spine',(0,.0,.262),None,0,(6,0,0),(1.46,1.30,1.2)),('chest','Golden_Medal','Spine',(0,-1,.118),(0,1,0),.002,(6,0,0),1.15)],
  Aurora=[('tusk','Aurora_Tusk','Head',(.038,-.159,.186),None,0,(180,-62,-10),.95),('tusk','Aurora_Tusk','Head',(-.0425,-.164,.236),None,0,(0,-118,10),.90),('halo1','Aurora_Star','Head',(0,.02,.60),None,0,(0,0,0),1.5),('halo2','Aurora_Star','Head',(.115,.02,.555),None,0,(0,20,0),1.05),('halo3','Aurora_Star','Head',(-.115,.02,.555),None,0,(0,-20,0),1.05),('back','Aurora_Zigzag','Head',(0,1,.38),(0,-1,0),.004,(-88,0,0),.65),('float1','Aurora_Star','Spine',(-.27,.12,.30),None,0,(0,15,0),1.1),('float2','Aurora_Star','Spine',(.27,.12,.33),None,0,(0,-12,0),1.2)])
def screw(name,a,b,r0,r1,turns,ridge=.17,starts=1,seg=36,rings=120,bend=(0,0,0)):
    """spiral horn with real ridges. Returns the object and field(P) -> (0..1 along, phase 0..1 of the ridge) so the paint follows the modelled groove"""
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); t=(b-a)/L; u=unit(np.cross(t,(1,0,0))); w=np.cross(t,u); bd=np.array(bend,float)
    ctr=lambda s:a+np.outer(s,b-a)+np.outer(s*s,bd); rad=lambda s:(r0+(r1-r0)*s**.85)*np.sqrt(np.clip(1-np.clip((s-.95)/.05,0,1)**2,.02,1)); ph=lambda s,th:((starts*th/(2*np.pi)-turns*s**.9)%1)
    s=np.linspace(0,1,rings); th=np.linspace(0,2*np.pi,seg,endpoint=False); C=ctr(s); V=[]
    for i in range(rings):
        q=ph(s[i],th); R=rad(s[i])*(1+ridge*(np.abs(np.sin(np.pi*q))**.7-.55)); V+=list(C[i]+np.outer(R*np.cos(th),u)+np.outer(R*np.sin(th),w))
    F=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(rings-1) for j in range(seg)]; n=len(V); V+=[C[0],C[-1]+t*.003]; F+=[(n,(j+1)%seg,j) for j in range(seg)]+[(n+1,(rings-1)*seg+j,(rings-1)*seg+(j+1)%seg) for j in range(seg)]
    wipe(name); me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V],[],F); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); smooth_shade(o)
    def field(P):
        z=np.clip((P-a)@t/L,0,1); d=P-ctr(z); return z,ph(z,np.arctan2(d@w,d@u))
    return o,field
def speckle(S,ob,keep,rmin,rmax,gap,seed=4,n=4000):
    """spots centred on real skin points, at least gap apart. keep(P)->0..1 chance, also scales the radius"""
    P=getP(bpy.data.objects[ob].data); g=np.random.default_rng(seed); out=[]
    for i in g.choice(len(P),min(n,len(P)),replace=False):
        k=float(keep(P[i:i+1])[0]); r=rmin+(rmax-rmin)*k*g.uniform(.45,1)
        if k>0 and g.random()<k and all(np.linalg.norm(P[i]-q)>gap+r+s for q,s in out): out.append((P[i],r))
    return out
FIT['Narwhal_v5']=dict(
  Frosted=[('head','Frosted_Crystals','Head',(.0,-.02,1),(0,0,-1),.008,(-8,0,20),.95),('fluke','Frosted_Icicles','Tail2',(.125,.308,.28),(0,0,1),.010,(0,0,20),.75),('fluke','Frosted_Icicles','Tail2',(-.125,.308,.28),(0,0,1),.010,(0,0,-20),.62),('back','Frosted_Crystals','Spine',(0,.15,.30),(0,0,-1),.012,(-25,0,40),.8)],
  Golden=[('horn','Golden_Crown','Horn',(0,-.152,.366),None,0,(25,0,0),.94),('tail','Golden_Collar','Tail2',(0,.305,.262),None,0,(6,0,0),(.64,.64,1.0)),('chest','Golden_Medal','Head',(0,-1,.066),(0,1,0),.002,(22,0,0),1.15)],
  Aurora=[('horn','Aurora_Star','Horn',(0,-.283,.628),None,0,(0,0,0),1.6),('horn2','Aurora_Star','Horn',(.085,-.215,.505),None,0,(0,18,0),.85),('horn3','Aurora_Star','Horn',(-.095,-.185,.435),None,0,(0,-16,0),1.05),('fluke','Aurora_Tusk','Tail2',(.160,.328,.388),None,0,(0,-45,180),1.1),('fluke','Aurora_Tusk','Tail2',(-.160,.328,.388),None,0,(0,-45,0),1.1),('back','Aurora_Zigzag','Tail1',(0,1,.195),(0,-1,0),.004,(-82,0,0),.6),('float1','Aurora_Star','Spine',(-.30,.02,.36),None,0,(0,15,0),1.2),('float2','Aurora_Star','Spine',(.30,.04,.30),None,0,(0,-12,0),1.35)])
FIT['PolarBearCub_v5']=dict(
  Frosted=[('head','Frosted_Crystals','Head',(0,-.02,1),(0,0,-1),.008,(4,8,20),.82),('arm','Frosted_Icicles','ArmL',(.195,-.045,.1),(0,0,1),.010,(0,0,15),.72),('arm','Frosted_Icicles','ArmR',(-.205,-.048,.1),(0,0,1),.010,(0,0,-15),.6),('back','Frosted_Crystals','Spine',(0,1,.285),(0,-1,0),.014,(-50,0,0),.85)],
  Golden=[('head','Golden_Crown','Head',(.0,-.025,1),(0,0,-1),.010,(0,12,0),1.0),('neck','Golden_Collar','Spine',(0,-.007,.302),None,0,(6,0,0),(1.26,1.14,1.2)),('chest','Golden_Medal','Spine',(0,-1,.245),(0,1,0),.002,(-10,0,0),1.0)],
  Aurora=[('head','Aurora_Antlers','Head',(0,-.02,1),(0,0,-1),.004,(6,0,0),1.2),('back','Aurora_Zigzag','Head',(0,1,.42),(0,-1,0),.004,(-86,0,0),.75),('float1','Aurora_Star','Spine',(-.29,.12,.17),None,0,(0,15,0),1.3),('float2','Aurora_Star','Spine',(.28,.12,.20),None,0,(0,-12,0),1.45),('float3','Aurora_Star','Spine',(-.24,.13,.47),None,0,(0,25,0),1.0)])
class Rock:
    """soft-edged boulder: an ellipsoid cut by m flat faces. facet(P) gives the face under each point, so paint can tint whole faces with exact edges"""
    def __init__(s,c,r,seed,m=15,k=34,j=.32,flat=None):
        g=np.random.default_rng(seed); i=np.arange(m)+.5; ph=np.arccos(1-2*i/m); th=np.pi*(1+5**.5)*i; N=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1)+g.normal(0,j,(m,3)); s.N=N/np.linalg.norm(N,axis=1)[:,None]; s.d=g.uniform(.84,.98,m); s.c=np.array(c,float); s.r=np.array(r,float); s.k=k; s.t=g.random(m)
        if flat: q=s.N[:,2].argmin(); s.N[q]=(0,0,-1); s.d[q]=flat   # level underside, so it can stand
    def gauge(s,P): return np.clip(((P-s.c)/s.r)@s.N.T,0,None)/s.d
    def mesh(s,name,seg=72,ring=48):
        wipe(name); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=ring,radius=1); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
        U=getP(me); q=np.clip(U@s.N.T,0,None)/s.d; R=np.minimum((q**s.k).sum(1)**(-1/s.k),1.12); setP(me,U*R[:,None]*s.r+s.c); return o
def facets(rocks,P):
    """tone 0..1 of the face under each point, from whichever boulder the point lies on"""
    b=np.full(len(P),9.); t=np.zeros(len(P))
    for r in rocks: q=r.gauge(P); g=np.abs(q.max(1)-1); m=g<b; b[m]=g[m]; t[m]=r.t[q[m].argmax(1)]
    return t
def prism(name,a,d,h,r,tw=0,n=6):
    """ice crystal: six-sided, slightly wider in the middle, off-centre point"""
    a=np.array(a,float); d=unit(d); u=unit(np.cross(d,(.31,.2,.9))); w=np.cross(d,u); V=[]; L=[(0,.78),(.62*h,1.),(.80*h,.86)]
    for s,k in L: V+=[a+d*s+r*k*(math.cos(t+tw)*u+math.sin(t+tw)*w) for t in np.linspace(0,2*np.pi,n,endpoint=False)]
    V+=[a+d*h+u*r*.18]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(2) for j in range(n)]+[(2*n+j,2*n+(j+1)%n,3*n) for j in range(n)]+[tuple(range(n))[::-1]]
    wipe(name); me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V],[],F); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return o
def heart(name,c,n,w,th):
    """puffy heart, w = half width"""
    def f(P):
        P=P.copy(); q=np.hypot(P[:,0],P[:,1]); a=np.arctan2(P[:,0],P[:,1]); P[:,0]=q*np.sin(a)**3; P[:,1]=q*(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a))/16; return P
    o=sell(name,(0,0,0),(w,w,th),2.05,f,40,20); z=Vector(n).normalized(); x=Vector((0,0,1)).cross(z).normalized(); y=z.cross(x); o.data.transform(Matrix.Translation(Vector(c))@Matrix((x,y,z)).transposed().to_4x4()); smooth_shade(o); return o
def cracks(P2,L):
    """signed distance-like field to tapering zigzag lines. L = [[(x,z,halfwidth),...],...]"""
    b=np.full(len(P2),-9.)
    for l in L:
        for a,c in zip(l[:-1],l[1:]):
            A,B=np.array(a[:2]),np.array(c[:2]); ab=B-A; h=np.clip((P2-A)@ab/(ab@ab),0,1); b=np.maximum(b,a[2]+(c[2]-a[2])*h-np.linalg.norm(P2-A-h[:,None]*ab,axis=1))
    return b

def lathe(name,base,axis,prof,seg=20,wave=None):
    """closed surface of revolution from prof=[(height,radius),...]. wave(theta,i) shifts the height of ring i"""
    a=np.array(base,float); d=unit(axis); u=unit(np.cross(d,(0,1,0))); w=np.cross(d,u); V=[]; n=len(prof)
    for i,(h,r) in enumerate(prof):
        for t in np.linspace(0,2*np.pi,seg,endpoint=False): V.append(a+d*(h+(wave(t,i) if wave else 0))+r*(math.cos(t)*u+math.sin(t)*w))
    F=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(n-1) for j in range(seg)]+[tuple(range(seg))[::-1],tuple((n-1)*seg+j for j in range(seg))]
    wipe(name); me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V],[],F); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.triangulate(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); smooth_shade(o); return o
FIT['IceGolem_v5']=dict(
  Frosted=[('head','Frosted_Crystals','Head',(.0,-.105,1),(0,0,-1),.010,(4,10,20),1.0),('shoulder','Frosted_Icicles','ArmL',(.318,-.035,.318),None,0,(0,0,20),.85),('shoulder','Frosted_Icicles','ArmR',(-.318,-.035,.318),None,0,(0,0,-20),.75),('back','Frosted_Crystals','Spine',(-.055,1,.25),(0,-1,0),.016,(-60,0,0),1.2)],
  Golden=[('head','Golden_Crown','Head',(.0,-.11,1),(0,0,-1),.012,(0,11,0),1.25),('wrist','Golden_Collar','ArmR',(-.242,-.026,.214),None,0,(10,0,0),(.80,.80,1.1)),('belly','Golden_Medal','Spine',(0,-1,.160),(0,1,0),.003,(6,0,0),1.15)],
  Aurora=[('crystal','Aurora_Star','GemR',(-.244,.018,.618),None,0,(0,10,0),1.3),('back','Aurora_Tusk','GemB',(.100,.195,.420),None,0,(0,45,28),1.5),('back','Aurora_Tusk','GemB',(-.095,.200,.365),None,0,(0,45,152),1.5),('zig','Aurora_Zigzag','Spine',(0,1,.245),(0,-1,0),.004,(-90,0,0),1.0),('float1','Aurora_Star','Spine',(.0,.12,.66),None,0,(0,15,0),1.5)])
def build_light_wing(out):
    """Aurora_Wing: a second, lower wing made only of light. Three long feathers from one root, a star on each tip. Points to +X; turn it 180 about Z for the other side"""
    global ADD; ADD=out; p=Piece()
    for L,a,w,st in ((.47,2,.040,.050),(.40,-19,.038,.044),(.29,-42,.032,.038)):
        a=math.radians(a); t=np.linspace(0,1,7); C=[(L*q*math.cos(a)+.0*q,0,L*q*math.sin(a)+.09*L/.46*q**2.4) for q in t]; p.rings(C,[w*k for k in (.45,.85,1.,.95,.78,.52,.28)],6,0,[0,.15,.32,.5,.68,.85,1.],True,True,.36,(0,0,1)); d=np.array(C[-1])-np.array(C[-2]); d/=np.linalg.norm(d); p.star(np.array(C[-1])+d*st*.75,st,1,.7,5,.4)
    o=piece_make('Aurora_Wing',p,[('5A12E0','08E39A'),('FFB400','FFE45C')],dict(glow=.55,rough=.5)); return len(o.data.polygons)
def _wp(a,b,x,dy=0):
    """a point of the wing plan in final metres"""
    k=.7918; t=math.radians(5. if x>0 else -1.); y=.095+.34*max(a-.05,0)**1.15-.10*max(b-.55,0); u,v=a-.045,b-.255; return (k*x*(.045+u*math.cos(t)-v*math.sin(t)),k*y+dy,k*(.255+u*math.sin(t)+v*math.cos(t)))
FIT['FrostDragon_v5']=dict(
  Frosted=[('wrist','Frosted_Crystals','WingL',_wp(.325,.645,1),None,0,(0,-14,20),.82),('wrist','Frosted_Crystals','WingR',_wp(.325,.645,-1),None,0,(0,14,60),.70),('edge','Frosted_Icicles','WingL_Tip',_wp(.645,.458,1),None,0,(0,0,-25),.95),('edge','Frosted_Icicles','WingR_Tip',_wp(.645,.458,-1),None,0,(0,0,25),.80),('edge','Frosted_Icicles','WingL',_wp(.474,.252,1),None,0,(0,0,-25),.70),('edge','Frosted_Icicles','WingR',_wp(.474,.252,-1),None,0,(0,0,25),.82)],
  Golden=[('head','Golden_Crown','Head',(0,-.034,1),(0,0,-1),.010,(0,8,0),1.0),('neck','Golden_Collar','Neck',(0,.024,.292),None,0,(4,0,0),(.66,.66,1.0)),('chest','Golden_Medal','Spine',(0,-1,.222),(0,1,0),.002,(8,0,0),1.05)],
  Aurora=[('wing2','Aurora_Wing','Spine',(.045,.098,.185),None,0,(0,0,14),1.0),('wing2','Aurora_Wing','Spine',(-.045,.098,.185),None,0,(0,0,166),1.0),('halo','Aurora_Star','Head',(0,-.010,.695),None,0,(0,0,0),1.5),('back','Aurora_Zigzag','Head',(0,1,.425),(0,-1,0),.004,(-85,0,0),.7)])
