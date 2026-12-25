"""MANEX-BOT Mini. X horizontal, Y altura, Z hacia el observador. mm."""
from pathlib import Path
from itertools import combinations
import csv
import numpy as np
import trimesh as tr
from manifold3d import CrossSection as C, Manifold as M
from PIL import Image

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'STL'
OUT.mkdir(exist_ok=True)
D = 3.4
parts = {}
axes = [(0,100)]
def disk(x,y,r):
    return C.circle(r,64).translate((x,y))

def hull(*points):
    return C.batch_hull([disk(*p) for p in points])

def slab(profile,z=0,h=6):
    return M.extrude(profile,h).translate((0,0,z))

def bore(m,points):
    for x,y in points:
        m -= slab(disk(x,y,D/2),-1,40)
    return m

def shell(profile,z,depth):
    return slab(profile,z,depth) - slab(profile.offset(-2),z+2,depth)

def dome(x,y,z,rx,ry,h):
    return M.sphere(1,48).scale((rx,ry,h)).translate((x,y,z-.2))

# Cubeta craneal, pestaña de cuello y antena
head = disk(0,128,20).scale((1.06,1))
neck = hull((0,100,6),(0,112,5))
antenna = hull((0,145,2),(0,154,1.6)) + disk(0,155,3.4)
skull = shell(head,0,16) + slab(neck+antenna)
face = slab(head,16,2.4) + dome(0,126,18.4,19,17,5)
for s in [-1,1]:
    ear = disk(s*20.5,128,5.8)
    skull += slab(ear-head,0,16)
    face += slab(ear,16,3) + dome(s*21,128,19,4.5,5,2)
    x = s*8
    face += dome(x,129,21,6.2,7,4)
    face += dome(x,129,24,3.6,4,2.4)
    face += dome(x,129,26,2,2,1.4)
    brow = hull((x-s*3,138,1),(x+s*3,137,1))
    face += slab(brow,18,4)
face += dome(0,124,22,2.2,1.8,2.6)
smile = disk(0,126,9) - disk(0,129,10)
smile -= C.square((30,20)).translate((-15,122))
face -= slab(smile,20,10)
parts['01_craneo'] = bore(skull,axes)
parts['02_rostro'] = face

chest = hull((0,82,14),(0,72,8))
tabs = hull((0,100,6),(0,90,6))
for s in [-1,1]:
    tabs += hull((s*23,87,6),(s*8,83,6))
    tabs += hull((s*10,64,6),(s*4,71,6))
    axes.extend([(s*23,87),(s*10,64)])
parts['03_tronco'] = bore(shell(chest,6.5,12)+slab(tabs-chest,6.5),axes)
plate = slab(chest,18.5,2.4) + dome(0,82,20.9,13,12,4)
for y in [69,73]:
    plate += slab(hull((-5,y,1),(5,y,1)),20,2.5)
parts['04_pecho'] = plate
for s,side in [(-1,'I'),(1,'D')]:
    a,b,c,d = (s*23,87),(s*32,62),(s*10,64),(s*11,34)
    axes.extend([b,d])
    for name,u,v,r in [('05_brazo',a,b,6),('06_muslo',c,d,6.6)]:
        link = slab(hull((*u,r),(*v,r)))
        x,y = np.mean([u,v],axis=0)
        link += dome(x,y,6,4,6,2)
        parts[name+side] = bore(link,[u,v])
    palm = disk(s*38,36,6.6) + hull((s*35,38,3),(s*31,40,2.4))
    arm = slab(hull((*b,6),(s*37,44,6.5))+palm,6.5)
    arm += dome(s*35,49,12.5,5.1,8,3) + dome(s*38,36,12.5,6,6,3)
    parts['07_antebrazo'+side] = bore(arm,[b])
    boot = hull((s*10,4,4),(s*20,4,4),(s*12,9,5))
    leg = slab(hull((*d,6.5),(s*12,9,7))+boot,6.5)
    leg += dome(s*11.5,21,12.5,6,9,3.5) + dome(s*15,5,12.5,8,4.7,5)
    parts['08_pierna'+side] = bore(leg,[d])

# Compatibilidad geométrica en posición neutra
for (n,a),(k,b) in combinations(parts.items(),2):
    assert (a ^ b).volume() < 1e-5,(n,k,(a ^ b).volume())
for x,y in axes:
    for radius,z,h in [(1.5,-1,20),(3.6,-5,5),(3.6,12.5,5),(3.6,6,.5)]:
        gauge = slab(disk(x,y,radius),z,h)
        for n,m in parts.items():
            assert (m ^ gauge).volume()<1e-5,(x,y,n,z)
# Ensayar poses discretas, un eje cada vez
for x,y in axes:
    side = 'I' if x<0 else 'D'
    group = {100:['01_craneo','02_rostro'],87:['05_brazo'+side,'07_antebrazo'+side],
             64:['06_muslo'+side,'08_pierna'+side],62:['07_antebrazo'+side],
             34:['08_pierna'+side]}[y]
    angle = 5 if not x else (10 if x>0 else -10)
    for n in group:
        moved = parts[n].translate((-x,-y,0)).rotate((0,0,angle)).translate((x,y,0))
        for k,b in parts.items():
            if k not in group:
                assert (moved ^ b).volume()<1e-5,(n,k,angle)
coupon = hull((-12,0,6),(12,0,6))
for x,r in [(-12,1.6),(0,1.7),(12,1.8)]:
    coupon -= disk(x,0,r)
coupon -= disk(-18,0,2)
parts['00_cupon'] = slab(coupon)
scene = tr.Scene()
layout = []
rows = []
X=Y=high=0
for name,m in parts.items():
    buf=m.to_mesh()
    mesh=tr.Trimesh(buf.vert_properties[:,:3],buf.tri_verts)
    local=mesh.copy()
    local.apply_translation(-mesh.bounds[0])
    path=OUT/(name+'.stl')
    local.export(path)
    test=tr.load_mesh(path)
    assert test.is_volume and test.body_count==1 and test.area_faces.min()>0,(name,test.body_count,test.area_faces.min())
    rows.append([name,*np.round(test.extents,2),len(test.faces),round(test.volume,2)])
    if name.startswith('00'):
        continue
    w,h,_=local.extents
    if X+w>165:
        X,Y,high=0,Y+high+5,0
    layout.append(local.apply_translation([X,Y,0]))
    X+=w+5
    high=max(h,high)
    mesh.visual.face_colors=[44,98,184,255] if name.startswith(('01','03','05','06')) else [222,233,246,255]
    scene.add_geometry(mesh,node_name=name)
bed=tr.util.concatenate(layout)
assert bed.body_count==12 and bed.extents[:2].max()<180,bed.extents
bed.export(ROOT/'bandeja.stl')

scene.apply_scale(.001)
scene.export(ROOT/'montaje.glb')
with (ROOT/'control.csv').open('w',newline='') as f:
    csv.writer(f).writerows([['pieza','ancho_mm','alto_frontal_mm','fondo_mm','triangulos','volumen_mm3']]+rows)
print(bed.extents)

# Lámina en proyección ortográfica a partir de los mismos triángulos.
canvas = np.full((1200,1440,3),[238,243,250],dtype=np.uint8)
depth = np.full(canvas.shape[:2],-np.inf)
for center,angle in [(350,0),(1060,-43)]:
    for name,m in parts.items():
        if name.startswith('00'):
            continue
        buf=m.rotate((0,angle,0)).to_mesh()
        pts=buf.vert_properties[:,:3][buf.tri_verts].astype(float)
        for t in pts:
            n=np.cross(t[1]-t[0],t[2]-t[0])
            if n[2]<=1e-9:
                continue
            n/=np.linalg.norm(n)
            t[:,0]=center+t[:,0]*6.9
            t[:,1]=1150-t[:,1]*6.9
            a,b,c=t
            u,v=b-a,c-a
            i,j=np.floor(t[:,:2].min(axis=0)).astype(int)
            k,l=np.ceil(t[:,:2].max(axis=0)).astype(int)
            Y,X=np.ogrid[j:l+1,i:k+1]
            det=u[0]*v[1]-u[1]*v[0]
            r=((X-a[0])*v[1]-(Y-a[1])*v[0])/det
            q=((Y-a[1])*u[0]-(X-a[0])*u[1])/det
            z=a[2]+r*u[2]+q*v[2]
            mask=(r>=-1e-7)&(q>=-1e-7)&(q+r<=1.0000001)&(z>depth[Y,X])
            yy,xx=np.where(mask)
            if not len(xx):
                continue
            depth[yy+j,xx+i]=z[mask]
            col=np.full((len(xx),3),[232,239,248])
            blue=[42,105,205]
            if name.startswith(('01','03','05','06')):
                col[:]=blue
            if name=='02_rostro':
                ang=np.radians(angle)
                x0=(xx+i-center)/6.9
                x=x0*np.cos(ang)-z[mask]*np.sin(ang)
                y=(1150-yy-j)/6.9
                h=x0*np.sin(ang)+z[mask]*np.cos(ang)
                eye=((abs(x)-8)/3.6)**2+((y-129)/4)**2
                col[(abs(x)>19)|(y>139+.024*x**2)|(eye<1)]=blue
                col[(eye<.28)|((y<122)&(h<20.1)&(h>19.9)&(abs(x)<8))]=[27,41,63]
            canvas[yy+j,xx+i]=col*(.48+.52*max(0,n@[-.32,.48,.81]))
Image.fromarray(canvas).resize((960,800),Image.Resampling.LANCZOS).save(ROOT/'vista.png')
