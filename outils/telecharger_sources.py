#!/usr/bin/env python3
"""Télécharge toutes les sources publiques des fiches. Usage : python3 telecharger_sources.py DOSSIER
Il faut le module duckdb et environ 1 Go libre. Un fichier déjà présent n'est pas retéléchargé.
Les années (comptes, impôts, dotations) sont choisies automatiquement : la plus récente qui soit complète."""
import gzip, json, os, subprocess, sys, tarfile, time, urllib.parse, urllib.request, io
import duckdb
D = os.path.abspath(sys.argv[1]); os.makedirs(D + '/geo', exist_ok=True)
OFGL = 'https://data.ofgl.fr/api/explore/v2.1/catalog/datasets/'; ANN = 'https://api-lannuaire.service-public.gouv.fr/api/explore/v2.1/catalog/datasets/'
EDU = 'https://data.education.gouv.fr/api/explore/v2.1/catalog/datasets/'; DG = 'https://www.data.gouv.fr/api/1/datasets/r/'
WFS = 'https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&OUTPUTFORMAT=csv&TYPENAMES=wfs_du:'
UA = {'User-Agent': 'assistant-des-secretaires-de-mairie (github.com/SandrineAnne/Assistant-des-secretaires-de-mairies)'}
q = duckdb.connect(); E = []; Q = lambda s: "'" + s.replace("'", "''") + "'"
def ouvre(u, delai=900):
    r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=delai)
    # certains portails compressent leur réponse sans qu'on le demande
    return gzip.GzipFile(fileobj=r) if (r.headers.get('Content-Encoding') or '').lower() == 'gzip' and not u.endswith(('.gz', '.tgz')) else r
def essais(f, n=4):
    for i in range(n):
        try: return f()
        except Exception as e:
            if i == n - 1: raise
            time.sleep(15 * 3 ** i)
def jsn(u): return essais(lambda: json.load(ouvre(u, 120)))
def prend(nom, u, mini, p=None):
    """mini : taille minimale en Ko, pour repérer une page d'erreur ou un fichier tronqué."""
    c = f'{D}/{nom}'
    if os.path.exists(c): return
    if p: u += ('&' if '?' in u else '?') + urllib.parse.urlencode(p)
    def f():
        with ouvre(u) as r, open(c + '.p', 'wb') as h:
            while True:
                b = r.read(1 << 20)
                if not b: break
                h.write(b)
        t = os.path.getsize(c + '.p')
        if t < mini * 1024: raise ValueError(f'fichier trop petit ({t} octets)')
        os.replace(c + '.p', c)
    d = time.time(); essais(f); print(f'  {nom} : {os.path.getsize(c)/1e6:.1f} Mo en {time.time()-d:.0f} s', flush=True)
def source(titre):
    def g(f):
        print(titre, flush=True)
        try: f()
        except Exception as e: E.append(f'{titre} : {type(e).__name__}, {str(e)[:200]}'); print('  ÉCHEC', E[-1], flush=True)
    return g

@source('Découpage administratif')
def _():
    if not os.path.exists(D + '/package/data/communes.json'):
        u = jsn('https://registry.npmjs.org/@etalab/decoupage-administratif/latest')['dist']['tarball']; b = essais(lambda: ouvre(u).read())
        with tarfile.open(fileobj=io.BytesIO(b)) as t:
            for m in t.getmembers():
                if m.isfile() and m.name.startswith('package/data/') and m.name.endswith('.json') and '..' not in m.name: t.extract(m, D)
    prend('geo/france.json', 'https://geo.api.gouv.fr/communes', 3000, {'fields': 'nom,code,surface,centre,population', 'format': 'json'})
@source('BANATIC (qui fait quoi)')
def _():
    prend('banatic_france.bin', 'https://www.banatic.interieur.gouv.fr/consultation/api/export/pregenere/telecharger/France', 20000)
    if not os.path.exists(D + '/banatic_m.json'): subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'preparer_banatic.py')], cwd=D, check=True)
@source("Annuaire de l'administration")
def _():
    ch = 'id,nom,siret,siren,adresse,telephone,adresse_courriel,site_internet,plage_ouverture,pivot,code_insee_commune,categorie,url_service_public'
    prend('compet.parquet', ANN + 'api-lannuaire-administration-locale-competence-geographique/exports/parquet', 500, {'where': 'code_type_service_local in ("prefecture","sous_pref","cdg","tresorerie","gendarmerie","ddt","caue","ad","ta")'})
    prend('annuaire.json', ANN + 'api-lannuaire-administration/exports/json', 20000, {'select': ch, 'where': 'categorie="SL"'})
    n = ['Préfecture', 'Sous-préfecture', 'Représentation', 'Haut-commissariat', 'Archives', "Conseil d'architecture", 'Direction départementale des territoires', 'Tribunal administratif']
    prend('annuaire2.json', ANN + 'api-lannuaire-administration/exports/json', 300, {'select': ch, 'where': 'categorie!="SL" and (' + ' or '.join(f'startswith(nom,"{x}")' for x in n) + ')'})
def derniere(ds, champ, mini):
    r = jsn(OFGL + ds + '/records?' + urllib.parse.urlencode({'group_by': champ, 'select': 'count(*) as c', 'limit': 50}))['results']
    r = sorted((str(x[champ])[:4], x['c']) for x in r if x[champ]); ref = max(c for _, c in r[-4:]); return [a for a, c in r if c > mini * ref][-1]
@source('Comptes, impôts et dotations (OFGL)')
def _():
    AN = {}; a = ['Recettes de fonctionnement', 'Dépenses de fonctionnement', 'Epargne brute', "Taux d'épargne brute", 'Encours de dette', 'Dotation globale de fonctionnement', "Dépenses d'équipement", 'Frais de personnel', 'Capacité de désendettement']
    for nom, ds, cle in (('ofgl_com', 'donnees_carto_communes', 'insee'), ('ofgl_gfp', 'donnees_carto_gfps', 'siren')):
        ys = sorted((f['name'][2:] for f in jsn(OFGL + ds)['fields'] if f['name'][:2] == 'm_' and f['name'][2:].isdigit()), reverse=True)
        def plein(y): return jsn(OFGL + ds + '/records?' + urllib.parse.urlencode({'select': 'count(*) as c', 'where': f'agregat="Recettes de fonctionnement" and m_{y} is not null and type="Budget principal"', 'limit': 1}))['results'][0]['c']
        nb = {y: plein(y) for y in ys[:2]}; y = next(y for y in ys[:2] if nb[y] > .9 * max(nb.values())); AN['comptes' if cle == 'insee' else 'comptes_intercos'] = y
        w = {'where': 'agregat in (' + ','.join('"' + x + '"' for x in a) + ')'} if cle == 'insee' else {}
        prend(nom + '_brut.parquet', OFGL + ds + '/exports/parquet', 500, {'select': f'{cle},agregat,type,m_{y} as m,m_hab_{y} as mh', **w})
        os.replace(f'{D}/{nom}_brut.parquet', f'{D}/{nom}.parquet')
    y = AN['impots'] = derniere('base-fiscale-simplifiee', 'exer', .9)
    prend('fisc.parquet', OFGL + 'base-fiscale-simplifiee/exports/parquet', 500, {'where': f'exer="{y}"', 'select': 'insee_n,dispositif_fiscal,destinataire,taux_net,taux_vote,rural,montagne,touristique'})
    y = AN['dotations'] = derniere('dotations-communes', 'exercice', .7)
    v = ['Commune classée ou bénéficiaire FRR', 'Montant Dotation DGF', 'Commune éligible à la DSR Péréquation', 'Commune éligible à la DSR Cible', 'Commune éligible à la DSR Bourg-centre', 'Longueur de voirie en mètres']
    prend('dot.parquet', OFGL + 'dotations-communes/exports/parquet', 300, {'where': f"exercice=date'{y}-01-01' and variable in (" + ','.join('"' + x + '"' for x in v) + ')', 'select': 'code_insee,variable,valeur'})
    json.dump(AN, open(D + '/annees.json', 'w')); print('  années :', AN)
@source('Insee, dossier complet')
def _():
    if os.path.exists(D + '/insee.parquet'): return
    prend('dossier.parquet', DG + 'd8cd6491-8284-4434-be53-278929b8099a', 100000)
    M = {'POP_T1': ['POP', 'POP_AGE_Y_LT15', 'POP_AGE_Y65T79', 'POP_AGE_Y_GE80'], 'LOG_T1': ['DWELLINGS', 'DWELLINGS_OCS_DW_MAIN', 'DWELLINGS_OCS_DW_SEC_DW_OCC', 'DWELLINGS_OCS_DW_VAC'], 'LOG_T10': ['DWELLINGS_OCS_DW_MAIN_TSH_100', 'DWELLINGS_OCS_DW_MAIN_TSH_221'], 'REV_T1': ['MED_SL', 'PR_MD60'], 'ACT_T4': ['POP_AGE_Y_GE15_EMPSTA_ENQ_1', 'POP_WORK_AREA_10'], 'EMP_T5': ['NBEMP_AGE_Y_GE15'], 'RFD_G1': ['LVB', 'DTH'], 'REU': ['VOTERS_NATIONALITY_250_REU_ELECTION_TYPE_MUN']}
    w = ' or '.join(f"(ID_TAB={Q(t)} and TAB_MEASURE in ({','.join(map(Q, m))}))" for t, m in M.items())
    q.execute(f"copy (select distinct GEO_OBJECT o, GEO g, ID_TAB t, TAB_MEASURE m, TIME_PERIOD p, OBS_VALUE v from '{D}/dossier.parquet' where GEO_OBJECT in ('COM','EPCI') and OBS_VALUE is not null and ({w} or (ID_TAB in ('EQUIP_T1','EQUIP_T2','EQUIP_T3') and TAB_MEASURE like 'FACILITIES_FACILITY_TYPE_%'))) to '{D}/insee.parquet' (format parquet)")
    n = q.execute(f"select count(*) from '{D}/insee.parquet'").fetchone()[0]; print('  lignes retenues :', n)
    if n < 500000: os.remove(D + '/insee.parquet'); raise ValueError(f'structure du fichier Insee changée ? ({n} lignes)')
    os.remove(D + '/dossier.parquet')
@source("Géoportail de l'urbanisme")
def _():
    for c, k in (('doc_urba', 1500), ('doc_urba_com', 1500), ('municipality', 1000)):
        if os.path.exists(f'{D}/{c}.csv'): continue
        t = essais(lambda: ouvre(WFS + c + '&RESULTTYPE=hits').read().decode()); n = int(t.split('numberMatched="')[1].split('"')[0]); i = 0; T = []
        while i < n:
            x = essais(lambda: ouvre(WFS + c + f'&COUNT=5000&STARTINDEX={i}&SORTBY=' + ('insee' if c != 'doc_urba' else 'partition')).read().decode('utf-8')).split('\n', 1); T.append(x[1] if T else '\n'.join(x)); i += 5000
        s = ''.join(t if t.endswith('\n') else t + '\n' for t in T)
        if len(s) < k * 1024: raise ValueError(f'{c} : {len(s)} octets')
        open(f'{D}/{c}.csv', 'w', encoding='utf-8').write(s); print(f'  {c} : {n} lignes')
@source('Risques (GASPAR)')
def _(): prend('gaspar.zip', 'https://files.georisques.fr/GASPAR/gaspar.zip', 2000)
@source('Monuments historiques')
def _(): prend('merimee.csv', DG + '3a52af4a-f9da-4dcc-8110-b07774dfb3bc', 30000)
@source('Écoles, collèges et lycées')
def _(): prend('ecoles.json', EDU + 'fr-en-annuaire-education/exports/json', 3000, {'select': 'identifiant_de_l_etablissement as uai,nom_etablissement as nom,type_etablissement as type,statut_public_prive as st,code_commune as c,ecole_maternelle as mat,ecole_elementaire as el,restauration as resto,etat,rpi_concentre as rpc,rpi_disperse as rpd'})
@source('France services et programmes')
def _():
    for n, r, k in (('fs', '31576dff-fd61-4de9-819f-32c2f880b142', 300), ('pvd', '1fa831ec-d912-4277-8b95-a8b998bf951e', 30), ('va', 'fbef04bb-3df9-4d6d-a23f-0a0034f6a3f8', 30)): prend(n + '.csv', DG + r, k)
if E: print('\nSOURCES EN ÉCHEC\n' + '\n'.join('- ' + e for e in E)); open(D + '/echecs.txt', 'w').write('\n'.join('- ' + e for e in E)); sys.exit(1)
print('Toutes les sources sont là.')
