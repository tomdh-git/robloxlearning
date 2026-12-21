"""read test at play size and side-by-side with live pets (run in the live Blender after G is built)"""
import tempfile
def readsheet(S,out):
    exec(open(RT).read(),globals()); o=bpy.data.objects[S['name']]; rows=[]; info={}
    with Stage() as s:
        o.hide_render=False
        for ln in LIGHT:
            s.light(ln); big=[];sm=[]
            for k_,v in RV.items():
                big.append(s.shot(v,176,176,110/.56,(0,.05,.28))); sm.append(s.shot(v,88,88,48/.56,(0,.05,.28)))
            s.sc.render.film_transparent=True; s.g.hide_render=True; a=s.shot(RV['side'],176,176,110/.56,(0,.05,.28))[...,3]>.9; s.sc.render.film_transparent=False; s.g.hide_render=False
            L=_lab(big[2][...,:3]); snow=np.median(L[:40].reshape(-1,3),0); info[ln]=round(float((np.linalg.norm(L[a]-snow,axis=-1)<15).mean()),2)
            sr=np.concatenate(sm,1); rows.append(np.concatenate([np.concatenate(big,1),np.concatenate([sr,np.ones((88,352,4))*.12],0)],1))
        _save(np.concatenate(rows,0),out)
    print('share of side view within dE 15 of the ground',info)

def posesheet(S,poses,out,size=300):
    ps=[]
    for i,(k_,r) in enumerate(poses.items()):
        pose(S,r); print(k_,'stretch',stretch(S),'lowest z',round(float(getP(bpy.data.objects[S['name']].evaluated_get(bpy.context.evaluated_depsgraph_get()).data)[:,2].min()),3))
        p=os.path.join(tempfile.gettempdir(),'ps%d.png'%i); shoot(S,p,(.6,.8,.3) if 'tail' in k_ or 'other' in k_ else (-.8,-.6,.25),size,dist=1.9,samples=16); ps.append(p)
    pose(S,{}); sheet(ps,out,4)
def finals(S,poses):
    M=S['media']; J=lambda s:os.path.join(M,S['name']+'_'+s+'.png'); V=('front','side','top','threequarter','back','rear34'); pose(S,{})
    for v in V: shoot(S,J(v),v,512,dist=1.75,samples=40); shoot(S,J('sil_'+v),v,256,sil=True,dist=1.75,samples=4)
    sheet([J(v) for v in V],J('renders_sheet'),3); sheet([J('sil_'+v) for v in V],J('silhouettes_sheet'),3)
    for v in V:
        if v!='side' and v!='front' and v!='threequarter': os.remove(J(v))
        os.remove(J('sil_'+v))
    readsheet(S,os.path.join(M,'02_readtest.png')); posesheet(S,poses,os.path.join(M,'03_poses.png')); r=export(S)
    for t in ('critterlib.py','petlib.py','sheets.py',S['file']+'_species.py',S['file']+'_paint.py'):
        x=bpy.data.texts.get(t) or bpy.data.texts.new(t); x.from_string(open(os.path.join(S['out'],t)).read())
    for i in bpy.data.images:
        if i.name.startswith('bk_') or i.name==S['name']+'Albedo': i.pack()
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(S['out'],S['name']+'.blend')); return r
