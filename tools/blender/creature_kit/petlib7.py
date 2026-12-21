"""petlib7: rare versions. exec after petlib6.py. New finish palettes, metalness/roughness/glow maps, two-tooth mouths, shared add-ons and the fitting table."""
PID.update(ToothL=8,ToothR=8,AntlerL=10,AntlerR=10,Brow=10,WingL=2,WingR=2,**{'Bloom%d'%i:11 for i in range(1,8)})
_parts6=parts
def parts(S): return [(n,k,p,1 if n.startswith(('Antler','Bloom','Brow')) else g) for n,k,p,g in _parts6(S)]   # rigid head pieces share the head's shading group
def pose(S,rots):
    """as critterlib, but the axis may also be a vector, e.g. 'WingL':((1,1,-1),-120)"""
    a=bpy.data.objects[S['name']+'Rig']
    for b in a.pose.bones: b.rotation_mode='QUATERNION'; b.matrix_basis=Matrix()
    for b,(ax,deg) in rots.items():
        v=Vector({'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[ax] if isinstance(ax,str) else ax).normalized(); a.pose.bones[b].rotation_quaternion=Matrix.Rotation(math.radians(deg),3,a.data.bones[b].matrix_local.to_3x3().inverted()@v).to_quaternion()
    bpy.context.view_layer.update()
_base6=base6
def base6(S):
    """S['after'] runs once ears or wings exist, e.g. to fuse feather fingers onto a wing"""
    _fin=globals()['finalize']
    def f(S): S.get('after',lambda S:None)(S); _fin(S)
    globals()['finalize']=f
    try: _base6(S)
    finally: globals()['finalize']=_fin
def finish_palettes(M,p=None):
    """roles LIGHT COAT MID DEEP ACCENT INK, plus NIGHT and STAR for one tail pattern. A finish colour must differ from the normal coat by more than hue"""
    x,y,z=M['x'],M['y'],M['z']; H=lambda h:M['zero']+hx(h)
    snow=hard(M['snz']*.06-.0285-.004*np.sin(np.arctan2(x,y)*5),.0016); frost=lambda h:mix(H(h),H('D8FBF4'),snow)
    t=(z+.016*np.sin(x*19+y*9)+.010*np.sin(x*33-y*25+1.3))/M['top']; cols=[hx(h) for h in ('FF6FD0','A07CFF','38C6FF','35F0B4')]; au=M['zero']+cols[0]
    for i,e in ((1,.20),(2,.42),(3,.64)): au=mix(au,cols[i],hard((t-e)*.6,.0016))
    return dict(Frosted=dict(LIGHT=H('A9F5E6'),COAT=frost('35CFC2'),MID=H('6BE3D4'),DEEP=H('0A5F6B') if M.get('plain_deep') else frost('0A5F6B'),ACCENT=H('5FB4FF'),INK=hx('0B2B38'),TINT='3FA9A8',NIGHT=H('084650'),STAR=H('F4FFFD')),
      Golden=dict(LIGHT=H('FFE08A'),COAT=H('FFB81C'),MID=H('FFCB4A'),DEEP=H('CC7A0C'),ACCENT=H('D9412B'),INK=hx('2A1206'),TINT='C87A1E',NIGHT=H('9C5206'),STAR=H('FFF0B8')),
      Aurora=dict(LIGHT=H('E9FFF8'),COAT=au,MID=H('A9F5E2'),DEEP=H('2C1580'),ACCENT=H('FF6FD0'),INK=hx('17103A'),TINT='7A66E0',NIGHT=H('1C0C5E'),STAR=H('7DFFD9')))
MAPS={   # surface maps painted with the same paint function, so their edges match the colour map exactly. eye = value on eyes, teeth, closed eyes
 'Golden_metalness':dict(LIGHT=1.,COAT=1.,MID=1.,DEEP=1.,ACCENT=1.,INK=0.,NIGHT=1.,STAR=1.,eye=0.),
 'Golden_roughness':dict(LIGHT=.30,COAT=.20,MID=.28,DEEP=.34,ACCENT=.25,INK=.5,NIGHT=.36,STAR=.12,eye=.2),
 'Frosted_roughness':dict(LIGHT=.22,COAT=.16,MID=.2,DEEP=.14,ACCENT=.3,INK=.4,NIGHT=.1,STAR=.5,eye=.2),
 'Aurora_glow':dict(LIGHT=0.,COAT=.45,MID=.1,DEEP=0.,ACCENT=.8,INK=0.,NIGHT=0.,STAR=1.,eye=0.)}
def paint7(S):
    xt=S.get('extra',{}); M=begin6(S); t=S['paint'](S,M,S['pal'](M)); write_albedo(S,shade6(M,t,S['tint'],S.get('ao_k',.34))); b=os.path.join(S['out'],S['name']+'_')
    for n,p in finish_palettes(M).items(): p.update({k:M['zero']+hx(v) for k,v in xt.get(n,{}).items()}); png(shade6(M,S['paint'](S,M,p),p['TINT'],.30),b+n+'.png')
    for n,p in MAPS.items():
        p={**{k:p['COAT'] for k in xt.get('Golden',{})},**p,**xt.get(n,{})}; c=np.array(S['paint'](S,M,p)); c[np.isin(M['pid'],(3,8,9))]=p['eye']; c[M['empty']]=c[~M['empty']].mean(0); png(np.clip(c,0,1),b+n+'.png')
def go(S):
    base6(S); lows6(S); paint7(S); rig6(S); print(checks6(S)); r=export(S); S.setdefault('done',1); print('GLB',r['tris'],'texture diff',r['texture_diff'],r['joints'])
    M=S['media']; grid(S,M+'\\'+S['name']+'_renders.png',size=420); poses6(S,M+'\\'+S['name']+'_poses.png'); save6(S)

# ---------- shared rare add-ons: small separate meshes, origin at the attachment point, +Z up in Blender (+Y in the GLB). Metres for an animal 0.56 m tall
def _ring(c,t,u,r,seg,ph=0): w=np.cross(t,u); return [np.array(c)+r*(math.cos(a)*u+math.sin(a)*w) for a in np.linspace(0,2*np.pi,seg,endpoint=False)+ph]
class Piece:
    """vertices carry v = shade along the swatch (0 dark/base .. 1 light/tip) and s = swatch column"""
    def __init__(s): s.V=[];s.F=[];s.T=[];s.smooth=[]
    def rings(s,C,R,seg,sw,shade,smooth=False,cap=True,flat=1.,up=None):
        C=np.array(C,float); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; u=np.array(up if up is not None else ((1,0,0) if abs(T[0][0])<.8 else (0,0,1)),float); b=len(s.V)
        for c,t,r,h in zip(C,T,R,shade):
            u=u-t*(u@t); u/=np.linalg.norm(u); w=np.cross(t,u)
            for a in np.linspace(0,2*np.pi,seg,endpoint=False): s.V.append(c+r*(math.cos(a)*u+math.sin(a)*w*flat)); s.T.append((sw,h))
        n=len(C); f=[(b+i*seg+j,b+i*seg+(j+1)%seg,b+(i+1)*seg+(j+1)%seg,b+(i+1)*seg+j) for i in range(n-1) for j in range(seg)]
        if cap: f+=[tuple(b+j for j in range(seg))[::-1],tuple(b+(n-1)*seg+j for j in range(seg))]
        s.F+=f; s.smooth+=[smooth]*len(f); return s
    def star(s,c,r,sw,shade,n=5,thick=.35,inner=.5,rot=0,ax=((1,0,0),(0,0,1))):
        """puffy star: outline with a raised centre front and back"""
        c=np.array(c,float); a,bb=[np.array(q,float) for q in ax]; m=np.cross(a,bb); b=len(s.V)
        for i in range(2*n): q=math.pi/2+rot+i*math.pi/n; k=r*(1 if i%2==0 else inner); s.V.append(c+a*k*math.cos(q)+bb*k*math.sin(q)); s.T.append((sw,shade))
        s.V+=[c+m*r*thick,c-m*r*thick]; s.T+=[(sw,min(1,shade+.2))]*2; f=[]
        for i in range(2*n): j=(i+1)%(2*n); f+=[(b+i,b+j,b+2*n),(b+j,b+i,b+2*n+1)]
        s.F+=f; s.smooth+=[False]*len(f); return s
def piece_make(name,p,cols,mat):
    """one mesh, one 128 px texture (a column per swatch, dark at the bottom, light at the top), one material"""
    wipe(name); me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in p.V],[],p.F); me.update(); uv=me.uv_layers.new(name='UVMap'); n=len(cols)
    for l in me.loops: s,h=p.T[l.vertex_index]; uv.data[l.index].uv=((s+.5)/n,.04+.92*h)
    me.polygons.foreach_set('use_smooth',p.smooth); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.triangulate(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    t=np.zeros((128,128,3)); g=np.linspace(0,1,128)[:,None]
    for i,(a,b) in enumerate(cols): t[:,int(i*128/n):int((i+1)*128/n)]=(hx(a)*(1-g)+hx(b)*g)[:,None]
    f=os.path.join(ADD,name+'_albedo.png'); png(t,f); im=bpy.data.images.load(f,check_existing=False); m=bpy.data.materials.new(name+'Mat'); m.use_nodes=True; nt=m.node_tree; bs=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'); x=nt.nodes.new('ShaderNodeTexImage'); x.image=im; nt.links.new(x.outputs[0],bs.inputs['Base Color'])
    bs.inputs['Metallic'].default_value=mat.get('metal',0); bs.inputs['Roughness'].default_value=mat.get('rough',.4)
    if mat.get('glow'): nt.links.new(x.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=mat['glow']
    if mat.get('alpha'): bs.inputs['Alpha'].default_value=mat['alpha']
    me.materials.append(m); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); sel(o); fn=os.path.join(ADD,name+'.glb')
    bpy.ops.export_scene.gltf(filepath=fn,export_format='GLB',use_selection=True,export_yup=True); return o
def build_addons(out):
    global ADD; ADD=out; os.makedirs(out,exist_ok=True); R={}; rg=np.random.default_rng(3)
    ice=dict(rough=.08,alpha=.88); gold=dict(metal=1.,rough=.18); glow=dict(glow=.55,rough=.5)
    p=Piece()   # three hanging icicles, the middle one longest
    for x,l,r,tx in ((0,.125,.024,0),(-.036,.078,.0185,-.10),(.034,.092,.0195,.09)): p.rings([(x,0,.016),(x,0,-.006),(x+tx*l*.5,0,-l*.5),(x+tx*l,0,-l)],[r*.55,r,r*.62,.0015],6,0,[.95,.8,.45,.15])
    R['Frosted_Icicles']=piece_make('Frosted_Icicles',p,[('0C8AA6','D2FFF7')],ice); p=Piece()
    for a,tl,h,r in ((0,.02,.17,.032),(60,.48,.12,.026),(185,.55,.135,.027),(290,.62,.10,.023),(120,.75,.085,.02)):   # crystal fan
        d=np.array((math.cos(math.radians(a))*math.sin(tl),math.sin(math.radians(a))*math.sin(tl),math.cos(tl))); p.rings([-d*.02,d*h*.72,d*h],[r*.8,r,.001],6,0,[.1,.6,1.])
    R['Frosted_Crystals']=piece_make('Frosted_Crystals',p,[('0C8AA6','D2FFF7')],ice)
    p=Piece(); n=20; b=0   # crown: a band whose top edge rises into five points, a bead on each
    th=np.linspace(0,2*np.pi,n,endpoint=False); top=np.array([.030+.052*max(0,1-abs(((i/4+.5)%1)-.5)*2) for i in range(n)]); ro,ri=.066,.057
    for rad,z,s in ((ro+.004,np.zeros(n),.25),(ro,np.full(n,.016),.6),(ro+.008,top,1.),(ri+.008,top,.8),(ri,np.zeros(n),.1)): p.V+=[np.array((rad*math.cos(t),rad*math.sin(t),q)) for t,q in zip(th,z)]; p.T+=[(0,s)]*n
    f=[(k*n+j,k*n+(j+1)%n,((k+1)%5)*n+(j+1)%n,((k+1)%5)*n+j) for k in range(5) for j in range(n)]; p.F+=f; p.smooth+=[False]*len(f)
    for i in range(0,n,4): t=th[i]; c=np.array(((ro+.006)*math.cos(t),(ro+.006)*math.sin(t),top[i]+.004)); p.rings([c-(0,0,.015),c-(0,0,.007),c+(0,0,.007),c+(0,0,.015)],[.007,.0165,.0165,.007],6,1,[.3,.5,.9,1.],True)
    R['Golden_Crown']=piece_make('Golden_Crown',p,[('C07708','FFE27A'),('B3172B','FF6A5A')],gold); p=Piece(); m=24   # collar lies flat, unit radius .1; medal hangs at the front (-Y)
    a=np.linspace(0,2*np.pi,m,endpoint=False); s6=5
    for t in a:
        for j in range(s6): q=2*np.pi*j/s6; p.V.append(np.array(((.1+.010*math.cos(q))*math.cos(t),(.1+.010*math.cos(q))*math.sin(t),.013*math.sin(q)))); p.T.append((0,.35+.4*(.5+.5*math.sin(q))))
    f=[(i*s6+j,((i+1)%m)*s6+j,((i+1)%m)*s6+(j+1)%s6,i*s6+(j+1)%s6) for i in range(m) for j in range(s6)]; p.F+=f; p.smooth+=[True]*len(f); c=np.array((0,-.112,-.034))
    R['Golden_Collar']=piece_make('Golden_Collar',p,[('4A1F8F','9A62E8')],dict(rough=.35)); p=Piece()
    p.rings([(0,.006,0),(0,0,0),(0,-.010,0),(0,-.013,0),(0,-.009,0)],[.036,.040,.040,.032,.030],14,0,[.2,.5,1.,.7,.35],False); p.star((0,-.0095,0),.025,0,1.,5,.22)
    R['Golden_Medal']=piece_make('Golden_Medal',p,[('C07708','FFEFA8')],gold)
    p=Piece()   # antlers of light: one curved beam and one tine each side, star tips
    for s in (1,-1):
        B=[(s*.018,0,-.015),(s*.05,.004,.045),(s*.098,.022,.085),(s*.125,.052,.135),(s*.112,.088,.185)]; p.rings(B,[.0165,.0155,.014,.012,.009],6,0,[0,.25,.5,.75,.95],True); p.star((s*.108,.098,.205),.053,1,.7,5,.4)
        p.rings([(s*.072,.010,.064),(s*.066,.004,.105),(s*.052,-.004,.135)],[.012,.0105,.008],6,0,[.4,.65,.9],True); p.star((s*.048,-.006,.152),.039,1,.7,5,.4)
    R['Aurora_Antlers']=piece_make('Aurora_Antlers',p,[('5A1FD6','12D9A8'),('FFB400','FFE45C')],glow)
    R['Aurora_Star']=piece_make('Aurora_Star',Piece().star((0,0,0),.056,0,.6,5,.4),[('FFB400','FFE45C')],glow); p=Piece()   # zigzag: five bends, lies along Y, stands .02 off the back
    P=[(.0,-.10,.0),(.03,-.062,.013),(-.03,-.022,.02),(.03,.022,.02),(-.03,.062,.013),(.0,.10,.0)]
    for q0,q1 in zip(P[:-1],P[1:]): q0,q1=np.array(q0),np.array(q1); d=(q1-q0)*.10; p.rings([q0-d,q1+d],[.019,.019],4,0,[.25,1.],False,True,.6,(0,0,1))
    R['Aurora_Zigzag']=piece_make('Aurora_Zigzag',p,[('FF2FB0','FFD23F')],glow)
    tr={k:len(o.data.polygons) for k,o in R.items()}; print(tr); return R,tr
# ---------- fitting. FIT[species][finish] = (slot, piece, bone, ray start, ray direction, sink, (rx,ry,rz) degrees, scale). Rays are in final metres, Blender axes. 'at' replaces the ray with a fixed point
def fit_table(Rg,FIT,out):
    """finds each attachment point by ray on the rest mesh and writes rare_fitting.json: model-space placement in GLB axes (+Y up, +Z front) plus the offset from the bone head"""
    C=Matrix(((1,0,0),(0,0,1),(0,-1,0))); J={}
    for n,fs in FIT.items():
        a,m=Rg[n]; t=BVHTree.FromPolygons([m.matrix_world@v.co for v in m.data.vertices],[tuple(p.vertices) for p in m.data.polygons]); J[n]={}
        for fi,L in fs.items():
            J[n][fi]=[]
            for slot,pc,bone,o,d,sk,rot,sc in L:
                if d is None: p=Vector(o)
                else: d=Vector(d).normalized(); p=t.ray_cast(Vector(o),d)[0]; assert p is not None,(n,slot,'ray misses'); p=p+d*sk
                E=Matrix.Rotation(math.radians(rot[2]),3,'Z')@Matrix.Rotation(math.radians(rot[1]),3,'Y')@Matrix.Rotation(math.radians(rot[0]),3,'X'); g=C@E@C.transposed(); h=a.matrix_world@a.data.bones[bone].head_local; s=(sc,)*3 if np.isscalar(sc) else sc
                J[n][fi].append(dict(slot=slot,piece=pc+'.glb',bone=bone,position=[round(v,4) for v in C@p],from_bone_head=[round(v,4) for v in C@(p-h)],rotation_rows=[[round(v,4) for v in r] for r in g],scale=[s[0],s[2],s[1]],_b=[list(p),[list(r) for r in E],list(s)]))
    json.dump({n:{f:[{k:v for k,v in e.items() if k!='_b'} for e in L] for f,L in fs.items()} for n,fs in J.items()},open(out,'w'),indent=1); return J
FIT={
 'ArcticFox_v5d':dict(
  Frosted=[('head','Frosted_Crystals','Head',(0,.005,1),(0,0,-1),.006,(-12,14,0),.72),('cheek','Frosted_Icicles','Head',(.150,-.03,0),(0,0,1),.010,(0,0,20),.62),('back','Frosted_Crystals','Spine',(0,.085,.5),(0,0,-1),.012,(-25,0,40),.95),('tail','Frosted_Icicles','Tail2',(-.17,.25,0),(0,0,1),.010,(0,0,60),.85)],
  Golden=[('ear','Golden_Crown','EarR',(-.130,-.02,.500),None,0,(-6,-16,0),.92),('neck','Golden_Collar','Spine',(0,-.035,.197),None,0,(14,0,0),(1.02,1.08,1.1)),('chest','Golden_Medal','Spine',(0,-1,.142),(0,1,0),.002,(-12,0,0),.95)],
  Aurora=[('head','Aurora_Antlers','Head',(0,-.005,1),(0,0,-1),.004,(8,0,0),1.2),('back','Aurora_Zigzag','Head',(0,1,.345),(0,-1,0),.004,(-82,0,0),.85),('tail','Aurora_Zigzag','Tail2',(-.165,1,.25),(0,-1,0),.004,(-90,0,0),.9),('float1','Aurora_Star','Spine',(.21,.16,.45),None,0,(0,15,0),1.2),('float2','Aurora_Star','Spine',(.275,.13,.31),None,0,(0,-12,0),1.5),('float3','Aurora_Star','Spine',(.20,.20,.18),None,0,(0,25,0),1.0)]),
 'SnowBunny_v5b':dict(
  Frosted=[('head','Frosted_Crystals','Head',(0,-.055,1),(0,0,-1),.006,(8,-6,20),.66),('ear','Frosted_Icicles','EarL_Tip',(.205,-.13,.2),(0,0,1),.012,(0,0,30),.75),('back','Frosted_Crystals','Spine',(0,.085,.6),(0,0,-1),.012,(-20,0,40),.95)],
  Golden=[('ear','Golden_Crown','EarR_Tip',(-.158,.013,1),(0,0,-1),.034,(-6,-20,0),1.05),('neck','Golden_Collar','Spine',(0,-.045,.138),None,0,(12,0,0),(1.2,1.12,1.1)),('chest','Golden_Medal','Spine',(0,-.168,.098),None,0,(-14,0,0),1.0)],
  Aurora=[('head','Aurora_Antlers','Head',(0,-.06,1),(0,0,-1),.004,(6,0,0),1.35),('back','Aurora_Zigzag','Head',(0,1,.275),(0,-1,0),.004,(-85,0,0),.75),('float1','Aurora_Star','Spine',(-.23,.15,.25),None,0,(0,15,0),1.15),('float2','Aurora_Star','Spine',(.25,.14,.22),None,0,(0,-12,0),1.35),('float3','Aurora_Star','Spine',(-.28,.12,.41),None,0,(0,25,0),1.1)]),
 'PenguinChick_v5b':dict(
  Frosted=[('head','Frosted_Crystals','Head',(.085,.0,1),(0,0,-1),.006,(0,25,0),.62),('chin','Frosted_Icicles','Head',(0,-.165,.2),(0,0,1),.008,(0,0,0),.5),('wing','Frosted_Icicles','FlipperL_Tip',(.255,0,.06),(0,0,1),.010,(0,0,0),.85),('wing','Frosted_Icicles','FlipperR_Tip',(-.255,0,.02),(0,0,1),.010,(0,0,0),.75),('back','Frosted_Crystals','Spine',(0,1,.135),(0,-1,0),.010,(-70,0,0),.85)],
  Golden=[('head','Golden_Crown','Head',(0,.004,.423),None,0,(-4,-11,0),1.18),('neck','Golden_Collar','Spine',(0,-.002,.196),None,0,(6,0,0),(1.3,1.16,1.2)),('chest','Golden_Medal','Spine',(0,-1,.148),(0,1,0),.002,(0,0,0),1.05)],
  Aurora=[('head','Aurora_Antlers','Head',(0,-.02,.43),None,0,(6,0,0),1.35),('back','Aurora_Zigzag','Spine',(0,1,.135),(0,-1,0),.004,(-86,0,0),.6),('float1','Aurora_Star','Spine',(-.22,.14,.41),None,0,(0,15,0),1.15),('float2','Aurora_Star','Spine',(.25,.13,.28),None,0,(0,-12,0),1.35),('float3','Aurora_Star','Spine',(.19,.2,.46),None,0,(0,25,0),1.0)]),
 # own antlers: no Aurora_Antlers. Stars sit on the antler tips and the antlers glow through the glow map
 'ReindeerCalf_v5':dict(
  Frosted=[('antler','Frosted_Icicles','Head',(.163,.002,.385),(0,0,1),.010,(0,0,0),.62),('antler','Frosted_Icicles','Head',(-.188,-.008,.385),(0,0,1),.008,(0,0,0),.5),('head','Frosted_Crystals','Head',(0,-.045,1),(0,0,-1),.006,(6,10,20),.6),('back','Frosted_Crystals','Spine',(0,.10,.5),(0,0,-1),.012,(-25,0,40),.85)],
  Golden=[('antler','Golden_Crown','Head',(.205,0,.478),None,0,(0,12,0),.78),('neck','Golden_Collar','Spine',(0,-.030,.208),None,0,(12,0,0),(1.12,1.1,1.1)),('chest','Golden_Medal','Spine',(0,-1,.152),(0,1,0),-.004,(-10,0,0),.95)],
  Aurora=[('antler1','Aurora_Star','Head',(.212,-.004,.532),None,0,(0,10,0),1.15),('antler2','Aurora_Star','Head',(-.155,-.016,.560),None,0,(0,-8,0),1.25),('antler3','Aurora_Star','Head',(.096,-.042,.516),None,0,(0,0,0),.8),('antler4','Aurora_Star','Head',(-.222,-.018,.474),None,0,(0,20,0),.85),('back','Aurora_Zigzag','Head',(0,1,.30),(0,-1,0),.004,(-85,0,0),.75),('float1','Aurora_Star','Spine',(-.25,.13,.22),None,0,(0,15,0),.95),('float2','Aurora_Star','Spine',(.25,.13,.16),None,0,(0,-12,0),1.1),('float3','Aurora_Star','Spine',(.29,.10,.33),None,0,(0,25,0),.8)]),
 'SnowOwl_v5':dict(
  Frosted=[('horn','Frosted_Icicles','Head',(.192,-.035,.40),(0,0,1),.010,(0,0,0),.72),('horn','Frosted_Icicles','Head',(-.196,-.03,.40),(0,0,1),.010,(0,0,0),.55),('head','Frosted_Crystals','Head',(0,.03,1),(0,0,-1),.008,(-10,8,20),.8),('back','Frosted_Crystals','Spine',(0,1,.19),(0,-1,0),.012,(-65,0,0),.8)],
  Golden=[('head','Golden_Crown','Head',(.01,.015,1),(0,0,-1),.014,(-10,13,0),1.15),('neck','Golden_Collar','Spine',(0,-.004,.262),None,0,(4,0,0),(1.28,1.1,1.1)),('chest','Golden_Medal','Spine',(0,-1,.205),(0,1,0),.002,(8,0,0),1.1)],
  Aurora=[('head','Aurora_Antlers','Head',(0,.03,1),(0,0,-1),.006,(6,0,0),1.1),('back','Aurora_Zigzag','Spine',(0,1,.185),(0,-1,0),.004,(-92,0,0),.75),('float1','Aurora_Star','Spine',(-.27,.13,.33),None,0,(0,15,0),1.0),('float2','Aurora_Star','Spine',(.28,.12,.22),None,0,(0,-12,0),1.2),('float3','Aurora_Star','Spine',(.27,.14,.42),None,0,(0,25,0),.9)])}
OPEN={}   # {name:{bone:(axis,degrees)}} shown in rear views, e.g. OPEN['SnowOwl_v5']=S['open']
def swing_bones(a,rots):
    for b in a.pose.bones: b.rotation_mode='QUATERNION'; b.rotation_quaternion=(1,0,0,0); b.location=(0,0,0)
    for b,(ax,d) in rots.items(): a.pose.bones[b].rotation_quaternion=Matrix.Rotation(math.radians(d),3,a.data.bones[b].matrix_local.to_3x3().inverted()@Vector(ax)).to_quaternion()
# ---------- the rare sheet, built only from re-imported GLBs and the fitting result
def load_all(D,names,media):
    for o in list(bpy.data.objects):
        if o.name not in ('Ground','KeySun','ShotCam'): bpy.data.objects.remove(o,do_unlink=True)
    R={}; P={}
    for n in names:
        bpy.ops.import_scene.gltf(filepath=D+n+'.glb'); m=[o for o in bpy.context.selected_objects if o.type=='MESH' and o.find_armature()][0]; R[n]=(m.find_armature(),m)
    for f in sorted(os.listdir(D+'rare_addons')):
        if f.endswith('.glb'):
            bpy.ops.import_scene.gltf(filepath=D+'rare_addons\\'+f); o=[q for q in bpy.context.selected_objects if q.type=='MESH'][0]; im=next(q for q in o.data.materials[0].node_tree.nodes if q.type=='TEX_IMAGE').image; A=np.array(im.pixels[:]); B=bpy.data.images.load(D+'rare_addons\\'+f[:-4]+'_albedo.png',check_existing=False)
            print(f,'tris',sum(len(p.vertices)-2 for p in o.data.polygons),'texture diff',round(float(np.abs(A-np.array(B.pixels[:])).mean()),4),'size',[round(v,3) for v in o.dimensions]); o.hide_render=True; P[f]=o
    return R,P
def dress(R,P,J):
    """parents copies of the add-ons to bones. returns {(animal,finish):[objects]}"""
    X={}
    for n,fs in J.items():
        a=R[n][0]
        for fi,L in fs.items():
            for e in L:
                p,E,s=e['_b']; o=P[e['piece']].copy(); bpy.context.scene.collection.objects.link(o); o.parent=a; o.parent_type='BONE'; o.parent_bone=e['bone']; bpy.context.view_layer.update(); o.matrix_world=Matrix.Translation(a.matrix_world@Vector(p))@(a.matrix_world.to_3x3()@Matrix(E)).to_4x4()@Matrix.Diagonal((*s,1)); o.hide_render=True; X.setdefault((n,fi),[]).append(o)
    return X
def surface(D,n,m,fi):
    """colour, metalness and roughness maps on the preview material"""
    mt=m.data.materials[0]; nt=mt.node_tree; bs=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'); set_tex(m,D+n+'_'+(fi or 'albedo')+'.png') if not any(q.name.startswith('map_') for q in nt.nodes) else None
    for q in [q for q in nt.nodes if q.name.startswith('map_')]: nt.nodes.remove(q)
    set_tex(m,D+n+'_'+(fi or 'albedo')+'.png'); bs.inputs['Metallic'].default_value=0; bs.inputs['Roughness'].default_value=.6; bs.inputs['Emission Strength'].default_value=0
    for k,sock in (('metalness','Metallic'),('roughness','Roughness'),('glow','Emission Strength')):
        f=D+n+'_%s_%s.png'%(fi,k)
        if os.path.exists(f):
            x=nt.nodes.new('ShaderNodeTexImage'); x.name='map_'+k; x.image=bpy.data.images.load(f,check_existing=True); x.image.colorspace_settings.name='Non-Color'
            if k=='glow':
                mu=nt.nodes.new('ShaderNodeMath'); mu.name='map_mul'; mu.operation='MULTIPLY'; mu.inputs[1].default_value=.5; nt.links.new(x.outputs[0],mu.inputs[0]); nt.links.new(mu.outputs[0],bs.inputs[sock]); c=next(q for q in nt.nodes if q.type=='TEX_IMAGE' and not q.name.startswith('map_')); nt.links.new(c.outputs[0],bs.inputs['Emission Color'])
            else: nt.links.new(x.outputs[0],bs.inputs[sock])
def sky(on):
    """gradient sky with a warm horizon, so metal has something to reflect (Roblox has its sky box for this)"""
    nt=bpy.context.scene.world.node_tree; bg=next(q for q in nt.nodes if q.type=='BACKGROUND')
    for q in [q for q in nt.nodes if q.name.startswith('sky_')]: nt.nodes.remove(q)
    if on:
        g=nt.nodes.new('ShaderNodeTexCoord'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeValToRGB'); g.name='sky_a'; s.name='sky_b'; r.name='sky_c'; e=r.color_ramp.elements; e[0].position=0; e[0].color=(.30,.20,.28,1); e[1].position=1; e[1].color=(.75,.9,1,1); k=e.new(.14); k.color=(1,.72,.52,1); k=e.new(.3); k.color=(.55,.72,1,1)
        nt.links.new(g.outputs['Generated'],s.inputs[0]); nt.links.new(s.outputs['Z'],r.inputs[0]); nt.links.new(r.outputs[0],bg.inputs[0])
def rare_sheets(D,R,X,M,tag='rare',only=None):
    N=list(R); W2='FrostDragon_v5' in N; ox=.15 if W2 else 0   # the dragon is wider than one place: it stands last with extra room
    blk=bpy.data.materials.get('Blk') or bpy.data.materials.new('Blk'); blk.use_nodes=True; nt=blk.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(0,0,0,1); nt.links.new(e.outputs[0],o.inputs[0])
    def place(dx,yaw):
        for i,n in enumerate(N): a=R[n][0]; a.rotation_mode='XYZ'; a.location=((i-(len(N)-1)/2)*dx+(ox if n=='FrostDragon_v5' else -ox*.7),0,0); a.rotation_euler=(0,0,math.radians(yaw)); swing_bones(a,OPEN.get(n,{}) if yaw==200 else {})
    def show(fi):
        for (n,f),L in X.items():
            for q in L: q.hide_render=f!=fi
    mats={n:R[n][1].data.materials[0] for n in N}; big=[];sm=[];bk=[]
    with Stage() as s:
        s.light('snow'); sky(True)
        for n in N: R[n][1].hide_render=False
        for fi in (None,'Frosted','Golden','Aurora'):
            for n in N: surface(D,n,R[n][1],fi)
            show(fi); r=[];q=[];b=[]
            for y in (22,200): place(.8,y); r.append(s.shot((0,-1,.27),940+304*(len(N)-3)+300*W2,340+20*W2,380,(0,0,.34+.03*W2)))
            for y in (22,90,200): place(.8,y); q.append(s.shot((0,-1,.27),260+86*(len(N)-3)+86*W2,88+8*W2,60/.56,(0,0,.34+.03*W2)))
            for n in N: R[n][1].data.materials[0]=blk
            ol=[(o,o.data) for L in X.values() for o in L]; am={}
            for o,d in ol:
                if not o.hide_render: am.setdefault(d.name,(d,d.materials[0])); d.materials[0]=blk
            for y in (22,90,200): place(.8,y); b.append(s.shot((0,-1,.27),260+86*(len(N)-3)+86*W2,88+8*W2,60/.56,(0,0,.34+.03*W2)))
            for d,m in am.values(): d.materials[0]=m
            for n in N: R[n][1].data.materials[0]=mats[n]
            big.append(np.concatenate(r,1)); sm.append(np.concatenate(q,1)); bk.append(np.concatenate(b,1))
        sky(False)
    _save(np.concatenate(big,0),os.path.join(M,tag+'_sheet.png')); _save(np.kron(np.concatenate([np.concatenate([a,b],0) for a,b in zip(sm,bk)],0),np.ones((2,2,1))),os.path.join(M,tag+'_60px.png')); place(.8,0)
