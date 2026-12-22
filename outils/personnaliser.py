#!/usr/bin/env python3
"""Fabrique les instructions personnalisées des communes et intercommunalités d'un territoire.

Exemples
  python3 personnaliser.py --chercher "Boiscommun"
  python3 personnaliser.py --departement 45
  python3 personnaliser.py --interco 244500427
  python3 personnaliser.py --communes 45035,45082 --complement mes-services.md --infos infos.csv

--complement : fichier texte ajouté aux interlocuteurs (vos services, l'association des maires…)
--infos      : tableau CSV (séparateur ;) avec une colonne code_insee et, au choix : permis, actes, publicite,
               panneaupocket, dpd, cimetiere, corrections. Informations publiques seulement, jamais de nom de personne.
Python 3.8 ou plus, sans rien installer. Les données sont lues dans le dépôt, ou téléchargées depuis GitHub."""
import argparse, csv, json, os, re, sys, unicodedata, urllib.request, zipfile
URL = 'https://raw.githubusercontent.com/SandrineAnne/Assistant-des-secretaires-de-mairies/main/'
ICI = os.path.dirname(os.path.abspath(__file__))
def racine():
    d = ICI
    for _ in range(5):
        if os.path.exists(os.path.join(d, 'donnees', 'index.json')): return d
        d = os.path.dirname(d)
RAC = racine(); _c = {}
def lire(chemin, facultatif=False):
    if chemin in _c: return _c[chemin]
    p = os.path.join(RAC or '', chemin)
    try:
        t = open(p, encoding='utf-8').read() if RAC else urllib.request.urlopen(URL + chemin, timeout=120).read().decode('utf-8')
    except Exception as e:
        if facultatif: return ''
        sys.exit(f"Impossible de lire {chemin} : {e}\nTéléchargez le dépôt GitHub en entier et relancez le script depuis le dossier outils.")
    _c[chemin] = t; return t
def simple(t): return re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFKD', t.replace('œ', 'oe').replace('Œ', 'oe')).encode('ascii', 'ignore').decode().lower()).strip()
def fiche(genre, dep, code):
    k = f'{genre}/{dep}'
    if k not in _c: _c[k] = json.loads(lire(f'donnees/{genre}/{dep}.json'))
    j = _c[k]; f = j['fiches'][code]; g = lambda P: '\n'.join(j['blocs'][x] if isinstance(x, int) else x for x in P).strip()
    return f['n'], g(f['f']), g(f['i']), j['date']
CHAMPS = {'permis': 'Qui étudie les demandes de permis : [ ]', 'actes': '@ctes : [OUI / NON]', 'publicite': '[AFFICHAGE / PAPIER / SITE INTERNET / PAS DE DÉLIBÉRATION]', 'panneaupocket': 'PanneauPocket : [OUI / NON]', 'dpd': 'Délégué à la protection des données : [ORGANISME]', 'cimetiere': 'Règlement du cimetière : [DATE / AUCUN]', 'corrections': 'Corrections à la fiche : [ ]'}
def remplir(genre, dep, code, complement='', infos=None):
    com = genre == 'communes'; t = lire('Instructions_commune_V3.md' if com else 'Instructions_intercommunalite_V3.md'); n, f, i, date = fiche(genre, dep, code)
    jour = '/'.join(reversed(date.split('-')))
    entete = f"Fiche établie le {jour} avec les données publiques de l'État. À relire une fois : des erreurs sont possibles."
    t, a = re.subn(r'\[FICHE NON REMPLIE[^\]]*\]', lambda _: entete + '\n' + f, t); c = lire(f'donnees/complements/{dep}.md', True).strip() if dep in json.loads(lire('donnees/index.json')).get('complements', []) else ''; c = '\n'.join(x for x in (c, complement.strip()) if x)
    t, b = re.subn(r'\[INTERLOCUTEURS NON REMPLIS[^\]]*\]', lambda _: i + ('\n' + c if c else ''), t)
    assert a == b == 1, 'Le fichier d\'instructions a été modifié : repères introuvables.'
    for k, v in (infos or {}).items():
        m = CHAMPS.get((k or '').strip().lower()); v = re.sub(r'[\[\]\r\n]+', ' ', v or '').strip()
        if m and v and m in t: t = t.replace(m, re.sub(r'\[[^\]]*\]', lambda _: v, m), 1)
    return n, t
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q = p.add_argument
    q('--chercher'); q('--departement'); q('--interco', help='SIREN'); q('--communes', help='codes Insee séparés par des virgules, ou fichier texte'); q('--complement'); q('--infos'); q('--sortie', default='instructions-personnalisees'); q('--sans-interco', action='store_true'); q('--population-max', type=int); a = p.parse_args()
    I = json.loads(lire('donnees/index.json')); D = {c[1]: c for c in I['communes']}; E = {e[1]: e for e in I['intercommunalites']}
    if a.chercher:
        s = simple(a.chercher); R = [('commune', *c) for c in I['communes'] if s in simple(c[0]) or s in c[2].split()] + [('commune', f'{x[0]}, aujourd\'hui {D[x[1]][0]}', *D[x[1]][1:]) for x in I['anciennes'] if s in simple(x[0])] + [('interco', *e) for e in I['intercommunalites'] if s in simple(e[0])]
        R.sort(key=lambda x: (simple(x[1]) != s, len(x[1])))
        for x in R[:30]: print(f"{x[0]} : {x[1]} ({I['departements'].get(x[-1], x[-1])}) – code {x[2]}")
        return print(f'{len(R)} résultat(s)')
    codes, epcis = [], []
    if a.departement: d = a.departement.upper().zfill(2); codes = [c for c, x in D.items() if x[3] == d]; epcis = [s for s, x in E.items() if x[2] == d]; codes or sys.exit('Département inconnu.')
    if a.interco:
        s = re.sub(r'\D', '', a.interco); s in E or sys.exit('SIREN inconnu. Essayez --chercher.'); epcis.append(s); codes += I['membres'][s]
    if a.communes:
        L = a.communes
        if os.path.exists(L):
            L = open(L, encoding='utf-8-sig').read(); h = L.split('\n')[0]; sep = ';' if ';' in h else ','; k = next((i for i, x in enumerate(h.split(sep)) if 'insee' in x.lower()), None)
            if k is not None: L = '\n'.join((x.split(sep) + [''] * k)[k] for x in L.split('\n')[1:])
        L = [x.upper().zfill(5) for x in re.findall(r'\b[0-9][0-9AaBb]?[0-9]{2,3}\b', L)]; codes += L
        inc = [c for c in L if c not in D]; inc and print('Codes inconnus, ignorés :', ', '.join(inc))
    codes = [c for c in dict.fromkeys(codes) if c in D]; epcis = [] if a.sans_interco else list(dict.fromkeys(epcis)); (codes or epcis) or p.error('Indiquez un territoire : --departement, --interco ou --communes.')
    comp = open(a.complement, encoding='utf-8-sig').read() if a.complement else ''; inf = {}
    if a.infos:
        t = open(a.infos, encoding='utf-8-sig').read()
        for r in csv.DictReader(t.splitlines(), delimiter=';' if ';' in t.split('\n')[0] else ','):
            r = {(k or '').strip().lower(): v for k, v in r.items()}; inf[(r.get('code_insee') or '').strip().upper().zfill(5)] = r
    if re.search(r'\b[12]\s?\d{2}\s?\d{2}\s?\d{2}\s?\d{3}\s?\d{3}\b|\bFR\d{2}[ 0-9A-Z]{20,}', comp + json.dumps(inf)): sys.exit('Un numéro de sécurité sociale ou un RIB semble présent dans vos fichiers. Retirez-le avant de continuer.')
    os.makedirs(a.sortie, exist_ok=True); S = [('type', 'nom', 'code', 'departement', 'fichier', 'caracteres')]
    for genre, L, T in (('communes', codes, D), ('intercommunalites', epcis, E)):
        for c in L:
            dep = T[c][-1]
            if a.population_max and genre == 'communes':
                m = re.search(r'Population légale : ([\d  \xa0\u202f]+) hab', fiche(genre, dep, c)[1])
                if m and int(re.sub(r'\D', '', m[1])) > a.population_max: continue
            n, t = remplir(genre, dep, c, comp, inf.get(c)); d = os.path.join(a.sortie, genre); os.makedirs(d, exist_ok=True); f = f"{simple(n).replace(' ', '-')}-{c}.md"
            open(os.path.join(d, f), 'w', encoding='utf-8').write(t); S.append((genre, n, c, dep, f'{genre}/{f}', len(t)))
    with open(os.path.join(a.sortie, 'liste.csv'), 'w', encoding='utf-8-sig', newline='') as h: csv.writer(h, delimiter=';').writerows(S)
    z = a.sortie.rstrip('/') + '.zip'
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as Z:
        for x in [r[4] for r in S[1:]] + ['liste.csv']: Z.write(os.path.join(a.sortie, x), x)
    print(f"{sum(r[0]=='communes' for r in S)} commune(s) et {sum(r[0]=='intercommunalites' for r in S)} intercommunalité(s). Le plus long texte fait {max(r[5] for r in S[1:])} caractères.\nDossier : {a.sortie}\nArchive : {z}")
if __name__ == '__main__': main()
