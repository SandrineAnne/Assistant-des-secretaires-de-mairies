#!/usr/bin/env python3
"""Construit les fiches préremplies de toutes les communes et intercommunalités de France.

Entrée  : les fichiers publics rangés dans SRC (voir SOURCES.md et telecharger_sources.py)
Sortie  : donnees/communes/<dep>.json, donnees/intercommunalites/<dep>.json, donnees/index.json
Aucune donnée nominative : les noms des élus et des agents présents dans les sources ne sont pas repris.
"""
import unicodedata, csv, json, sys, io, re, os, math, zipfile, collections, datetime
import duckdb
# même ordre à chaque passage : seules les vraies nouveautés apparaissent dans l'historique
if os.environ.get('PYTHONHASHSEED') != '0': os.execve(sys.executable, [sys.executable] + sys.argv, {**os.environ, 'PYTHONHASHSEED': '0'})
SRC = sys.argv[1]; OUT = sys.argv[2]; JOUR = sys.argv[3] if len(sys.argv) > 3 else datetime.date.today().isoformat()
csv.field_size_limit(1 << 30)
S = lambda *p: os.path.join(SRC, *p)
J = lambda p: json.load(open(S(p), encoding='utf-8'))
MOIS = 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
def dfr(s):
    m = re.match(r'(\d{4})-?(\d\d)-?(\d\d)', s or ''); 
    return f"{int(m[3])}{'er' if int(m[3]) == 1 else ''} {MOIS[int(m[2])-1]} {m[1]}" if m and 1 <= int(m[2]) <= 12 else ''
def n(x, d=0):
    if x is None or (isinstance(x, float) and math.isnan(x)): return None
    s = f"{x:,.{d}f}".replace(',', ' ').replace('.', ','); return s[1:] if s in ('-0',) else s.replace('-', '−')
def eur(x):
    if x is None: return None
    a = abs(x)
    return (n(x/1e6, 1 if a >= 1e7 else 2) + ' M€') if a >= 1e6 else (n(round(x, -2)) + ' €')
def pct(a, b, d=0): return n(100*a/b, d) + ' %' if a is not None and b else None
# --------------------------------------------------------------- découpage
deps = {d['code']: d for d in J('package/data/departements.json')}; regs = {r['code']: r['nom'] for r in J('package/data/regions.json')}
arrs = {a['code']: a['nom'] for a in J('package/data/arrondissements.json')}
OK = lambda d: d and (len(d) == 2 or d in ('971', '972', '973', '974', '976'))
COM = {}; ASSO = collections.defaultdict(list)
for c in J('package/data/communes.json'):
    if c['type'] == 'commune-actuelle' and OK(c.get('departement')): COM[c['code']] = c
    elif c['type'] in ('commune-deleguee', 'commune-associee') and c.get('chefLieu'): ASSO[c['chefLieu']].append(c['nom'])
GEO = {}
for f in os.listdir(S('geo')):
    for g in json.load(open(S('geo', f))): GEO[g['code']] = g
SIREN = {c['siren']: k for k, c in COM.items() if c.get('siren')}
EPCI = {e['code']: e for e in J('package/data/epci.json')}; EDE = {m['code']: e['code'] for e in EPCI.values() for m in e['membres']}
PTOT = {m['code']: m.get('populationTotale') for e in EPCI.values() for m in e['membres']}
# --------------------------------------------------------------- BANATIC
b = J('banatic_g.json'); G = b['G']; M = J('banatic_m.json'); BC = collections.defaultdict(list); BG = collections.defaultdict(list); MEM = collections.defaultdict(list)
for s, m, nm, cat, c in M:
    if cat == 'commune' and m in SIREN: BC[SIREN[m]].append(s); MEM[s].append(SIREN[m])
    elif cat == 'groupement': BG[m].append(s)
FP = {'CC', 'CA', 'CU', 'METRO', 'MET69'}; NAT = {'CC': 'communauté de communes', 'CA': "communauté d'agglomération", 'CU': 'communauté urbaine', 'METRO': 'métropole', 'MET69': 'métropole', 'EPT': 'établissement public territorial', 'SIVU': 'syndicat', 'SIVOM': 'syndicat', 'SMF': 'syndicat mixte', 'SMO': 'syndicat mixte', 'PETR': 'pôle territorial', 'POLEM': 'pôle métropolitain'}
THEMES = [('Eau potable', [61]), ('Assainissement collectif', [62]), ('Assainissement non collectif', [63]), ('Eaux pluviales urbaines', [64]), ('Rivières et inondations', [66, 67, 68, 69]), ('Collecte des déchets', [82]), ('Traitement des déchets', [83]),
 ("Plan local d’urbanisme", [126]), ("Instruction des permis", [132]), ('Voirie communale', [141]), ('Éclairage public', [57]), ("Réseau d'électricité", [52]), ('Défense incendie (points d’eau)', [163]), ('Écoles', [115, 114]), ('Cantine', [122]), ('Périscolaire', [116, 123]), ('Crèches', [92]), ('Transport scolaire', [134]), ('Cimetières', [87]), ('Fourrière animale', [177]), ("Accueil des gens du voyage", [157]), ('Tourisme', [107])]
NOTE = {'Voirie communale': " (souvent certaines voies seulement)", 'Écoles': " (en partie : voir les statuts)"}
def qui(groupes, idx):
    r = []
    for s in groupes:
        if s in G and any(i in G[s]['comp'] for i in idx): r.append(s)
    return r
def lib(s): return G[s]['nom']
def competences(code):
    gs = sorted(set(BC[code]), key=lambda s: (G[s]['nature'] not in FP, G[s]['nature'] != 'EPT', G[s]['nom'], s)); ep = next((s for s in gs if G[s]['nature'] in FP), None)
    L = collections.OrderedDict(); seules = []; REL = collections.OrderedDict()
    for t, idx in THEMES:
        q = qui(gs, idx); u = t[0].lower() + t[1:]
        if not q: seules.append(u); continue
        for s in q[:3]: L.setdefault(lib(s), []).append(u + NOTE.get(t, ''))
        if q[0] == ep:
            for x in qui(BG.get(ep, []), idx)[:2]:
                if x != ep: REL.setdefault(lib(x), []).append(u)
    nep = lib(ep) if ep else None
    out = ([f"{nep} s'occupe de : {', '.join(L.pop(nep))}"] if nep in L else [])
    if REL: out.append("Elle confie une partie de ces missions, selon les secteurs, à : " + ' ; '.join(f"{k} ({', '.join(v[:4])})" for k, v in list(REL.items())[:7]))
    out += [f"{k} : {', '.join(v)}" for k, v in L.items()]
    if seules: out.append("Rien de déclaré à l'État, donc en principe la commune : " + ', '.join(seules))
    return out, ep, [s for s in gs if s != ep]
# --------------------------------------------------------------- annuaire
AN = {a['id']: a for f in ('annuaire.json', 'annuaire2.json') for a in J(f)}
def fld(a, k):
    try: v = [x['valeur'] for x in json.loads(a[k] or '[]') if x.get('valeur')]; return v[0].strip() if v else ''
    except Exception: return ''
def adresse(a):
    try: L = json.loads(a['adresse'] or '[]')
    except Exception: return ''
    x = next((y for y in L if y.get('type_adresse') == 'Adresse'), L[0] if L else None)
    if not x: return ''
    return ' '.join(p for p in (x['numero_voie'] + ',' if x.get('numero_voie') else '', x.get('code_postal', ''), x.get('nom_commune', '')) if p)
JR = ['Lundi', 'Mardi', 'Mercredi', 'Jeudi', 'Vendredi', 'Samedi', 'Dimanche']
def horaires(a):
    try: P = json.loads(a['plage_ouverture'] or '[]')
    except Exception: return ''
    h = lambda t: (str(int(t[:2])) + ' h' + (' ' + t[3:5] if t[3:5] != '00' else '')) if t else ''
    D = {}
    for p in P:
        v = ' et '.join(f"{h(p['valeur_heure_debut_'+i])}–{h(p['valeur_heure_fin_'+i])}" for i in '12' if p.get('valeur_heure_debut_'+i))
        if p.get('nom_jour_debut') in JR and p.get('nom_jour_fin') in JR and v:
            for k in range(JR.index(p['nom_jour_debut']), JR.index(p['nom_jour_fin'])+1): D[k] = (D[k] + ' et ' + v) if k in D and v not in D[k] else v
    R = collections.OrderedDict()
    for k in sorted(D): R.setdefault(D[k], []).append(JR[k].lower())
    return ' ; '.join(', '.join(j) + ' ' + v for v, j in R.items())
MAIRIE = {}
for a in AN.values():
    for p in json.loads(a['pivot'] or '[]'):
        if p['type_service_local'] == 'mairie':
            for c in p['code_insee_commune']:
                if c in COM:
                    s = (('déléguée' in a['nom'] or 'annexe' in a['nom'].lower() or 'associée' in a['nom']), a['nom'] != 'Mairie - ' + COM[c]['nom'], a['nom'])
                    if c not in MAIRIE or s < MAIRIE[c][0]: MAIRIE[c] = (s, a)
MAIRIE = {k: v[1] for k, v in MAIRIE.items()}
CPT = collections.defaultdict(dict); q = duckdb.connect()
for c, t, i in q.execute(f"select code_insee_commune,code_type_service_local,id_service_local from '{S('compet.parquet')}'").fetchall(): CPT[c].setdefault(t, []).extend(json.loads(i))
FS = []
for r in csv.DictReader(open(S('fs.csv'), encoding='utf-8-sig'), delimiter=';'):
    try: FS.append((float(r['latitude']), float(r['longitude']), r['lib_fs'].strip(), r['insee_com'], f"{r['adresse'].strip()}, {r['code_postal']} {r['lib_com']}", r['telephone'], r['format_fs']))
    except ValueError: pass
def km(a, b, c, d): return 111.2*math.hypot(a-c, (b-d)*math.cos(math.radians(a)))
RET = []; PRE = set('agnes alain albert alexandra alexandre alexis alice aline amandine anais andre angelique anne annick annie anthony antoine arnaud audrey aurelie aurore beatrice benedicte benjamin benoit bernadette bernard brigitte bruno camille carine carole caroline catherine cecile celine chantal charlotte christelle christian christiane christine christophe claire claude claudine colette corinne cyril cyrille damien daniel danielle david delphine denis denise didier dominique dorothee eliane elisabeth elise elodie emilie emmanuel emmanuelle eric estelle eugenie evelyne fabien fabienne fabrice fanny florence florian francis franck francois francoise frederic frederique gaelle genevieve georges gerald gerard geraldine ghislaine gilles gregory guillaume guy helene henri herve huguette isabelle jacqueline jacques jean jeanne jennifer jeremy jerome joel joelle jose josette josiane julie julien juliette karine kevin laetitia laura laurence laurent lea liliane lionel louis luc lucie ludovic lydie magali manon marc marcel marie marielle marina marine marion martial martine mathieu maud maurice maxime melanie michel michele mickael mireille monique muriel mylene myriam nadege nadia nadine nathalie nicolas nicole odile olivier pascal pascale patrice patricia patrick paul pauline philippe pierre rachel raphael raymond regine regis remi rene richard robert roger roland romain sabine sabrina samuel sandra sandrine sebastien serge severine simon solange sonia sophie stephane stephanie suzanne sylvain sylviane sylvie thierry thomas valerie vanessa veronique vincent virginie viviane xavier yann yannick yoann yolande yves yvette yvon'.split())
def courriel(m, nom):
    """Garde une adresse de service ; retire celle qui ressemble au nom d'une personne (RGPD)."""
    m = (m or '').split(';')[0].strip()
    if '@' not in m: return ''
    z = lambda t: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', t.lower().replace('œ', 'oe')).encode('ascii', 'ignore').decode()); u, d = z(m.split('@')[0]), z(m.split('@')[1]); N = z(nom)
    if set(re.split(r'[._-]', m.lower().split('@')[0])) & PRE - set(re.split(r'\W+', nom.lower())) and 'mairie' not in u: RET.append((nom, m)); return ''
    if re.search(r'mair|commu|ville|accueil|contact|secr|admin|info|bureau|service|cabinet|^dg|guichet|affaires|president|juridique|population|webmaster|bienvenue|viepratique|cdc|^sg|^cob|genera|adjoint|bourg|village|etat|elus|courrier|munic|urban|compta|direction|siege|agglo|metrop|^cc|^ca|public|social|^cg|^sm|^si|sgc|^t[0-9]|greffe|archive|caue|ddt|pref|cdg|depart|^ad[0-9]|^cad|^dad|dac|tresor|standard|cellule|com$|rh$|^adm|^dir', u): return m
    if u[:4] in N or any(len(w) > 3 and w[:4] in u for w in re.split(r'\W+', unicodedata.normalize('NFKD', nom.lower().replace('œ', 'oe')).encode('ascii', 'ignore').decode())): return m
    RET.append((nom, m)); return ''
def contact(a, adr):
    t = fld(a, 'telephone'); m = courriel(a.get('adresse_courriel'), a['nom']); w = fld(a, 'site_internet'); w = '' if 'gendarmerie.interieur' in w or 'impots.gouv.fr' in w else w
    return ', '.join(x for x in (adresse(a) if adr else '', t, m or w) if x)
def lieu(a): return a['nom'].split(' - ', 1)[1].replace(' - ', ', ') if ' - ' in a['nom'] else ''
ORD = [('prefecture', 'Préfecture', 1), ('sous_pref', 'Sous-préfecture', 1), ('cdg', 'Centre de gestion (personnel, paie, statut)', 0), ('tresorerie', 'Comptable public', 0), ('ddt', 'Direction des territoires (urbanisme, risques)', 0), ('gendarmerie', 'Gendarmerie', 0), ('ad', 'Archives départementales', 0), ('caue', "CAUE (conseil gratuit en architecture)", 0), ('ta', 'Tribunal administratif', 0)]
# ressort des tribunaux administratifs : code de justice administrative, article R. 221-3 (l'annuaire donne plusieurs tribunaux par commune)
TA = {}
for v, ds in {'Amiens': '02 60 80', 'Bastia': '2A 2B', 'Besançon': '25 39 70 90', 'Bordeaux': '24 33 47', 'Caen': '14 50 61', 'Cergy-Pontoise': '92 95', 'Châlons-en-Champagne': '08 10 51 52', 'Clermont-Ferrand': '03 15 43 63', 'Dijon': '21 58 71 89', 'Grenoble': '26 38 73 74', 'Lille': '59 62', 'Limoges': '19 23 36 87', 'Lyon': '01 07 42 69', 'Marseille': '04 05 13', 'Melun': '77 94', 'Montpellier': '11 34 66', 'Montreuil': '93', 'Nancy': '54 55 88', 'Nantes': '44 49 53 72 85', 'Nice': '06', 'Nîmes': '30 48 84', 'Orléans': '18 28 37 41 45', 'Paris': '75', 'Pau': '32 40 64 65', 'Poitiers': '16 17 79 86', 'Rennes': '22 29 35 56', 'Rouen': '27 76', 'Strasbourg': '57 67 68', 'Toulon': '83', 'Toulouse': '09 12 31 46 81 82', 'Versailles': '78 91', 'Guadeloupe': '971', 'Martinique': '972', 'Guyane': '973', 'La Réunion': '974', 'Mayotte': '976'}.items():
    for d in ds.split(): TA[d] = v
TAN = {a['nom'].split(' - ', 1)[1]: a for a in AN.values() if a['nom'].startswith('Tribunal administratif - ')}
def dep_adr(a): m = re.search(r'\b(\d{5})\b', adresse(a)); x = m[1] if m else ''; return x[:3] if x[:2] == '97' else x[:2]
CIG = {'78': 'Grande couronne', '91': 'Grande couronne', '95': 'Grande couronne', '92': 'Petite couronne', '93': 'Petite couronne', '94': 'Petite couronne'}
def dist(a, code):
    try: x = json.loads(a['adresse'])[0]; lo, la = GEO[code]['centre']['coordinates']; return km(la, lo, float(x['latitude']), float(x['longitude']))
    except Exception: return 999
def choisir(t, code, ids):
    d = COM[code]['departement']; d2 = '20' if d in ('2A', '2B') else d
    if t == 'ta': a = next((x for k, x in TAN.items() if k == TA.get(d) or (len(d) == 3 and TA[d].split()[-1] in k)), None); return [a] if a else []
    if t == 'cdg' and d in CIG: return [a for a in AN.values() if 'CIG' in a['nom'] and CIG[d] in a['nom']][:1]
    A = [AN[i] for i in ids]
    if t == 'sous_pref': return [a for a in A if lieu(a) == arrs.get(COM[code].get('arrondissement'))][:1]
    if t in ('prefecture', 'cdg', 'ddt', 'ad', 'caue') and len(A) > 1:
        z = [a for a in A if dep_adr(a) == d2]; y = [a for a in (z or A) if deps[d]['nom'] in a['nom']]; return (y or z)[:1]
    if t == 'tresorerie':
        z = [a for a in A if 'SGC' in a['nom'] or 'gestion comptable' in a['nom']]; return sorted(z or A, key=lambda a: dist(a, code))[:2]
    return A[:1]
def interlocuteurs(code):
    L = []
    for t, l, adr in ORD:
        z = choisir(t, code, [i for i in dict.fromkeys(CPT[code].get(t, [])) if i in AN])
        if z: L.append(f"- {l} : " + ' ; '.join(', '.join(x for x in (lieu(a), contact(a, adr)) if x) for a in z))
    return L
def fserv(code):
    g = GEO.get(code)
    if not g or not g.get('centre'): return ''
    lo, la = g['centre']['coordinates']; v = sorted((km(la, lo, f[0], f[1]), f) for f in FS if abs(f[0]-la) < .5 and abs(f[1]-lo) < .7 and f[6] == 'Fixe')[:2]
    return ' ; '.join(f"{f[2]}{' (dans la commune)' if f[3] == code else f' (à {max(1, round(d))} km)'}, {f[4]}{', ' + f[5] if f[5] else ''}" for d, f in v)
# --------------------------------------------------------------- Insee
I = collections.defaultdict(dict)
for o, g, t, m, p, v in q.execute(f"select o,g,t,m,p,v from '{SRC}/insee.parquet' where v is not null").fetchall(): I[(o, g)][(t, m, p)] = v
ANS = J('annees.json')
def an(t, m, k=1):
    """k-ième année la plus récente disponible pour cette donnée."""
    y = sorted({p for i, (kk, d) in enumerate(I.items()) if i % 37 == 0 for (a, b, p) in d if a == t and b == m}); return y[-k] if len(y) >= k else (y[0] if y else '')
YP, YL, YR, YE, YN, YV = an('POP_T1', 'POP'), an('LOG_T1', 'DWELLINGS'), an('REV_T1', 'MED_SL'), an('ACT_T4', 'POP_AGE_Y_GE15_EMPSTA_ENQ_1'), an('RFD_G1', 'LVB'), an('REU', 'VOTERS_NATIONALITY_250_REU_ELECTION_TYPE_MUN'); YA = max([y for y in {p for d in list(I.values())[:3000] for (a, b, p) in d if a == 'POP_T1'} if int(y) <= int(YP) - 5] or ['']); YB = max(p for d in list(I.values())[:3000] for (a, b, p) in d if a.startswith('EQUIP')); YC, YF, YD = ANS['comptes'], ANS['impots'], ANS['dotations']
print('années :', dict(population=YP, avant=YA, logements=YL, revenus=YR, emploi=YE, naissances=YN, commerces=YB, comptes=YC, impots=YF, dotations=YD))
EQ = [('B105', 'supermarché', 'supermarchés'), ('B201', 'supérette', 'supérettes'), ('B202', 'épicerie', 'épiceries'), ('B207', 'boulangerie', 'boulangeries'), ('B316', 'station-service', 'stations-service'), ('A501', 'coiffeur', 'coiffeurs'), ('D265', 'médecin généraliste', 'médecins généralistes'), ('D281', 'infirmier', 'infirmiers'), ('D277', 'dentiste', 'dentistes'), ('D279', 'kinésithérapeute', 'kinésithérapeutes'), ('D307', 'pharmacie', 'pharmacies'), ('F307', 'bibliothèque', 'bibliothèques')]
def habitants(o, g):
    d = I.get((o, g), {}); P = lambda m, y=YP: d.get(('POP_T1', m, y)); p = P('POP'); L = []
    if not p: return L
    a = P('POP', YA); evo = f", soit {'+' if p >= a else '−'}{n(abs(p-a)/a*100, 1)} % depuis {YA}" if a else ''
    j, v65, v80 = P('POP_AGE_Y_LT15'), (P('POP_AGE_Y65T79') or 0) + (P('POP_AGE_Y_GE80') or 0), P('POP_AGE_Y_GE80')
    L.append(f"Population {n(p)} habitants en {YP}{evo}. Moins de 15 ans : {pct(j, p)}. 65 ans et plus : {pct(v65, p)}, dont {n(v80)} personnes de 80 ans et plus." if j is not None and v80 is not None else f"Population {n(p)} habitants en {YP}{evo}.")
    lg = d.get(('LOG_T1', 'DWELLINGS', YL)); rp = d.get(('LOG_T1', 'DWELLINGS_OCS_DW_MAIN', YL)); rs = d.get(('LOG_T1', 'DWELLINGS_OCS_DW_SEC_DW_OCC', YL)); va = d.get(('LOG_T1', 'DWELLINGS_OCS_DW_VAC', YL)); pr = d.get(('LOG_T10', 'DWELLINGS_OCS_DW_MAIN_TSH_100', YL)); hl = d.get(('LOG_T10', 'DWELLINGS_OCS_DW_MAIN_TSH_221', YL))
    if lg: L.append(f"Logements : {n(lg)}, dont {pct(rs or 0, lg)} de résidences secondaires et {pct(va or 0, lg)} de logements vacants." + (f" Propriétaires : {pct(pr, rp)} des résidences principales. Logements sociaux occupés : {n(hl)}." if pr is not None and rp and hl is not None else ''))
    r = d.get(('REV_T1', 'MED_SL', YR)); pv = d.get(('REV_T1', 'PR_MD60', YR)); ac = d.get(('ACT_T4', 'POP_AGE_Y_GE15_EMPSTA_ENQ_1', YE)); ici = d.get(('ACT_T4', 'POP_WORK_AREA_10', YE)); em = d.get(('EMP_T5', 'NBEMP_AGE_Y_GE15', YE))
    x = []
    if r: x.append(f"Niveau de vie médian : {n(r)} € par an" + (f", taux de pauvreté {n(pv, 1)} %" if pv else ''))
    if ac: x.append(f"{n(ac)} habitants ont un emploi" + (f", dont {pct(ici, ac)} dans la commune" if ici is not None and o == 'COM' else ''))
    if em: x.append(f"{n(em)} emplois sur place")
    if x: L.append('. '.join(x) + '.')
    na, de = d.get(('RFD_G1', 'LVB', YN)), d.get(('RFD_G1', 'DTH', YN))
    if na is not None and de is not None: L.append(f"En {YN} : {n(na)} naissance{'s' if na > 1 else ''}, {n(de)} décès.")
    return L
def equip(o, g):
    d = I.get((o, g), {}); r = []
    for k, s, pl in EQ:
        v = sum(x for (t, m, p), x in d.items() if m == 'FACILITIES_FACILITY_TYPE_' + k and p == YB)
        if v: r.append(f"{n(v)} {pl if v > 1 else s}")
    return r
# --------------------------------------------------------------- écoles
PLM = lambda c: '75056' if (c or '').startswith('751') else '13055' if (c or '').startswith('132') else '69123' if re.match('6938[1-9]$', c or '') else c
EC = collections.defaultdict(list)
for e in J('ecoles.json'):
    if e['etat'] == 'OUVERT' and e['type'] in ('Ecole', 'Collège', 'Lycée', 'EREA'): EC[PLM(e['c'])].append(e)
def ecoles(code):
    R = []
    for e in sorted(EC.get(code, []), key=lambda e: (e['st'] != 'Public', e['type'] != 'Ecole', e['nom'])):
        nom = re.sub(r'\s+', ' ', e['nom']).strip(); t = []
        if e['st'] != 'Public': t.append('privé')
        if e['type'] == 'Ecole':
            t.append('maternelle et élémentaire' if e['mat'] and e['el'] else 'maternelle' if e['mat'] else 'élémentaire')
            if e['resto']: t.append('cantine')
            if e['rpc'] or e['rpd']: t.append('regroupement pédagogique (RPI)')
        R.append((nom, t))
    if len(R) > 12:
        c = collections.Counter(('écoles' if e['type'] == 'Ecole' else 'collèges' if e['type'] == 'Collège' else 'lycées') + (' publics' if e['st'] == 'Public' else ' privés') for e in EC[code])
        if min(c.values()) == 1: c = {(k if v > 1 else k.replace('s ', ' ', 1)[:-1]): v for k, v in c.items()}
        return ', '.join(f"{v} {k.replace('écoles publics', 'écoles publiques').replace('écoles privés', 'écoles privées').replace('école public', 'école publique').replace('école privé', 'école privée').replace('privéee', 'privée')}" for k, v in sorted(c.items()))
    return ' ; '.join(f"{a}{' (' + ', '.join(t) + ')' if t else ''}" for a, t in R)
# --------------------------------------------------------------- finances
F = collections.defaultdict(dict)
for i, a, v, h in q.execute(f"select insee,agregat,m,mh from '{S('ofgl_com.parquet')}' where type='Budget principal' and m is not null").fetchall(): F[i][a] = (v, h)
FG = collections.defaultdict(dict)
for i, a, v, h in q.execute(f"select siren,agregat,m,mh from '{S('ofgl_gfp.parquet')}' where type='Budget principal' and m is not null").fetchall(): FG[i][a] = (v, h)
STR = [(200, 'moins de 200 habitants'), (500, '200 à 499 habitants'), (2000, '500 à 1 999 habitants'), (3500, '2 000 à 3 499 habitants'), (5000, '3 500 à 4 999 habitants'), (10000, '5 000 à 9 999 habitants'), (20000, '10 000 à 19 999 habitants'), (50000, '20 000 à 49 999 habitants'), (100000, '50 000 à 99 999 habitants'), (1e9, '100 000 habitants et plus')]
stra = lambda p: next(l for m, l in STR if p < m)
MOY = collections.defaultdict(lambda: [0, 0])
for i, d in F.items():
    if i in COM and COM[i].get('population'):
        for a, (v, h) in d.items():
            if h: MOY[(stra(COM[i]['population']), a)][0] += v; MOY[(stra(COM[i]['population']), a)][1] += v/h
moy = lambda p, a: (lambda x: x[0]/x[1] if x[1] else None)(MOY[(stra(p), a)])
def finances(d, p, com=True):
    if 'Recettes de fonctionnement' not in d: return []
    g = lambda a: d.get(a, (None, None)); rf, df, eb, de, eq_, pe = (g(a) for a in ('Recettes de fonctionnement', 'Dépenses de fonctionnement', 'Epargne brute', 'Encours de dette', "Dépenses d'équipement", 'Frais de personnel'))
    m = lambda a: (f" (moyenne : {n(moy(p, a))} €)" if com and moy(p, a) is not None else '')
    L = [f"Recettes de fonctionnement {eur(rf[0])}, dépenses {eur(df[0])}" + (f", dont personnel {eur(pe[0])}" if pe[0] else '') + '.']
    if eb[0] is not None and rf[0]: L.append(f"Épargne brute (ce qui reste pour investir et rembourser) : {eur(eb[0])}, soit {n(eb[1])} € par habitant{m('Epargne brute')} et {pct(eb[0], rf[0], 1)} des recettes.")
    if de[0] is not None: L.append(f"Dette : {eur(de[0])}, soit {n(de[1])} € par habitant{m('Encours de dette')}." + (f" Remboursable en {n(de[0]/eb[0], 1)} ans d'épargne." if eb[0] and eb[0] > 0 and de[0] > 0 else '') if de[0] else 'Dette : aucune.')
    if eq_[0] is not None: L.append(f"Équipement en {YC} : {eur(eq_[0])}, soit {n(eq_[1])} € par habitant{m(chr(68)+chr(233)+'penses d'+chr(39)+chr(233)+'quipement')}.")
    return L
DOT = collections.defaultdict(dict)
for i, k, v in q.execute(f"select code_insee,variable,valeur from '{S('dot.parquet')}'").fetchall(): DOT[i][k] = v
FI = collections.defaultdict(dict); CL = {}
for i, d, e, t, tv, mo, to in q.execute(f"select insee_n,dispositif_fiscal,destinataire,taux_net,taux_vote,montagne,touristique from '{S('fisc.parquet')}'").fetchall(): FI[i][(d, e)] = tv if tv is not None else t; CL[i] = (mo, to)
# --------------------------------------------------------------- urbanisme, patrimoine, risques, programmes
RNU = {}
for r in csv.DictReader(open(S('municipality.csv'))):
    if r['is_deleted'] == 'false': RNU[r['insee']] = (r['is_rnu'] == 'true', r['is_coastline'] == 'true')
DOC = {r['idurba']: r for r in csv.DictReader(open(S('doc_urba.csv')))}; DP = {r['partition']: r for r in DOC.values()}; DC = collections.defaultdict(list)
for r in csv.DictReader(open(S('doc_urba_com.csv'))):
    d = DOC.get(r['idurba']) or DP.get(r['partition'])
    if d: DC[r['insee']].append(d)
TY = {'PLU': "plan local d'urbanisme (PLU)", 'PLUi': "plan local d'urbanisme intercommunal (PLUi)", 'PLUI': "plan local d'urbanisme intercommunal (PLUi)", 'CC': 'carte communale', 'POS': "plan d'occupation des sols", 'PSMV': 'plan de sauvegarde et de mise en valeur (PSMV)'}
def urba(code):
    D = sorted({(d['typedoc'], d['datappro']) for d in DC.get(code, []) if d['typedoc'] in TY}, key=lambda x: x[1] or '', reverse=True); r = RNU.get(code, (False, False))
    if D:
        v = []; t0 = set()
        for t, dt in D:
            if TY[t] in t0: continue
            t0.add(TY[t]); v.append(TY[t] + (f", version du {dfr(dt)}" if dfr(dt) else ''))
        t = ' ; '.join(v) + ". Le maire délivre les permis au nom de la commune (article L. 422-1 du code de l'urbanisme)" + ("" if any(x[0] != 'CC' for x in D) else ", sauf carte communale ancienne : à vérifier")
    elif r[0]: t = "aucun document : règlement national d'urbanisme (RNU). Les permis sont délivrés au nom de l'État, par le maire ou le préfet (article L. 422-1 du code de l'urbanisme)"
    else: t = "document non trouvé sur le Géoportail de l'urbanisme : à compléter"
    return t + '.' + (' Commune littorale.' if r[1] else '')
MHC = collections.defaultdict(list)
with open(S('merimee.csv'), encoding='utf-8', errors='replace') as f:
    R = csv.DictReader(f, delimiter='|'); ks = R.fieldnames
    kt = next((k for k in ks if k.lower().startswith('titre_editorial')), None) or next(k for k in ks if 'enomination' in k); ki = next((k for k in ks if k == 'COG_Insee'), None) or next(k for k in ks if k.startswith('COG_Insee'))
    for r in R:
        for c in re.findall(r'\b(\d[\dAB]\d{3})\b', r[ki] or ''): MHC[PLM(c)].append(re.sub(r'\s+', ' ', r[kt] or '').strip())
Z = zipfile.ZipFile(S('gaspar.zip'))
def gz(p):
    nme = next(x for x in Z.namelist() if x.startswith(p)); return csv.DictReader((l for l in io.TextIOWrapper(Z.open(nme), encoding='utf-8', errors='replace') if l.strip()), delimiter=';')
RI = collections.defaultdict(dict)
for r in gz('ddrm'): RI[r['cod_commune']].setdefault(r['num_risque'], r['lib_risque'].strip())
FAM = {'11': ('inondation', {'113': 'crue rapide', '114': 'ruissellement et coulées de boue', '116': 'remontée de nappe', '117': 'submersion marine'}), '12': ('mouvement de terrain', {'121': 'cavités souterraines', '122': 'cavités souterraines', '123': 'chutes de blocs', '124': 'glissement', '126': 'recul du trait de côte', '127': 'tassements du sol'}), '13': ('séisme', {}), '14': ('avalanche', {}), '15': ('volcan', {}), '16': ('feu de forêt', {}), '17': ('tempête et autres phénomènes météo', {'171': 'cyclone'}), '18': ('radon', {}), '21': ('risque industriel', {}), '22': ('nucléaire', {}), '23': ('rupture de barrage', {}), '24': ('transport de matières dangereuses', {}), '25': ('engins de guerre', {})}
def risques(c):
    d = RI.get(c, {}); R = []
    for k, (l, sub) in FAM.items():
        ks = [x for x in d if x == k or (len(x) == 3 and x.startswith(k))]
        if ks: q_ = list(dict.fromkeys(sub[x] for x in sorted(ks) if x in sub)); R.append(l + (f" ({', '.join(q_)})" if q_ else ''))
    if any(x[0] == '3' for x in d if x[:1].isdigit()): R.append('risque minier')
    return R
CN = collections.defaultdict(set); 
for r in gz('catnat'): CN[r['code_commune']].add((r['date_debut'][:10], r['lib_risque_jo'].strip()))
DI = {r['cod_commune']: r['dat_publi_dicrim'][:10] for r in gz('dicrim')}
PP = collections.defaultdict(set)
for k in ('pprn', 'pprt', 'pprm'):
    for r in gz(k):
        e = ' '.join(str(v) for kk, v in r.items() if kk and 'ETAT' in kk.upper()); ap = r.get('LIBELLE ETAT') or e
        if re.search('approuv|prescri|anticip', str(list(r.values())[-6:]), re.I) and not re.search('annul|abrog|caduque|déprescrit', str(list(r.values())[-6:]), re.I): PP[r['CODE INSEE COMMUNE']].add((k.upper(), re.sub(r'\s+', ' ', r['LIBELLE PROCEDURE']).strip()[:60], bool(re.search('approuv|anticip', str(list(r.values())[-6:]), re.I))))
PVD = {r['insee_com'] for r in csv.DictReader(open(S('pvd.csv'), encoding='utf-8-sig'))}; VA = {r['insee_com'] for r in csv.DictReader(open(S('va.csv'), encoding='utf-8-sig'))}
# --------------------------------------------------------------- règles selon la taille (textes vérifiés sur Légifrance)
CONS = [(100, 7), (500, 11), (1500, 15), (2500, 19), (3500, 23), (5000, 27), (10000, 29), (20000, 33), (30000, 35), (40000, 39), (50000, 43), (60000, 45), (80000, 49), (100000, 53), (150000, 55), (200000, 59), (250000, 61), (300000, 65), (1e9, 69)]
IM = [(500, '28,1'), (1000, '44,3'), (3500, '55,7'), (10000, '58,3'), (20000, '67,6'), (50000, '90'), (100000, '110'), (1e9, '145')]; IA = [(500, '10,89'), (1000, '11,77'), (3500, '21,38'), (10000, '23,32'), (20000, '28,6'), (50000, '33'), (100000, '44'), (200001, '66'), (1e9, '72,5')]
sv = lambda T, p: next(v for m, v in T if p < m)
def regles(p, code):
    L = [f"Conseil municipal : {sv(CONS, p)} membres en théorie (CGCT, L. 2121-2 ; la population retenue est celle des dernières élections)."] if code not in ('75056', '69123', '13055') else ["Conseil municipal : règles propres à Paris, Lyon et Marseille."]
    if p < 3500: L += ["Convocation du conseil : 3 jours francs au moins (L. 2121-11), sans note de synthèse obligatoire. Exception : 5 jours francs et note de synthèse si une délibération porte sur une installation classée, par exemple certains élevages ou une carrière (L. 2121-12). Projet de budget envoyé aux élus 12 jours au moins avant la séance (L. 1612-26). Débat d'orientation budgétaire non obligatoire (L. 2312-1).", "Publicité des actes : affichage, papier ou site internet, au choix du conseil. Sans délibération, c'est le site internet (L. 2131-1)."]
    else: L += ["Convocation du conseil : 5 jours francs, avec note de synthèse (L. 2121-12). Débat d'orientation budgétaire obligatoire, dans les 10 semaines avant le vote. Projet de budget envoyé aux élus 12 jours au moins avant la séance (L. 1612-26, L. 2312-1).", "Publicité des actes : sous forme électronique (L. 2131-1)."]
    L.append("Règlement intérieur et espace d'expression des autres listes : " + ("obligatoires (L. 2121-8, L. 2121-27-1)." if p >= 1000 else "non obligatoires sous 1 000 habitants (L. 2121-8, L. 2121-27-1)."))
    if code not in ('75056', '69123', '13055'): L.append(f"Indemnités maximales, en % de l'indice de référence : maire {sv(IM, p)} %, adjoint {sv(IA, p)} % (L. 2123-23, L. 2123-24).")
    if code[:2] in ('57', '67', '68'): L.append("Droit local d'Alsace-Moselle : des règles particulières s'appliquent (conseil, cultes, chasse, associations). Toujours vérifier.")
    if code[:2] == '97': L.append("Outre-mer : vérifier si une règle particulière s'applique.")
    return L
# --------------------------------------------------------------- écriture
def bloc(titre, L): return f"**{titre}**\n" + '\n'.join('- ' + x for x in L if x) + '\n' if any(L) else ''
def fiche_commune(code):
    c = COM[code]; p = c.get('population') or 0; g = GEO.get(code, {}); d = deps[c['departement']]; a = MAIRIE.get(code); cp, ep, syn = competences(code); X = []
    pt = PTOT.get(code); idt = [f"Commune : {c['nom']} – Code INSEE : {code} – SIREN : {c.get('siren', '')} – Code postal : {', '.join(c.get('codesPostaux', [])[:3])}", f"Département : {d['nom']} ({d['code']}) – Région : {regs[d['region']]}" + (f" – Arrondissement : {arrs[c['arrondissement']]}" if c.get('arrondissement') in arrs else ''),
        f"Population légale : {n(p)} habitants (municipale){f', {n(pt)} (totale)' if pt else ''}" + (f" – Superficie : {n(g['surface']/100, 1)} km²" if g.get('surface') else '')]
    if ASSO.get(code): idt.append(f"Commune avec {len(ASSO[code])} commune{'s' if len(ASSO[code]) > 1 else ''} déléguée{'s' if len(ASSO[code]) > 1 else ''} ou associée{'s' if len(ASSO[code]) > 1 else ''} : {', '.join(ASSO[code][:12])}")
    el = I.get(('COM', code), {}).get(('REU', 'VOTERS_NATIONALITY_250_REU_ELECTION_TYPE_MUN', YV))
    if el: idt.append(f"Électeurs inscrits aux municipales de {YV} : {n(el)}")
    if a: idt.append("Mairie : " + ' – '.join(x for x in (adresse(a), fld(a, 'telephone'), courriel(a.get('adresse_courriel'), COM[code]['nom']), fld(a, 'site_internet')) if x)); h = horaires(a); idt += [f"Ouverture : {h}"] if h else []
    X.append('\n'.join('- ' + x for x in idt) + '\n')
    inter = []
    if ep: inter.append(f"Intercommunalité : {G[ep]['nom']} ({NAT[G[ep]['nature']]}, {len(MEM[ep])} communes, {n(sum(COM[m].get('population') or 0 for m in MEM[ep]))} habitants)")
    ds = set(' '.join(cp).split('|')); aut = [lib(s) for s in syn if not any(x.startswith(lib(s) + ' :') for x in cp)]
    if aut: inter.append("Aussi membre de : " + ', '.join(aut[:6]) + ('…' if len(aut) > 6 else ''))
    X.append(bloc("Qui fait quoi (déclaré à l'État, à confirmer dans les statuts)", inter + cp))
    X.append(bloc("Règles liées à la taille", regles(p, code)))
    mh = [m for m in dict.fromkeys(MHC.get(code, [])) if m]; ur = ["Document d'urbanisme : " + urba(code), f"Monuments historiques : {len(mh)}, dont " + ', '.join(mh[:5]) + ". Aux abords, prévoir l'avis de l'architecte des Bâtiments de France." if len(mh) > 6 else "Monuments historiques : " + ', '.join(mh) + ". Aux abords, prévoir l'avis de l'architecte des Bâtiments de France." if mh else "Monuments historiques : aucun dans la commune. Vérifier ceux des communes voisines."]
    X.append(bloc("Urbanisme et patrimoine", ur))
    ri = risques(code); cn = sorted(CN.get(code, ())); pp = sorted(PP.get(code, ()), key=lambda x: x[1]); rr = []
    if ri: rr.append("Risques recensés : " + ', '.join(ri))
    if pp: rr.append("Plans de prévention : " + ', '.join(f"{b_} ({'approuvé' if ok else 'prescrit'})" for _, b_, ok in pp[:4]))
    if any(k in ('PPRN', 'PPRM') for k, _, _ in pp): rr.append("Plan communal de sauvegarde (PCS) : obligatoire, car la commune a un plan de prévention des risques (code de la sécurité intérieure, L. 731-3)")
    elif ri: rr.append("Plan communal de sauvegarde (PCS) : vérifier s'il est obligatoire (code de la sécurité intérieure, L. 731-3)")
    if cn: rr.append(f"Catastrophes naturelles reconnues : {len(cn)} depuis 1982, la dernière commencée le {dfr(cn[-1][0])} ({cn[-1][1].lower()})")
    if ri: rr.append("Document d'information sur les risques (DICRIM) : " + (f"déclaré ({DI[code][:4]})" if code in DI else "aucun déclaré dans la base de l'État"))
    X.append(bloc("Risques", rr))
    X.append(bloc("Habitants", habitants('COM', code)))
    e = ecoles(code); eq_ = equip('COM', code); X.append(bloc("Écoles et services", [f"Établissements scolaires : {e}" if e else "Établissements scolaires : aucun ouvert dans la commune", ("Commerces et santé : " + ', '.join(eq_)) if eq_ else "Commerces et santé : aucun recensé parmi les plus courants"]))
    fi = finances(F.get(code, {}), p)
    if fi: fi[0] = f"Comptes {YC}, budget principal. {fi[0]}"; fi.append(f"Moyennes : communes de {stra(p)}.")
    dt = DOT.get(code, {}); k = lambda x: dt.get(x)
    if k('Montant Dotation DGF') is not None:
        ds = [z for z, v in (('péréquation', 'Commune éligible à la DSR Péréquation'), ('bourg-centre', 'Commune éligible à la DSR Bourg-centre'), ('cible', 'Commune éligible à la DSR Cible')) if k(v)]
        fi.append(f"DGF {YD} : {eur(k('Montant Dotation DGF'))}" + (f". Dotation de solidarité rurale : fractions {', '.join(ds)}" if ds else '') + (f". Voirie communale prise en compte : {n(k('Longueur de voirie en mètres')/1000, 1)} km" if k('Longueur de voirie en mètres') else ''))
    t = FI.get(code, {}); tb, tn, tm = t.get(('TFPB', 'Commune')), t.get(('TFPNB', 'Commune')), t.get(('TEOM', 'Divers / zone taux plein'))
    if tb is not None: fi.append(f"Taux votés par la commune en {YF} : foncier bâti {n(tb, 2)} %" + (f", foncier non bâti {n(tn, 2)} %" if tn is not None else '') + (f". Ordures ménagères (TEOM) : {n(tm, 2)} %" if tm else ''))
    X.append(bloc("Budget et impôts", fi))
    pg = [x for x, ok in (("France ruralités revitalisation (FRR, avantages fiscaux et aides)", k('Commune classée ou bénéficiaire FRR')), ('Petites villes de demain', code in PVD), ("Villages d'avenir", code in VA), ('Zone de montagne', CL.get(code, ('', ''))[0] == 'Oui'), ('Commune touristique (critère DGF)', CL.get(code, ('', ''))[1] == 'Oui')) if ok]
    if pg: X.append(bloc("Programmes et classements", [', '.join(pg)]))
    f_ = fserv(code); I_ = interlocuteurs(code); 
    return X, I_, ([f"- France services : {f_}"] if f_ else [])
def fiche_epci(s):
    g = G[s]; L = MEM[s]; p = sum(COM[m].get('population') or 0 for m in L); sg = re.match(r'(\d{9})', g['siege'] or ''); sc = SIREN.get(sg[1]) if sg else None; sc = sc or (L[0] if L else None); c = COM.get(sc); X = []
    d = deps[c['departement']]; mb = sorted(L, key=lambda m: -(COM[m].get('population') or 0))
    X.append('\n'.join('- ' + x for x in [f"Intercommunalité : {g['nom']} – Nature : {NAT[g['nature']]} – SIREN : {s}", f"Département du siège : {d['nom']} ({d['code']}) – Région : {regs[d['region']]}" + (f" – Arrondissement : {arrs[c['arrondissement']]}" if c.get('arrondissement') in arrs else ''),
        f"Population : {n(p)} habitants (municipale) – {len(L)} communes", "Siège : " + ' – '.join(x for x in (g['adr'], ' '.join(re.findall('..', g['tel'])) if re.fullmatch(r'\d{10}', g['tel']) else g['tel'], courriel(g['mail'], g['nom'] + ' ' + g['adr'] + ' ' + g['site']), g['site']) if x.strip()),
        "Communes membres : " + ', '.join(COM[m]['nom'] for m in mb[:80]) + ('…' if len(mb) > 80 else '')]) + '\n')
    ex = [t for t, idx in THEMES if any(i in g['comp'] for i in idx)]; no = [t for t, _ in THEMES if t not in ex]; ad = collections.OrderedDict()
    for t, idx in THEMES:
        for x in qui(BG.get(s, []), idx)[:3]: ad.setdefault(lib(x), []).append(t)
    X.append(bloc("Compétences (déclarées à l'État, à confirmer dans les statuts)", ["Exercées : " + ', '.join(x[0].lower() + x[1:] for x in ex), "Non déclarées, donc en principe aux communes ou à un syndicat : " + ', '.join(x[0].lower() + x[1:] for x in no) if no else ''] + [f"Adhère à {k_} pour : {', '.join(v).lower()}" for k_, v in list(ad.items())[:8]] + [("Déchets financés par " + ' et '.join(x for x, y in (('la taxe (TEOM)', g['teom']), ('la redevance (REOM)', g['reom'])) if y == 'OUI')) if 'OUI' in (g['teom'], g['reom']) else '']))
    X.append(bloc("Règles de fonctionnement", ["Le conseil communautaire suit les règles du conseil municipal des communes de 3 500 habitants et plus pour la convocation : 5 jours francs et note de synthèse (CGCT, L. 5211-1 et L. 2121-12).", "Règlement intérieur obligatoire (L. 5211-1 et L. 2121-8).", "Avant chaque séance, la convocation et la note de synthèse sont aussi envoyées aux conseillers municipaux des communes membres qui ne siègent pas (L. 5211-40-2)."] + (["Débat d'orientation budgétaire obligatoire, dans les 10 semaines avant le vote, et projet de budget envoyé aux élus 12 jours au moins avant la séance, car une commune membre a au moins 3 500 habitants (L. 5211-36, L. 1612-26)."] if any((COM[c].get('population') or 0) >= 3500 for c in MEM[s]) else []) + ["Actes envoyés à la préfecture par voie électronique et publiés sous forme électronique (L. 5211-3 et L. 2131-1)."] + (["Droit local d'Alsace-Moselle : des règles particulières peuvent s'appliquer."] if d['code'] in ('57', '67', '68') else [])))
    dc = collections.Counter(); rn = 0
    for m in L:
        ts = {d_['typedoc'] for d_ in DC.get(m, []) if d_['typedoc'] in TY}
        for t in ts: dc[TY[t]] += 1
        rn += (not ts and RNU.get(m, (False,))[0])
    X.append(bloc("Urbanisme dans les communes membres", [', '.join(f"{k_} : {v} commune{'s' if v > 1 else ''}" for k_, v in dc.most_common()) + (f", règlement national d'urbanisme : {rn} commune{'s' if rn > 1 else ''}" if rn else '')] if dc or rn else []))
    X.append(bloc("Habitants", habitants('EPCI', s))); e = equip('EPCI', s); X.append(bloc("Commerces et santé sur le territoire", [', '.join(e)] if e else []))
    fi = finances(FG.get(s, {}), p, False)
    if fi: fi[0] = f"Comptes {ANS.get('comptes_intercos', YC)}, budget principal seul (les budgets annexes ne sont pas compris). {fi[0]}"
    X.append(bloc("Budget", fi)); fr = sum(1 for m in L if DOT.get(m, {}).get('Commune classée ou bénéficiaire FRR')); pv = [COM[m]['nom'] for m in L if m in PVD]
    X.append(bloc("Programmes et classements", [f"France ruralités revitalisation (FRR) : {fr} commune{'s' if fr > 1 else ''}" if fr else '', ("Petites villes de demain : " + ', '.join(pv)) if pv else '']))
    return X, interlocuteurs(sc), [], c['departement'], sc
def ecrit(chemin, items):
    B = []; bi = {}; O = {}
    def r(t):
        if t not in bi: bi[t] = len(B); B.append(t)
        return bi[t]
    cnt = collections.Counter(t for _, X, IL, FL in items for t in X + ['\n'.join(IL)])
    for cle, nom, X, IL, FL in [(a[0][0], a[0][1], *a[1:]) for a in items]:
        P = [(r(t) if cnt[t] > 1 and len(t) > 60 else t) for t in X if t]; il = '\n'.join(IL); O[cle] = {'n': nom, 'f': P, 'i': ([r(il)] if cnt[il] > 1 else [il]) + FL}
    os.makedirs(os.path.dirname(chemin), exist_ok=True); json.dump({'date': JOUR, 'blocs': B, 'fiches': O}, open(chemin, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
if __name__ == '__main__':
    P = collections.defaultdict(list); idx = []
    for k in sorted(c for c in COM if COM[c].get('population')): X, IL, FL = fiche_commune(k); P[COM[k]['departement']].append(((k, COM[k]['nom']), X, IL, FL)); idx.append([COM[k]['nom'], k, ' '.join(COM[k].get('codesPostaux') or []), COM[k]['departement']])
    for d, it in P.items(): ecrit(f"{OUT}/communes/{d}.json", it)
    E = collections.defaultdict(list); ie = []
    for s, g in G.items():
        if (g['nature'] in FP or g['nature'] == 'EPT') and (MEM[s] or g['nature'] == 'EPT'):
            if not MEM[s]: continue
            X, IL, FL, d, sc = fiche_epci(s); E[d].append(((s, g['nom']), X, IL, FL)); ie.append([g['nom'], s, d])
    for d, it in E.items(): ecrit(f"{OUT}/intercommunalites/{d}.json", it)
    json.dump({'date': JOUR, 'annees': {'population': YP, 'comptes': YC, 'impots': YF, 'dotations': YD}, 'departements': {k: v['nom'] for k, v in deps.items() if OK(k)}, 'communes': idx, 'intercommunalites': sorted(ie), 'anciennes': sorted([n_, k] for k, L in ASSO.items() for n_ in L if k in COM and COM[k].get('population') and n_ != COM[k]['nom']), 'membres': {e[1]: sorted(m for m in MEM[e[1]] if COM[m].get('population')) for e in ie}, 'complements': sorted(f[:-3] for f in os.listdir(OUT + '/complements') if f.endswith('.md')) if os.path.isdir(OUT + '/complements') else []}, open(f"{OUT}/index.json", 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(len(idx), 'communes,', len(ie), 'intercommunalités')
    print(len(set(RET)), 'adresses électroniques retirées')
    
