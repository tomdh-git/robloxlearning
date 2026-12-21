"""v5b overrides, exec after petlib.py: the tail is fused into the body skin (no pinched root), so tail weights are found by distance."""
import tempfile
_bp=build_pet
def parts(S):
    L=[('Body','body',0,0),('HeadM','head',6,1),('EarL','ear',2,2),('EarR','ear',2,3)]
    return L+[(n,k,p,1) for n,k,p in (('EyeL','eye',3),('EyeR','eye',3),('Nose','nose',4)) if n in bpy.data.objects]
def build_pet(S): _bp(S); wipe('Tail')          # the tail tubes are in S['body_tufts']; the stand-alone copy is not used
def tail_mask(S,P,w=.016):
    C=S['chains']; dt=np.min([chain_d(P,C[n]['nodes'])[0] for n in C if n.startswith('tail')],0); db=np.min([chain_d(P,C[n]['nodes'])[0] for n in C if n.startswith(('torso','leg'))],0); return ss(-w,w,db-dt)
def rig_pet(S):
    o=bpy.data.objects[S['name']]; an=S['name']+'Rig'; o.parent=None; o.modifiers.clear(); o.vertex_groups.clear(); wipe(an)
    ad=bpy.data.armatures.new(an); a=bpy.data.objects.new(an,ad); bpy.context.collection.objects.link(a); sel(a); bpy.ops.object.mode_set(mode='EDIT')
    for k,(h,t,p) in S['bones'].items():
        b=ad.edit_bones.new(k); b.head=h; b.tail=t
        if p: b.parent=ad.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT'); ad.display_type='STICK'; a.show_in_front=True
    P=getP(o.data); N=list(S['bones']); ix=N.index; W=np.zeros((len(P),len(N))); pid=np.array([x.value for x in o.data.attributes['pid'].data]).round(); e=edges(o.data)
    b=pid==0; tm=tail_mask(S,P)*b; W[b,ix('Spine')]=1
    for q in ('FL','FR','BL','BR'):
        nd=S['chains']['leg'+q]['nodes']; up,lo='Leg%s_Upper'%q,'Leg%s_Lower'%q; zt,zk=S['bones'][up][0][2],S['bones'][lo][0][2]
        side=np.sign(nd[-1][0]); fb=-1 if q[0]=='F' else 1; ym=np.mean([S['chains']['legFL']['nodes'][-1][1],S['chains']['legBL']['nodes'][-1][1]])
        own=ss(.03,.0,chain_d(P,nd)[0])         # the chest tuft hangs in front of the legs and must not follow them
        w=b*(1-tm)*own*ss(zt+.012,zt-.03,P[:,2])*(P[:,0]*side>0)*((P[:,1]-ym)*fb>0); l=ss(zk+.016,zk-.016,P[:,2])
        W[:,ix('Spine')]-=w; W[:,ix(up)]+=w*(1-l); W[:,ix(lo)]+=w*l
    u=chain_d(P,S['chains']['tail']['nodes'])[1]; c=S['tail_u']; s1=ss(c[0]-.12,c[0]+.12,u); s2=ss(c[1]-.12,c[1]+.12,u); W*=(1-tm)[:,None]
    W[:,ix('Tail1')]+=tm*(1-s1); W[:,ix('Tail2')]+=tm*s1*(1-s2); W[:,ix('Tail3')]+=tm*s1*s2
    for _ in range(6): W=np.where(b[:,None],W*.5+nbavg(W,e)*.5,W)
    W[(pid==6)|(pid==3)|(pid==4),ix('Head')]=1
    for nm in ('EarL','EarR'): m=(pid==2)&(np.sign(P[:,0])==np.sign(S['lm'][nm][0][0])); W[m]=0; W[m,ix(nm)]=1
    q=np.sort(W,1)[:,-4][:,None]; W[(W<q)|(W<.02)]=0; W/=W.sum(1,keepdims=True)
    for j,n in enumerate(N):
        g=o.vertex_groups.new(name=n)
        for i in np.nonzero(W[:,j])[0].tolist(): g.add([i],float(W[i,j]),'REPLACE')
    o.parent=a; o.modifiers.new('Armature','ARMATURE').object=a; return a

_wa=write_albedo
def write_albedo(S,col):
    """start from a new image each time: an image packed by an earlier delivery keeps its OLD packed pixels, and the GLB exporter then writes those (this scrambled the v5 GLB)"""
    i=bpy.data.images.get(S['name']+'Albedo')
    if i: bpy.data.images.remove(i)
    _wa(S,col)
_ex=export
def export(S):
    """export, then prove that the texture inside the GLB equals the albedo PNG"""
    r=_ex(S); b=os.path.join(S['out'],S['name']); d=open(b+'.glb','rb').read(); n=struct.unpack('<I',d[12:16])[0]; J=json.loads(d[20:20+n]); v=J['bufferViews'][J['images'][0]['bufferView']]; o=28+n+v.get('byteOffset',0)
    t=os.path.join(tempfile.gettempdir(),'_glbtex.png'); open(t,'wb').write(d[o:o+v['byteLength']]); A=[]
    for f in (t,b+'_albedo.png'): i=bpy.data.images.load(f,check_existing=False); A.append(np.array(i.pixels[:])); bpy.data.images.remove(i)
    r['texture_diff']=float(np.abs(A[0]-A[1]).mean()); assert r['texture_diff']<.002,'GLB texture is stale'; return r
