# hızlı bakış: python3 sahne.py cikti.png  ad:klip:t ...
import sys;exec(open('/home/claude/w/mh/insan2.py').read());pi=math.pi
bpy.ops.wm.read_factory_settings(use_empty=True);C=bpy.context;S=C.scene;g=mesh('g',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],kumas('z',(.35,.28,.2)));C=S.collection
def emp(p,l):o=bpy.data.objects.new('e',None);C.objects.link(o);o.location=l;o.parent=p;return o
zb=lambda x,y:0
exec(open('/home/claude/reels/motor3b/gercek.py').read())
S.render.engine='CYCLES';S.cycles.samples=10;S.cycles.use_denoising=True;S.render.resolution_x=300;S.render.resolution_y=480;S.view_settings.view_transform='AgX'
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.5,.55,.62,1);W.node_tree.nodes['Background'].inputs[1].default_value=.7
l=bpy.data.lights.new('s','SUN');l.energy=3.4;l.angle=.03;l.color=(1,.85,.68);o=bpy.data.objects.new('s',l);C.objects.link(o);o.rotation_euler=(math.radians(52),0,math.radians(-42))
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);C.objects.link(co);S.camera=co;c.lens=60
KS={};import cv2;I=[]
for a in sys.argv[2:]:
    ad,kl,t,*r=a.split(':');K=KS.get(ad) or KS.setdefault(ad,Gercek(ad,'/home/claude/w/mh/cikti'))
    for q in KS.values():q.gizle()
    K.oyna(kl,float(t),0,0,pi);yk=r and r[0]=='y';ot=float(K.al(kl)['kem'][0][K.KE['head']][2,3]) if 1 else 0;zg=1.62 if kl not in('otur','anlat','dua','uzan') else .80
    co.location=(-.45,-1.6,zg+.02) if yk else (-1.0,-3.9,1.2);b=Vector((0,-.05,zg-.08)) if yk else Vector((0,0,.92 if zg>1 else .5));co.rotation_euler=(b-co.location).to_track_quat('-Z','Y').to_euler();S.render.filepath='/tmp/s.png';bpy.ops.render.render(write_still=True);I.append(cv2.imread('/tmp/s.png'))
n=6;I+=[I[0]*0]*(-len(I)%n);cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
