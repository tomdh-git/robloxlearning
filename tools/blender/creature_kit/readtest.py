"""Play-distance readability test. exec in Blender (needs ShotCam, KeySun). Appends finished animals from their .blend files.
readtest([(label, blend, object)], out_png) -> per-animal sheet: rows pale-ground ('snow' preset) / dusk / bright; columns front, 3/4, side, rear at aimed size
(0.56 m = 110 px, a close play view) then the same four at row size (0.56 m = 48 px, a crowded play view).
Prints coat-to-ground contrast (CIE L* and delta-E) and visible eye pixels per view.Run it from stage.blend and reopen stage.blend before any rebuild: Blender refuses to save over a file it has appended from."""
import bpy, numpy as np, os, math, tempfile
from mathutils import Vector
LIGHT={'snow':dict(g=(.93,.95,1.),sky=(.80,.88,1.),ws=.75,sun=2.6,sc=(1,.97,.92),ex=0.),
       'dusk':dict(g=(.86,.84,.98),sky=(.50,.42,.85),ws=.75,sun=1.5,sc=(1,.72,.62),ex=.1),
       'bright':dict(g=(.95,.97,1.),sky=(.85,.92,1.),ws=1.,sun=4.2,sc=(1,.98,.95),ex=.35)}
RV={'front':(0,-1,.27),'3/4':(-.66,-.75,.27),'side':(-1,0,.27),'rear':(.35,.94,.27)}
def _lab(c):
    c=np.clip(c,0,1); l=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])/np.array([.9505,1,1.089])
    f=np.where(l>.008856,np.cbrt(l),7.787*l+16/116); return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
def _px(p):
    i=bpy.data.images.load(p,check_existing=False); w,h=i.size; a=np.array(i.pixels[:]).reshape(h,w,4)[::-1].copy(); bpy.data.images.remove(i); return a
def _save(A,out):
    h,w=A.shape[:2]; A=A.copy(); A[...,3]=1; n=bpy.data.images.new('_rt',w,h); n.pixels.foreach_set(A[::-1].astype(np.float32).ravel()); n.filepath_raw=out; n.file_format='PNG'; n.save(); bpy.data.images.remove(n)
def _append(blend,name):
    with bpy.data.libraries.load(blend) as (s,d): d.objects=[name]
    o=d.objects[0]; bpy.context.scene.collection.objects.link(o); o.hide_render=False
    for m in o.data.materials:   # same flat plastic for all, so only the painting is compared
        next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Roughness'].default_value=.6
    return o
class Stage:
    def __enter__(s):
        sc=bpy.context.scene; s.sc=sc; s.cam=bpy.data.objects['ShotCam']; s.sun=bpy.data.objects['KeySun']; w=next(n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND'); s.w=w
        s.keep=(sc.view_settings.view_transform,sc.view_settings.exposure,sc.view_settings.look,s.cam.data.type,s.sun.data.energy,tuple(s.sun.data.color),tuple(w.inputs[0].default_value),w.inputs[1].default_value,s.sun.rotation_euler.copy(),sc.render.film_transparent)
        s.hid={o:o.hide_render for o in bpy.data.objects}
        for o in s.hid: o.hide_render=o not in (s.cam,s.sun)
        sc.render.engine='CYCLES'; sc.cycles.samples=40; sc.cycles.use_denoising=True; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; s.cam.data.type='ORTHO'; sc.camera=s.cam
        me=bpy.data.meshes.new('_rtg'); me.from_pydata([(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],[],[(0,1,2,3)]); s.g=bpy.data.objects.new('_rtg',me); sc.collection.objects.link(s.g); m=bpy.data.materials.new('_rtg'); m.use_nodes=True; s.b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); s.b.inputs['Roughness'].default_value=.9; s.g.data.materials.append(m)
        s.sun.rotation_euler=Vector((.45,.75,-1)).to_track_quat('-Z','Y').to_euler(); return s   # key from the front left, like the game
    def light(s,n):
        L=LIGHT[n]; s.b.inputs[0].default_value=(*[c**2.2 for c in L['g']],1); s.w.inputs[0].default_value=(*[c**2.2 for c in L['sky']],1); s.w.inputs[1].default_value=L['ws']; s.sun.data.energy=L['sun']; s.sun.data.color=L['sc']; s.sc.view_settings.exposure=L['ex']
    def shot(s,v,w,h,ppm,t):
        d=np.array(v,float); d/=np.linalg.norm(d); s.cam.location=np.array(t)+d*6; s.cam.rotation_euler=Vector(-d).to_track_quat('-Z','Y').to_euler(); s.cam.data.ortho_scale=max(w,h)/ppm
        r=s.sc.render; r.resolution_x=w; r.resolution_y=h; r.resolution_percentage=100; r.image_settings.file_format='PNG'; p=os.path.join(tempfile.gettempdir(),'rt.png'); r.filepath=p; bpy.ops.render.render(write_still=True); return _px(p)
    def __exit__(s,*a):
        sc=s.sc; bpy.data.objects.remove(s.g,do_unlink=True); k=s.keep; sc.view_settings.view_transform=k[0]; sc.view_settings.exposure=k[1]; sc.view_settings.look=k[2]; s.cam.data.type=k[3]; s.sun.data.energy=k[4]; s.sun.data.color=k[5]; s.w.inputs[0].default_value=k[6]; s.w.inputs[1].default_value=k[7]; s.sun.rotation_euler=k[8]; sc.render.film_transparent=k[9]
        for o,h in s.hid.items():
            try: o.hide_render=h
            except ReferenceError: pass
def eye_px(o,v,ppm=110/.56):
    """eye area in pixels that the camera can see (ray test against the animal itself)"""
    from mathutils.bvhtree import BVHTree
    me=o.data; t=BVHTree.FromPolygons([x.co.copy() for x in me.vertices],[tuple(p.vertices) for p in me.polygons]); d=Vector(v).normalized(); pid=[round(a.value) for a in me.attributes['pid'].data]; A=0
    for p in me.polygons:
        if pid[p.vertices[0]]==3 and p.normal.dot(d)>.02 and t.ray_cast(p.center+d*.002,d)[0] is None: A+=p.area*p.normal.dot(d)
    return A*ppm*ppm
def readtest(items,outdir,tag):
    res={}
    with Stage() as s:
        for label,blend,name in items:
            o=_append(blend,name); rows=[]; info={'eye_px':{k:round(eye_px(o,v)) for k,v in RV.items()}}; H=max(v.co.z for v in o.data.vertices)
            for ln in LIGHT:
                s.light(ln); big=[]; sm=[]
                for k,v in RV.items():
                    b=s.shot(v,176,176,110/.56,(0,.03,max(H,.5)*.5)); big.append(b)
                    if k=='side':
                        s.sc.render.film_transparent=True; s.g.hide_render=True; a=s.shot(v,176,176,110/.56,(0,.03,max(H,.5)*.5))[...,3]>.9; s.sc.render.film_transparent=False; s.g.hide_render=False
                        L=_lab(b[...,:3]); coat=np.median(L[a],0); snow=np.median(L[:40].reshape(-1,3),0); info[ln]=dict(coatL=round(float(coat[0])),snowL=round(float(snow[0])),dE=round(float(np.linalg.norm(coat-snow))),lost=round(float((np.linalg.norm(L[a]-snow,axis=-1)<15).mean()),2))
                    sm.append(s.shot(v,88,88,48/.56,(0,.03,max(H,.5)*.5)))
                sr=np.concatenate(sm,1); pad=np.ones((88,352,4))*.12; rows.append(np.concatenate([np.concatenate(big,1),np.concatenate([sr,pad],0)],1))
            _save(np.concatenate(rows,0),os.path.join(outdir,'readtest_%s_%s.png'%(label,tag))); res[label]=info; print(label,info); m=o.data; bpy.data.objects.remove(o,do_unlink=True)
    return res
def lineup(items,out,size=(1400,230),gap=.2):
    """all creatures on the pale ground at aimed size, turned three-quarter, for the three lights; items=(label,blend,object,x[,yaw])"""
    with Stage() as s:
        obs=[]
        for label,blend,name,x,yaw in items: o=_append(blend,name); o.parent=None; o.location=(x,0,0); o.rotation_euler=(0,0,math.radians(yaw)); obs.append(o)
        R=[]
        for ln in LIGHT: s.light(ln); R.append(s.shot((0,-1,.27),size[0],size[1],110/.56,(0,0,.36)))
        _save(np.concatenate(R,0),out)
        for o in obs: bpy.data.objects.remove(o,do_unlink=True)
