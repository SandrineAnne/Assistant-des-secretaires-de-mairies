# lit l'export national BANATIC et garde l'essentiel
import zipfile,re,html,json,sys
z=zipfile.ZipFile('banatic_france.bin');f=z.open('xl/worksheets/sheet1.xml')
def col(s):
    n=0
    for ch in s: n=n*26+ord(ch)-64
    return n-1
pat=re.compile(rb'<c r="([A-Z]+)\d+"[^>]*?(?:/>|><is><t[^>]*>(.*?)</t></is></c>|><v>(.*?)</v></c>)',re.S)
buf=b'';H=None;G={};M=[];n=0
while True:
    d=f.read(1<<23)
    if not d: break
    buf+=d;parts=buf.split(b'</row>');buf=parts.pop()
    for r in parts:
        row={col(a.decode()):html.unescape((b or c).decode()).strip() for a,b,c in pat.findall(r)}
        if H is None: H=row;I={v:k for k,v in H.items()};continue
        n+=1;s=row.get(3)
        if s not in G:
            g=lambda k:row.get(I[k],'')
            G[s]=dict(nom=row.get(4,''),nature=row.get(5,''),fin=row.get(6,''),carte=g('Syndicat à la carte'),siege=row.get(2,''),adr=' '.join(x for x in (row.get(16,''),row.get(17,''),row.get(19,''),row.get(20,'')) if x),tel=row.get(21,''),mail=row.get(22,''),site=row.get(23,''),teom=g('TEOM'),reom=g('REOM'),pop=g('Population totale'),nb=g('Nombre de membres'),dep=row.get(0,'')[:3].strip(),
              comp=[i for i in range(52,178) if row.get(i)=='OUI'])
        M.append((s,row.get(46,''),row.get(47,''),row.get(48,''),[i for i in range(52,178) if row.get(i)=='OUI']))
json.dump({'H':{k:v for k,v in H.items()},'G':G},open('banatic_g.json','w'),ensure_ascii=False)
diff=sum(1 for s,_,_,_,c in M if c!=G[s]['comp'])
json.dump([(s,m,nm,cat,(c if c!=G[s]['comp'] else 0)) for s,m,nm,cat,c in M],open('banatic_m.json','w'),ensure_ascii=False)
print(n,len(G),'membres à compétences propres:',diff)
