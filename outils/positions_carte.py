# positions des communes, dans l'ordre de donnees/index.json, sur un carré de 1000 x 1000
# usage : python3 positions_carte.py DOSSIER_SOURCE donnees
import json,glob,math,sys
G={}
for f in glob.glob(sys.argv[1]+'/geo/*.json'):
    for g in json.load(open(f)):
        if g.get('centre'): G[g['code']]=g['centre']['coordinates']
I=json.load(open(sys.argv[2]+'/index.json'))['communes'];K=math.cos(math.radians(46.6))
# cadres (gauche, haut, largeur) des outre-mer, à des échelles différentes
OM={'971':(0,700,110),'972':(0,825,95),'973':(120,825,110),'974':(255,860,85),'976':(365,870,70)}
B={}
for n,c,p,d in I:
    k=d if d in OM else 'M'; lo,la=G[c]; b=B.setdefault(k,[9e9,-9e9,9e9,-9e9]); q=K if k=='M' else math.cos(math.radians(la)); x=lo*q; b[0]=min(b[0],x);b[1]=max(b[1],x);b[2]=min(b[2],la);b[3]=max(b[3],la)
P=[];
for n,c,p,d in I:
    k=d if d in OM else 'M'; lo,la=G[c]; b=B[k]; q=K if k=='M' else math.cos(math.radians(la)); x=lo*q
    if k=='M': s=1000/max(b[1]-b[0],b[3]-b[2]); X=(x-b[0])*s;Y=(b[3]-la)*s
    else: l,t,w=OM[k]; s=w/max(b[1]-b[0],b[3]-b[2]); X=l+(x-b[0])*s;Y=t+(b[3]-la)*s
    P+=[round(X),round(Y)]
json.dump(P,open(sys.argv[2]+'/points.json','w'),separators=(',',':'));print(len(P)//2,max(P[::2]),max(P[1::2]),B['M'])
