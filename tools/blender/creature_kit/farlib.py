"""Far copies (level of detail). Draft helper: exec after critterlib, petlib, petlib5b, petlib6 and sheets (it uses their getP, sel, wipe, Stage, blk, set_tex, _save). Change paths, KEEP part names and the texture list in make_far (albedo plus any finish) for your game. make_far(D,name) reads <name>.glb, writes far/<name>_far.glb: under 1,200 triangles, no bones, same origin, height, facing and texture atlas (so every finish PNG works on it).
Each shell is thinned on its own, so eyes, horns and antlers keep a fair share. Then every triangle gets the spot in the old atlas whose colours match the full model best; plain thinning smears colours across the hundreds of UV pieces."""
FAR_LIGHT=next(iter(LIGHT))   # first preset in readtest.py LIGHT; set to the one matching your ground
KEEP={'Eye':2.6,'Horn':1.6,'Nose':1.2,'Stache':1.8,'Tree':1.8,'Gem':1.4,'Wing':1.5,'Ear':1.5,'Blade':1.4,'Flipper':1.1}
BOOST={}   # per-model extra share, e.g. {'MyModel':{'Head':1.25}}
def make_far(D,n,total=1180,boost=None):
    from mathutils.interpolate import poly_3d_calc
    for o in list(bpy.data.objects):
        if o.name not in ('Ground','KeySun','ShotCam'): bpy.data.objects.remove(o,do_unlink=True)
    bpy.ops.import_scene.gltf(filepath=D+n+'.glb'); m=[o for o in bpy.context.selected_objects if o.type=='MESH' and o.find_armature()][0]; mw=m.matrix_world.copy(); me=m.data.copy(); me.transform(mw); mat=m.data.materials[0]; gn=[g.name for g in m.vertex_groups]
    # weld the seams the GLB format splits, keep UVs per corner
    dom=np.array([gn[max(v.groups,key=lambda g:g.weight).group].__hash__() if v.groups else 0 for v in m.data.vertices]); dn=[gn[max(v.groups,key=lambda g:g.weight).group] for v in m.data.vertices]
    P=getP(me); key={}; rep=np.array([key.setdefault(tuple(np.round(p,6)),i) for i,p in enumerate(P)]); vi=np.zeros(len(me.loops),int); me.loops.foreach_get('vertex_index',vi); T=rep[vi.reshape(-1,3)]; u=np.zeros(len(vi)*2); me.uv_layers.active.data.foreach_get('uv',u); U=u.reshape(-1,3,2)
    ok=(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2]); T,U=T[ok],U[ok]; par=list(range(len(P)))
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    for a,b,c in T.tolist(): par[f(a)]=f(b); par[f(b)]=f(c)
    root=np.array([f(a) for a in T[:,0].tolist()]); nrm=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); VN=np.zeros_like(P)
    for k in range(3): np.add.at(VN,T[:,k],nrm)
    VN/=np.linalg.norm(VN,axis=1)[:,None]+1e-12; I=[]
    for r in np.unique(root):
        q=root==r; names=[dn[i] for i in np.unique(T[q])]; nm=max(set(names),key=names.count)
        if nm.startswith('Shut'): continue   # closed eyes sit hidden inside the head
        ar=np.linalg.norm(nrm[q],axis=1).sum()/2; w=next((v for k,v in {**KEEP,**BOOST.get(n,{}),**(boost or {})}.items() if nm.startswith(k)),1.); I.append([q,nm,ar**.62*w])
    s=sum(i[2] for i in I); tot=total; out=[]
    bud=[max(12,int(tot*i[2]/s)) for i in I]; over=sum(bud)-tot; bud[int(np.argmax(bud))]-=max(over,0); ims=[]
    # add a finish texture name to this tuple to match colours against it too
    for fi in ('albedo',):
        im=bpy.data.images.load(D+n+'_'+fi+'.png',check_existing=False); W,H=im.size; ims.append(np.array(im.pixels[:],np.float32).reshape(H,W,4)[...,:3]); bpy.data.images.remove(im)
    A=np.concatenate(ims,-1); col=lambda uv:A[np.clip((uv[...,1]*H).astype(int),0,H-1),np.clip((uv[...,0]*W).astype(int),0,W-1)]
    B=np.array([((i+.33)/7,(j+.33)/7,1-(i+j+.66)/7) for i in range(7) for j in range(7-i)]); VV=[];FF=[];UU=[];NN=[];off=0
    for (q,nm,_),t in zip(I,bud):
        ids,inv=np.unique(T[q],return_inverse=True); F=inv.reshape(-1,3); SP_=P[ids]; SU=U[q]; mm=bpy.data.meshes.new('_f'); mm.from_pydata(SP_.tolist(),[],F.tolist()); o=bpy.data.objects.new('_f',mm); bpy.context.scene.collection.objects.link(o)
        if len(F)>t: d=o.modifiers.new('D','DECIMATE'); d.ratio=t/len(F); d.use_collapse_triangulate=True; sel(o); bpy.ops.object.modifier_apply(modifier='D')
        mm=o.data; L=getP(mm); G_=np.array([tuple(p.vertices) for p in mm.polygons if len(p.vertices)==3]); bpy.data.objects.remove(o,do_unlink=True)
        for k in range(3):   # pull the thin mesh's extremes back to the full outline
            a0,a1,b0,b1=L[:,k].min(),L[:,k].max(),SP_[:,k].min(),SP_[:,k].max(); L[:,k]=(L[:,k]-a0)*((b1-b0)/max(a1-a0,1e-9))+b0
        bv=BVHTree.FromPolygons([Vector(p) for p in SP_],F.tolist()); S3=SP_[F]
        def uvmap(fi,X):   # atlas position of X by extending source triangle fi as a plane
            a,b,c=S3[fi,0],S3[fi,1],S3[fi,2]; e,g=b-a,c-a; w=X-a; d00=(e*e).sum(-1); d01=(e*g).sum(-1); d11=(g*g).sum(-1); d20=(w*e).sum(-1); d21=(w*g).sum(-1); de=d00*d11-d01*d01+1e-18; v=(d11*d20-d01*d21)/de; z=(d00*d21-d01*d20)/de; return SU[fi,0]*(1-v-z)[...,None]+SU[fi,1]*v[...,None]+SU[fi,2]*z[...,None]
        C=L[G_]; X=np.einsum('sk,tkc->tsc',B,C); near=[bv.find_nearest(Vector(p)) for p in X.reshape(-1,3)]; fi=np.array([r[2] for r in near]).reshape(X.shape[:2]); hit=np.array([tuple(r[0]) for r in near]).reshape(X.shape); true=col(uvmap(fi,hit)); best=np.full(len(G_),1e9); bu=np.zeros((len(G_),3,2))
        for s_ in range(0,len(B),2):
            for k in (1.,.75,.5,.3,.12,.03):
                cu=np.stack([uvmap(fi[:,s_],hit[:,s_]+k*(C[:,j]-X[:,s_])) for j in range(3)],1); e=np.abs(col(np.einsum('sk,tkc->tsc',B,cu))-true).sum(-1).mean(1)+.02*(1-k)+9*((cu<0)|(cu>1)).any((1,2)); z=e<best; best[z]=e[z]; bu[z]=cu[z]
        N_=np.array([tuple(VN[ids[F[r[2]]]][int(np.argmin(np.linalg.norm(S3[r[2]]-np.array(r[0]),axis=1)))]) for r in (bv.find_nearest(Vector(p)) for p in L)])
        VV.append(L); FF.append(G_+off); UU.append(bu); NN.append(N_); off+=len(L)
    V,F,UV,N=[np.concatenate(a) for a in (VV,FF,UU,NN)]; fn=n+'_far'; wipe(fn); mm=bpy.data.meshes.new(fn); mm.from_pydata(V.tolist(),[],F.tolist()); mm.uv_layers.new(name='UVMap'); mm.uv_layers[0].data.foreach_set('uv',UV.ravel().astype(np.float32)); mm.materials.append(mat); mm.polygons.foreach_set('use_smooth',[True]*len(F)); mm.update()
    g=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); g/=np.linalg.norm(g,axis=1)[:,None]+1e-12; NC=N[F]*.75+g[:,None]*.25; NC/=np.linalg.norm(NC,axis=-1)[...,None]; mm.normals_split_custom_set([tuple(v) for v in NC.reshape(-1,3)])
    o=bpy.data.objects.new(fn,mm); bpy.context.scene.collection.objects.link(o); sel(o); os.makedirs(D+'far',exist_ok=True); bpy.ops.export_scene.gltf(filepath=D+'far\\'+fn+'.glb',export_format='GLB',use_selection=True,export_yup=True,export_animations=False)
    return len(F),np.ptp(V,0).round(3).tolist(),np.ptp(P,0).round(3).tolist(),round(float(V[:,2].min()-P[:,2].min()),5)
def far_sheet(D,N,out,zoom=3,px=60,yaws=(22,200),finish=None):
    """re-imports full and far from disk. Rows per view: full, far, black full, black far. Prints the mean colour difference inside the outline and the outline difference"""
    for o in list(bpy.data.objects):
        if o.name not in ('Ground','KeySun','ShotCam'): bpy.data.objects.remove(o,do_unlink=True)
    R={}; info={}
    for n in N:
        bpy.ops.import_scene.gltf(filepath=D+n+'.glb'); m=[o for o in bpy.context.selected_objects if o.type=='MESH' and o.find_armature()][0]; r=m.find_armature()
        bpy.ops.import_scene.gltf(filepath=D+'far\\'+n+'_far.glb'); q=[o for o in bpy.context.selected_objects if o.type=='MESH'][0]; extra=[o.type for o in bpy.context.selected_objects]; R[n]=(r,m,q); w=lambda o:np.array([o.matrix_world@v.co for v in o.data.vertices])
        a,b=w(m),w(q); info[n]=dict(tris=sum(len(p.vertices)-2 for p in q.data.polygons),objs=extra,dmin=np.abs(a.min(0)-b.min(0)).max().round(4),dmax=np.abs(a.max(0)-b.max(0)).max().round(4))
        for o in (m,q):
            bs=next(x for x in o.data.materials[0].node_tree.nodes if x.type=='BSDF_PRINCIPLED'); bs.inputs['Roughness'].default_value=.6
            if finish: set_tex(o,D+n+'_'+finish+'.png')
    b=blk(); rows=[]; ppm=px/.56
    with Stage() as s:
        s.light(FAR_LIGHT)
        for y in yaws:
            r4=[[],[],[],[]]
            for n in N:
                a,m,q=R[n]; h=[]
                for o in (m,q):
                    for x in R.values(): x[1].hide_render=True; x[2].hide_render=True
                    o.hide_render=False; t=a if o is m else q; t.rotation_mode='XYZ'; t.rotation_euler=(0,0,math.radians(y)); wd=128; c=s.shot((0,-1,.27),wd,88,ppm,(0,0,.32)); k=o.data.materials[0]; o.data.materials[0]=b; s.g.hide_render=True; s.sc.render.film_transparent=True; z=s.shot((0,-1,.27),wd,88,ppm,(0,0,.32)); s.sc.render.film_transparent=False; s.g.hide_render=False; o.data.materials[0]=k; h.append((c,z))
                (c0,z0),(c1,z1)=h; a0,a1=z0[...,3]>.5,z1[...,3]>.5; both=a0&a1; info[n].setdefault('d',[]).append((round(float(np.abs(c0-c1)[both][:,:3].mean()),3),round(float((a0^a1).sum()/a0.sum()),3)))
                for i,x in enumerate((c0,c1,z0,z1)):
                    if i>1: x=np.concatenate([np.repeat(1-x[...,3:],3,-1),np.ones((*x.shape[:2],1))],-1)
                    r4[i].append(x)
            rows+=[np.concatenate(i,1) for i in r4]
    S_=np.concatenate(rows,0); h=len(N)//2*128; _save(np.kron(np.concatenate([S_[:,:h],S_[:,h:]],0),np.ones((zoom,zoom,1))),out); return info
