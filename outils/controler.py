#!/usr/bin/env python3
"""Compare les nouvelles fiches aux anciennes et refuse une mise à jour anormale.
Usage : python3 controler.py ANCIEN NOUVEAU [BILAN.md]
Code de sortie 0 : on peut publier. Code 1 : on garde l'ancienne version (raisons affichées)."""
import collections, glob, json, os, re, statistics as st, sys
A, N = sys.argv[1], sys.argv[2]; P = []; W = []
L = {'Mairie : ': 'coordonnées de la mairie', "s'occupe de : ": 'compétences de l’intercommunalité', "Document d'urbanisme : ": "document d'urbanisme", 'Risques recensés : ': 'risques', 'Monuments historiques : ': 'monuments historiques', 'Recettes de fonctionnement': 'comptes', 'Dette : ': 'dette', 'DGF ': 'dotations', 'Taux votés': "taux d'impôts", 'Population ': 'habitants', 'Logements : ': 'logements', 'Niveau de vie': 'revenus', 'Établissements scolaires : ': 'écoles', 'Commerces et santé : ': 'commerces et santé', '- Préfecture : ': 'préfecture', 'Centre de gestion': 'centre de gestion', 'Comptable public : ': 'comptable public', 'Gendarmerie : ': 'gendarmerie', 'France services : ': 'France services', 'Tribunal administratif : ': 'tribunal administratif'}
def lit(D):
    I = json.load(open(D + '/index.json', encoding='utf-8')); F = {}
    for g in ('communes', 'intercommunalites'):
        for f in glob.glob(f'{D}/{g}/*.json'):
            j = json.load(open(f, encoding='utf-8')); t = lambda X: '\n'.join(j['blocs'][x] if isinstance(x, int) else x for x in X)
            for c, x in j['fiches'].items(): F[(g, c)] = t(x['f']) + '\n' + t(x['i'])
    return I, F
IA, FA = lit(A); IN, FN = lit(N); nb = lambda F, g: sum(k[0] == g for k in F); an, nn, ae, ne = nb(FA, 'communes'), nb(FN, 'communes'), nb(FA, 'intercommunalites'), nb(FN, 'intercommunalites')
def faux(c, m):
    if c: P.append(m)
faux(abs(nn - an) > .01 * an, f'le nombre de communes passe de {an} à {nn}'); faux(abs(ne - ae) > .04 * ae, f"le nombre d'intercommunalités passe de {ae} à {ne}")
faux(len(IN['communes']) != nn or len(IN['intercommunalites']) != ne, "la liste et les fiches ne correspondent pas"); m = set(IA['departements']) - {c[3] for c in IN['communes']}; faux(m, f'départements manquants : {sorted(m)}')
part = lambda F, k: 100 * sum(bool(re.search(re.escape(k) + '(?!auc|document non)', t)) for (g, _), t in F.items() if g == 'communes') / max(1, nb(F, 'communes')); T = []
for k, l in L.items():
    a, n = part(FA, k), part(FN, k); T.append((l, a, n)); faux(a - n > 3, f'« {l} » : présent dans {n:.1f} % des fiches au lieu de {a:.1f} %')
def nombre(F, r): 
    V = {}
    for k, t in F.items():
        x = re.search(r, t)
        if x: V[k] = float(re.sub(r'[^\d,−]', '', x[1]).replace(',', '.').replace('−', '-')) * (1e6 if 'M' in x[1] else 1)
    return V
for l, r, s in (('population', r'Population légale : ([\d \u202f\xa0]+) hab', .03), ('dette par habitant', r'Dette : [^,]*(?:,\d+)?[^,]*, soit (−?[\d \u202f\xa0]+) €', .35), ('recettes', r'Recettes de fonctionnement (−?[\d ,\u202f\xa0]+(?:M€|€))', .3)):
    a, n = nombre(FA, r), nombre(FN, r); C = [k for k in a if k in n and a[k] and k[0] == 'communes']; faux(len(C) < 20000, f'« {l} » illisible dans les fiches')
    if C: e = st.median(abs(n[k] - a[k]) / abs(a[k]) for k in C); faux(e > s, f'« {l} » varie de {100*e:.0f} % pour la commune médiane')
ma, mn = st.median(map(len, FA.values())), st.median(map(len, FN.values())); faux(abs(mn - ma) > .15 * ma, f'la longueur médiane passe de {ma:.0f} à {mn:.0f} caractères'); mx = max(map(len, FN.values())); faux(mx > 9500, f'une fiche atteint {mx} caractères')
bad = [k for k, t in FN.items() if re.search(r'(?<![\w-])(?:None|nan|NaN|undefined|null)\b(?! [A-Z])', re.sub(r'https?://\S+|\S+@\S+', '', t))]; faux(len(bad) > 0, f'valeurs vides mal écrites dans {len(bad)} fiches, par exemple {bad[:3]}')
nir = [k for k, t in FN.items() if re.search(r'\b[12] ?\d\d ?(?:0[1-9]|1[0-2]) ?\d\d ?\d{3} ?\d{3} ?\d\d\b|\bFR\d\d(?: ?[0-9A-Z]{4}){5}', re.sub(r'https?://\S+', '', t))]; faux(nir, f'numéro personnel ou RIB possible dans {nir[:3]}')
if os.path.exists(N + '/points.json'): faux(len(json.load(open(N + '/points.json'))) != 2 * len(IN['communes']), 'la carte et la liste des communes ne correspondent pas')
sans = lambda t: re.sub(r'\s+', ' ', t); ch = [k for k in FN if k in FA and sans(FA[k]) != sans(FN[k])]; ap = [k for k in FN if k not in FA]; di = [k for k in FA if k not in FN]; Y = IN.get('annees', {}); j = '/'.join(reversed(IN['date'].split('-')))
nom = lambda K, I: ', '.join(sorted({**{c[1]: c[0] for c in I['communes']}, **{e[1]: e[0] for e in I['intercommunalites']}}.get(k[1], k[1]) for k in K)[:15]) + ('…' if len(K) > 15 else '')
f = lambda x: f'{x:,}'.replace(',', ' '); B = [f'# Bilan de la mise à jour du {j}', '', 'Écrit automatiquement à chaque mise à jour des données. [Comment ça marche ?](../METTRE_A_JOUR.md)', '', f'- **{f(nn)} communes** et **{f(ne)} intercommunalités**', f'- {f(len(ch))} fiches ont changé' + (f", {len(ap)} sont nouvelles ({nom(ap, IN)})" if ap else '') + (f", {len(di)} ont disparu ({nom(di, IA)})" if di else ''), '- Années des données : ' + ', '.join(f'{a} {b}' for a, b in Y.items()).replace('impots', 'impôts'), '', '| Information | Avant | Maintenant |', '|---|---:|---:|'] + [f'| {l} | {a:.1f} % | {n:.1f} % |'.replace('.', ',') for l, a, n in T] + ['', 'Part des fiches de commune où l’information est présente. Une information absente veut dire « pas trouvée », pas « n’existe pas ».', '']
if len(sys.argv) > 3: open(sys.argv[3], 'w', encoding='utf-8').write('\n'.join(B))
print('\n'.join(B))
if P: print('\nMISE À JOUR REFUSÉE\n' + '\n'.join('- ' + p for p in P)); sys.exit(1)
print('Contrôles passés.')
