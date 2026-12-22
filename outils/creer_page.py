#!/usr/bin/env python3
"""Fabrique la page de l'assistant au nom d'une structure, pour les communes de son territoire.

Exemples
  python3 creer_page.py --modele                       écrit un fichier de réglages à remplir (reglages.json)
  python3 creer_page.py reglages.json --sortie ma-page  fabrique le dossier à mettre en ligne

Le dossier contient tout : pages, images, lettres, réglages, mode d'emploi, liens directs de chaque commune.
Aucun compte, aucune base de données, aucun programme à installer sur le serveur : ce sont de simples fichiers.
Python 3.8 ou plus, sans rien installer. Les fichiers sont lus dans le dépôt, ou téléchargés depuis GitHub."""
import argparse, csv, json, os, re, shutil, sys, urllib.request, zipfile
URL = 'https://raw.githubusercontent.com/SandrineAnne/Assistant-des-secretaires-de-mairies/main/'
COMMUN = 'https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/'
COULEURS = ('ocre', 'vert', 'brique', 'ardoise', 'bleu', 'bordeaux')
MODELE = {"structure": "Nom de votre structure", "territoire": "Le Finistère", "departements": ["29"], "intercommunalites": [], "communes": [],
          "services": ["Notre structure (informatique et signature électronique, gratuit pour les adhérents) : 01 23 45 67 89, aide@exemple.fr", "Association des maires (conseil juridique) : 01 23 45 67 80, contact@exemple.fr"],
          "aide": "Une question sur l'installation ? Écrivez-nous ou appelez-nous le matin.", "couleur": "vert", "logo": "", "mairies": [], "page": "", "source": "commun"}
def racine():
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(4):
        if os.path.exists(os.path.join(d, 'territoire.js')) and os.path.exists(os.path.join(d, 'donnees', 'index.json')): return d
        d = os.path.dirname(d)
RAC = racine()
def lire(f, facultatif=False):
    try:
        if RAC: return open(os.path.join(RAC, f), 'rb').read()
        return urllib.request.urlopen(URL + f, timeout=120).read()
    except Exception as e:
        if facultatif: return None
        sys.exit(f"Impossible de lire {f} : {e}\nTéléchargez le dépôt GitHub en entier, puis relancez outils/creer_page.py depuis ce dossier.")
def stop(m): sys.exit('À corriger dans vos réglages : ' + m)
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('reglages', nargs='?'); p.add_argument('--modele', action='store_true'); p.add_argument('--sortie', default='page-assistant'); a = p.parse_args()
    if a.modele:
        if os.path.exists('reglages.json'): sys.exit('reglages.json existe déjà : je ne l\'écrase pas.')
        json.dump(MODELE, open('reglages.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2); return print('reglages.json est prêt à remplir.')
    if not a.reglages: p.error('Indiquez votre fichier de réglages, ou --modele pour en créer un.')
    try: R = {**{k: type(v)() for k, v in MODELE.items()}, **json.load(open(a.reglages, encoding='utf-8-sig'))}
    except json.JSONDecodeError as e: stop(f'le fichier n\'est pas lisible, ligne {e.lineno} (une virgule ou un guillemet manque ?).')
    ici = os.path.dirname(os.path.abspath(a.reglages)); W = []
    # --- vérifier ---
    inconnus = set(R) - set(MODELE); inconnus and stop(f'réglage inconnu : {", ".join(sorted(inconnus))}.')
    R['structure'].strip() and R['structure'] != MODELE['structure'] or stop('écrivez le nom de votre structure.')
    R['couleur'] = R['couleur'] or 'ocre'; R['couleur'] in COULEURS or stop(f'couleur au choix : {", ".join(COULEURS)}.')
    R['source'] = R['source'] or 'commun'; R['source'] in ('commun', 'ici') or stop('source vaut "commun" (données toujours à jour) ou "ici" (données copiées chez vous).')
    if R['page']:
        re.match(r'https://[^\s#?]+$', R['page']) or stop('page doit être une adresse qui commence par https://')
        if not R['page'].endswith('/'): R['page'] += '/'
    for k in ('departements', 'intercommunalites', 'communes', 'services'): isinstance(R[k], list) or stop(f'{k} doit être une liste entre crochets.')
    I = json.loads(lire('donnees/index.json')); D = {c[1]: c for c in I['communes']}; E = {e[1]: e for e in I['intercommunalites']}
    dep = [str(x).upper().zfill(2) for x in R['departements']]; epci = [re.sub(r'\D', '', str(x)) for x in R['intercommunalites']]; com = [str(x).upper().zfill(5) for x in R['communes']]
    for x in dep: x in I['departements'] or stop(f'département inconnu : {x}.')
    for x in epci: x in E or stop(f'intercommunalité inconnue : {x}. Il faut le numéro SIREN (personnaliser.py --chercher "nom").')
    for x in com: x in D or stop(f'commune inconnue : {x}. Il faut le code Insee, pas le code postal (personnaliser.py --chercher "nom").')
    dep or epci or com or stop('indiquez un territoire : departements, intercommunalites ou communes.')
    R.update(departements=dep, intercommunalites=epci, communes=com); T = '\n'.join(map(str, R['services'])) + '\n' + R['aide']
    if re.search(r'\b[12]\s?\d{2}\s?\d{2}\s?\d{2}\s?\d{3}\s?\d{3}\b|\bFR\d{2}[ 0-9A-Z]{20,}', T): stop('un numéro de sécurité sociale ou un RIB semble présent. Retirez-le.')
    for m in re.findall(r'\b0[67](?:[ .]?\d\d){4}\b', T): W.append(f'{m} ressemble à un numéro de portable : est-ce bien celui d\'un service, et non d\'une personne ?')
    for m in re.findall(r'\b[a-zà-ÿ-]{2,}\.[a-zà-ÿ-]{2,}@[\w.-]+', T, re.I): W.append(f'{m} ressemble à l\'adresse d\'une personne : préférez une adresse de service.')
    if re.search(r'exemple\.fr|01 23 45 67 8', T): stop('remplacez les contacts d\'exemple par les vôtres.')
    # --- périmètre ---
    S = set(com) | {c for s in epci for c in I['membres'].get(s, [])}; rang = [i for i, c in enumerate(I['communes']) if c[3] in dep or c[1] in S]
    C = [I['communes'][i] for i in rang]; K = {c[1] for c in C}; EP = [e for e in I['intercommunalites'] if e[2] in dep or e[1] in epci]
    # --- copier ---
    O = a.sortie.rstrip('/'); 
    if os.path.exists(O):
        os.path.exists(os.path.join(O, 'territoire.json')) or not os.listdir(O) or sys.exit(f'Le dossier {O} existe déjà et contient autre chose. Choisissez un autre nom avec --sortie.')
        shutil.rmtree(O)
    def ecrire(f, b):
        d = os.path.join(O, f); os.makedirs(os.path.dirname(d) or '.', exist_ok=True); open(d, 'wb').write(b if isinstance(b, bytes) else b.encode('utf-8'))
    A, B = lire('index.html').decode(), lire('decouvrir.html').decode(); css = lire('style.css').decode()
    F = set(re.findall(r'(?:images|video|exemples)/[\w/.-]+\.(?:webp|png|jpg|pdf)', A + B)) | set(re.findall(r'polices/[\w-]+\.woff2', A + B + css)); F -= {'images/mairies/partage-reseaux.png', 'images/mairies/8-un-territoire.webp'}
    F |= {f'images/etapes/{x}.png' for x in re.findall(r"img\('([\w-]+)'", A)}; X = [m for m in re.findall(r"\['[^']+','(\d\d-[\w-]+)','(docx|pdf)','(\d\d)'", B)]
    for f, ext, v in X: F |= {f'exemples/{f}.{ext}', f'exemples/{f}.png', f'exemples/vignettes/{v}.png'}
    F = {f for f in F if not f.startswith('images/mairies/detourees/')}
    img = r'<meta property="og:image"[^>]*>'; A = re.sub(img, '', A); A = A.replace('pour toutes les mairies de France', 'pour les mairies du territoire')
    ecrire('index.html', A); ecrire('decouvrir.html', re.sub(r'<img [^>]*src="images/mairies/(?:detourees/|8-un)[^>]*>', '', B)); ecrire('style.css', css); ecrire('territoire.js', lire('territoire.js')); ecrire('.nojekyll', '')
    for f in sorted(F): ecrire(f, lire(f))
    def joint(f, quoi):
        s = os.path.join(ici, f); os.path.isfile(s) or stop(f'{quoi} introuvable : {f}.'); n = 'images/' + re.sub(r'[^\w.-]+', '-', os.path.basename(s)).lower(); ecrire(n, open(s, 'rb').read()); return n
    if R['logo']: R['logo'] = joint(R['logo'], 'logo')
    R['mairies'] = [{**m, 'image': joint(m['image'], 'photo de mairie')} for m in R['mairies']]
    if any(not m.get('credit') for m in R['mairies']): W.append('Ajoutez "credit" à chaque photo de mairie : auteur et licence sont obligatoires pour la plupart des photos libres.')
    if R['source'] == 'ici':
        for f in ('Instructions_commune_V3.md', 'Instructions_intercommunalite_V3.md'): ecrire(f, lire(f))
        J = {**I, 'communes': C, 'intercommunalites': EP, 'anciennes': [x for x in I['anciennes'] if x[1] in K], 'membres': {s: v for s, v in I['membres'].items() if s in {e[1] for e in EP}}}; j = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
        ecrire('donnees/index.json', j(J)); P = json.loads(lire('donnees/points.json')); ecrire('donnees/points.json', j([v for i in rang for v in P[2 * i:2 * i + 2]]))
        for g, L in (('communes', C), ('intercommunalites', EP)):
            for d in sorted({c[-1] for c in L}):
                o = json.loads(lire(f'donnees/{g}/{d}.json')); o['fiches'] = {c[1]: o['fiches'][c[1]] for c in L if c[-1] == d}; u = {x for f in o['fiches'].values() for k in 'fi' for x in f[k] if isinstance(x, int)}; o['blocs'] = [b if i in u else '' for i, b in enumerate(o['blocs'])]; ecrire(f'donnees/{g}/{d}.json', j(o))
        for d in {c[-1] for c in C + EP} & set(I['complements']): ecrire(f'donnees/complements/{d}.md', lire(f'donnees/complements/{d}.md'))
    ecrire('territoire.json', json.dumps(R, ensure_ascii=False, indent=2))
    if R['page']:
        with open(os.path.join(O, 'liens-des-communes.csv'), 'w', encoding='utf-8-sig', newline='') as h: csv.writer(h, delimiter=';').writerows([('type', 'nom', 'code', 'lien')] + [('commune', c[0], c[1], R['page'] + '#' + c[1]) for c in C] + [('intercommunalité', e[0], e[1], R['page'] + '#' + e[1]) for e in EP])
    jour = '/'.join(reversed(I['date'].split('-'))); cr = '\n'.join(f"- {m.get('nom', m['image'])} : {m.get('credit', 'À COMPLÉTER')}" for m in R['mairies'])
    ecrire('LISEZ-MOI.md', f"""# La page de l'assistant, par {R['structure']}

{len(C)} communes et {len(EP)} intercommunalités. Fiches du {jour}.

## 1. La voir sur votre ordinateur
Un double-clic ne suffit pas : le navigateur bloque la lecture des fiches. Ouvrez un terminal dans ce dossier, écrivez `python3 -m http.server 8000`, puis ouvrez http://localhost:8000

## 2. La mettre en ligne
Ce sont de simples fichiers. Copiez tout le dossier, au choix :
- **sur votre site** : dans un dossier de votre serveur web, en https ;
- **sur GitHub, gratuitement** : créez un dépôt public, déposez les fichiers, puis Settings > Pages > branche main.

{"Les adresses directes de chaque commune sont dans `liens-des-communes.csv`." if R['page'] else "Une fois l'adresse connue, écrivez-la dans la ligne `page` de vos réglages et relancez l'outil : il créera la liste des liens directs de chaque commune."}

## 3. Changer un texte, un contact, une couleur
Tout est dans `territoire.json`. Modifiez, enregistrez, rechargez la page.

## 4. Rester à jour
{"Rien à faire : les fiches et le mode d'emploi sont lus sur la page du commun, refaite chaque mois. Si elle disparaît, la vôtre ne marche plus : passez alors `source` à `ici` et relancez l'outil." if R['source'] == 'commun' else "Les fiches sont copiées ici, à la date ci-dessus. Relancez l'outil deux fois par an. La vidéo reste lue sur la page du commun."}

## 5. Avant d'ouvrir à tous
Essayez avec trois mairies : {COMMUN.replace('sandrineanne.github.io', 'github.com/SandrineAnne')[:-1]}/blob/main/ESSAYER.md

## Source à citer
Conseil départemental du Loiret, « L'assistant des secrétaires de mairie », version du 22 décembre 2026, Licence Ouverte 2.0. {COMMUN}
Lettres : Bodoni Moda et Hanken Grotesk, licence SIL Open Font.
{('Photos des mairies :' + chr(10) + cr) if cr else ''}
""")
    n = sum(len(f) for _, _, f in os.walk(O)); o = sum(os.path.getsize(os.path.join(r, x)) for r, _, f in os.walk(O) for x in f)
    with zipfile.ZipFile(O + '.zip', 'w', zipfile.ZIP_DEFLATED) as Z:
        for r, _, f in os.walk(O):
            for x in f: q = os.path.join(r, x); Z.write(q, os.path.relpath(q, os.path.dirname(os.path.abspath(O)) if os.path.isabs(O) else '.'))
    print(f"{len(C)} commune(s) et {len(EP)} intercommunalité(s).\nDossier : {O} ({n} fichiers, {o / 1e6:.1f} Mo)\nArchive : {O}.zip")
    if not R['services']: W.append('Aucun service indiqué : la page et l\'assistant ne citeront pas votre structure parmi les interlocuteurs.')
    if not R['mairies']: W.append('Aucune photo de mairie : l\'accueil montre la carte de vos communes. Pour des façades, voir outils/facade.py.')
    for w in W: print('À regarder :', w)
if __name__ == '__main__': main()
