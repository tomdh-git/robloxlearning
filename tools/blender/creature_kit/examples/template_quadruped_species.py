"""TEMPLATE species file: a generic small four-legged creature. Not a finished design: copy it, rename it, and change shape,
bones, paint and poses to the spec in the game's own style bible. Values are plausible starting points, not a look to keep.
Anatomy: 1 body, 1 head, 2 ears (both upright), 2 eyes, 1 nose, 4 legs, 1 tail. Hidden: 2 closed-eye arcs.
Personality line goes here (one word shown in pose and expression).
Load after critterlib, petlib, petlib5b, petlib6 (see the kit README). Units are raw kit units; height converts to metres."""
import os
# Set to the game's own folder before use, e.g. r'...\games\<game>'. Outputs go under exports\ and media\ there.
GAME_DIR=r'C:\path\to\games\<game>'
def make():
    S=dict(name='Template_Quadruped',file='template_quadruped',height=.56,voxel=.004,tint='8A8A8A',out=os.path.join(GAME_DIR,'exports','characters'),media=os.path.join(GAME_DIR,'media','models','characters'))
    S['parts']=['Body','HeadM','EarL','EarR','EyeL','EyeR','Nose','ShutL','ShutR']
    S['tris']=dict(Body=3300,HeadM=2500,EarL=900,EarR=900,EyeL=400,EyeR=400,Nose=160,ShutL=120,ShutR=120)
    ch=S['chains']={}
    for q,x in (('L',1),('R',-1)):
        ch['legF'+q]=dict(nodes=[(x*.075,-.08,.10,.05),(x*.08,-.1,.062,.047),(x*.083,-.122,.042,.044)])
        ch['legB'+q]=dict(nodes=[(x*.105,.09,.11,.08),(x*.12,.055,.07,.058),(x*.126,-.005,.037,.037),(x*.128,-.035,.036,.035)])
    ch['tail']=dict(nodes=[(0,.14,.15,.045),(0,.2,.19,.05),(0,.24,.22,.03)])
    S['puffs']=[]
    def shape(S):
        def loaf(P): P=P.copy(); P[:,0]*=1+.05*ss(-.2,.7,P[:,1]); P[:,2]*=1+.08*ss(-.2,.6,P[:,1]); return P
        fuse('Body',[sell('_b',(0,.035,.142),(.15,.16,.11),2.4,loaf)]+[tube('_'+k,c['nodes']) for k,c in ch.items()]+[tube('_p%d'%i,n) for i,n in enumerate(S['puffs'])],S,22)
        def skull(P): P=P.copy(); P[:,0]*=1.02+.06*ss(.2,-.7,P[:,2]); return P
        hd=fuse('HeadM',[sell('_h',(0,-.07,.278),(.17,.14,.13),2.5,skull),sell('_m',(0,-.175,.235),(.07,.05,.045),2.2)],S,16,6)
        eyes6(S,hd); build_nose(S,hd)
    S['shape']=shape
    S['eyes']=dict(x=.105,z=.29,n=(.46,-.88,.04),r=(.042,.046),sink=.006,depth=.017,roll=0)
    S['nose']=dict(n=(0,-.94,.34),off=(0,.004,.030),r=(.02,.013,.014))
    ear=lambda sx:dict(nodes=[(sx*.07,-.035,.345,.044),(sx*.085,-.03,.40,.06),(sx*.10,-.02,.455,.06),(sx*.112,-.01,.505,.035)],F=(sx*.42,-.9,.1),t=.03,cup=.024,fold=.5,bone='Head',round=.78)
    S['blades']=dict(EarL=ear(1),EarR=ear(-1))
    S['bones']={'Root':((0,.03,0),(0,.03,.08),None),'Spine':((0,.12,.14),(0,-.04,.17),'Root'),'Head':((0,-.03,.185),(0,-.03,.39),'Spine'),'Tail1':((0,.145,.14),(0,.25,.2),'Spine')}
    for q,x in (('L',1),('R',-1)):
        S['bones']['LegF%s_Upper'%q]=((x*.073,-.09,.11),(x*.076,-.105,.065),'Root'); S['bones']['LegF%s_Lower'%q]=((x*.076,-.105,.065),(x*.078,-.125,.02),'LegF%s_Upper'%q)
        S['bones']['LegB%s_Upper'%q]=((x*.112,.085,.12),(x*.122,.06,.06),'Root'); S['bones']['LegB%s_Lower'%q]=((x*.122,.06,.06),(x*.128,-.04,.03),'LegB%s_Upper'%q)
    def weights(S,o,P,b,W,ix):
        W[b,ix('Spine')]=1
        for q,sx in (('FL',1),('FR',-1),('BL',1),('BR',-1)):
            nd=ch['leg'+q]['nodes']; up,lo='Leg%s_Upper'%q,'Leg%s_Lower'%q; zt=.105 if q[0]=='F' else .115; own=ss(.022,-.004,chain_d(P,nd)[0]) if q[0]=='F' else ss(.04,-.035,chain_d(P,nd)[0]); fb=ss(-.06,-.085,P[:,1]) if q[0]=='F' else ss(-.085,-.06,P[:,1])
            w=b*own*fb*(ss(zt,zt-.05,P[:,2]) if q[0]=='F' else ss(.16,.05,P[:,2]))*ss(.012,.045,P[:,0]*sx); l=ss(.07,.04,P[:,2]); W[:,ix('Spine')]-=w; W[:,ix(up)]+=w*(1-l); W[:,ix(lo)]+=w*l
        t=b*ss(.145,.18,P[:,1]); W*=(1-t)[:,None]; W[:,ix('Tail1')]+=t
        return smooth_w(o,W,b,16)
    S['weights']=weights
    S['dens']=lambda p,c,n:{3:2.3,9:.5,4:1.5,8:2.2,2:1.35}.get(p,1.0) if p!=6 else (2.0 if n[1]<-.35 else 1.2)
    # Placeholder neutral palette: replace every role with the style bible's hex values.
    S['pal']=lambda M:dict(LIGHT=hx('E6E2DA'),COAT=hx('9A8F82'),MID=hx('C2B8AA'),DEEP=hx('5E554C'),ACCENT=hx('C8664A'),INK=hx('1C1C24'))
    S['paint']=paint
    sq={'Spine':('T',(0,0,-.035)),'Head':('T',(0,0,-.03))}
    S['poses']={'rest':{},'blink':dict(shut=True,view='front'),'deep squash':{**sq,'EarL':('X',-20),'EarR':('X',-20)},
      'stretch':{'Root':('T',(0,0,.05)),'Spine':('T',(0,0,.02)),'Head':('T',(0,0,.025)),'LegFL_Upper':('X',25),'LegFR_Upper':('X',25),'LegBL_Upper':('X',-25),'LegBR_Upper':('X',-25)},
      'run push':{'Root':('T',(0,0,.05)),'Spine':('X',4),'LegFL_Upper':('X',-32),'LegFR_Upper':('X',-26),'LegBL_Upper':('X',32),'LegBR_Upper':('X',26),'LegBL_Lower':('X',8),'LegBR_Lower':('X',8),'view':'side'},
      'run gather':{'Root':('T',(0,0,.03)),'LegFL_Upper':('X',28),'LegFR_Upper':('X',24),'LegBL_Upper':('X',-30),'LegBR_Upper':('X',-26),'Spine':('X',-8),'Head':('X',6),'view':'side'},
      'sleep':{'Spine':('T',(0,0,-.03)),'Head':('X',14),'EarL':('X',-40),'EarR':('X',-40),'shut':True},'head turn':{'Head':('Z',38)},'head up':{'Head':('X',-22),'view':'side'},
      'tail wag':{'Tail1':('Z',28),'view':'rear34'},'wink tilt':{'Head':('Y',16),'shut':'L','view':'front'}}
    return S
def paint(S,M,p):
    x,y,z,pid,pos=M['x'],M['y'],M['z'],M['pid'],M['pos']; L,C,MD,DP,AC,INK=[p[k] for k in ('LIGHT','COAT','MID','DEEP','ACCENT','INK')]
    c=M['zero']+C; bd=pid==0; hd=pid==6; ax=np.abs(x)
    # darker back: a soft-edged band along the top of the body
    c=mix(c,DP,bd*hard(.05-ax,.002)*hard((z-.17),.002))
    # lighter belly: an oval on the underside
    c=mix(c,L,bd*hard((1-np.sqrt((ax/.08)**2+((z-.08)/.05)**2))*.05,.0014)*(y<.05))
    # tail tip in the mid colour
    c=mix(c,MD,bd*(y>.2)*hard(z-.2,.002))
    # muzzle: one light oval
    c=mix(c,L,hd*hard((1-np.sqrt((ax/.08)**2+((z-.235)/.05)**2))*.05,.0014)*(y<-.08))
    for n,l in S['blades'].items():
        m=(pid==2)&((x>0)==(n=='EarL')); q=leaf_uv(l,pos[m]); u,v,f=q.T; t=np.zeros((len(u),3))+(C[m] if np.ndim(C)==3 else C)
        front=f>0; A=AC[m] if np.ndim(AC)==3 else AC; D=DP[m] if np.ndim(DP)==3 else DP
        pn=np.minimum((.6-np.abs(v))*.06,np.minimum((u-.15)*.3,(.85-u)*.3))
        t=mix(t,D,hard((u-.6)*.3,.002)*(~front)); c[m]=mix(t,A,hard(pn,.0014)*front)
    c[pid==4]=AC[pid==4] if np.ndim(AC)==3 else AC
    c[pid==8]=1.
    return eyes_paint(S,M,c,INK)
