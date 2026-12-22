#!/usr/bin/env python3
"""Découpe la façade d'une vraie mairie sur une photo, pour la rue de mairies de l'accueil.

  python3 facade.py photo.jpg --contour "14,81 14,46 27,25 48,14 67,24 86,45 86,81" --porte 23 --sortie mairie.webp

--contour : le tour du bâtiment, en % de la largeur et de la hauteur. Commencer en bas à gauche, monter,
            suivre le toit, finir en bas à droite. 8 à 25 points. Les murs et le sol restent des droites.
--porte   : hauteur de la porte d'entrée, en % de la hauteur de la photo. Elle donne l'échelle.

Choisir une photo prise de face, sans arbre ni voiture devant, sans affiche électorale ni personne reconnaissable,
et dont la licence permet la modification (Wikimedia Commons, ou votre photo). Noter l'auteur et la licence.
Installer d'abord : pip install opencv-python-headless numpy"""
import argparse, sys
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q = p.add_argument
    q('photo'); q('--contour', required=True); q('--porte', type=float, required=True); q('--sortie', default='mairie.webp'); a = p.parse_args()
    try: import cv2, numpy as np
    except ImportError: sys.exit('Il manque OpenCV : pip install opencv-python-headless numpy')
    im = cv2.imread(a.photo)
    if im is None: sys.exit('Photo illisible.')
    if im.shape[1] > 2600: im = cv2.resize(im, None, fx=2600 / im.shape[1], fy=2600 / im.shape[1], interpolation=cv2.INTER_AREA)
    h, w = im.shape[:2]
    try: P = np.array([[float(v) for v in x.split(',')] for x in a.contour.split()]) * [w / 100, h / 100]
    except ValueError: sys.exit('Contour illisible : écrire « x,y x,y x,y », en pourcentages.')
    if len(P) < 5: sys.exit('Il faut au moins 5 points.')
    tour = np.zeros((h, w), np.uint8); cv2.fillPoly(tour, [P.round().astype(int)], 255); r = max(3, int(w * .0065)); k = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * n + 1, 2 * n + 1))
    # près du contour, l'image décide ; ailleurs, le contour
    sur, pos = cv2.erode(tour, k(r)), cv2.dilate(tour, k(r)); M = np.where(sur > 0, 1, np.where(pos > 0, np.where(tour > 0, 3, 2), 0)).astype(np.uint8); s = min(1, 1200 / w)
    m = cv2.resize(M, None, fx=s, fy=s, interpolation=cv2.INTER_NEAREST); cv2.grabCut(cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA), m, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    al = cv2.resize(((m == 1) | (m == 3)).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR); al = np.clip((cv2.GaussianBlur(al, (0, 0), 1.6) - .5) * 2.2 + .35, 0, 1)
    _, lab, st, _ = cv2.connectedComponentsWithStats((al > .5).astype(np.uint8)); al *= (lab == 1 + st[1:, 4].argmax()) | (al < .5)
    e = int(max(P[1][1], P[-2][1]) + h * .02); al = cv2.erode(al, k(1)); al[e:] = cv2.GaussianBlur(tour, (0, 0), .8)[e:] / 255; bas = int(min(P[0][1], P[-1][1])); al[bas:] = 0; al = cv2.GaussianBlur(al, (0, 0), .7)
    # le bord reprend la couleur de l'intérieur : pas de liseré de ciel
    f = im.astype(np.float32); c = (cv2.erode(al, k(5)) > .98).astype(np.float32); n, d = cv2.GaussianBlur(f * c[..., None], (0, 0), 5), cv2.GaussianBlur(c, (0, 0), 5)[..., None]; bord = (c < .5) & (d[..., 0] > .02); f = np.where(bord[..., None], .35 * f + .65 * n / np.maximum(d, .02), f)
    x0, x1 = np.where(al.max(0) > .1)[0][[0, -1]]; y0 = np.where(al.max(1) > .1)[0][0]; o = np.dstack([f, al * 255]).clip(0, 255).astype(np.uint8)[y0:bas, x0:x1 + 1]; lg = o.shape[1] / (a.porte / 100 * h)
    z = min(1, 900 / o.shape[1]); o = cv2.resize(o, None, fx=z, fy=z, interpolation=cv2.INTER_AREA) if z < 1 else o; cv2.imwrite(a.sortie, o, [cv2.IMWRITE_WEBP_QUALITY, 86])
    print(f'{a.sortie} : {o.shape[1]} × {o.shape[0]} pixels.\nÀ écrire dans vos réglages : {{"image": "{a.sortie}", "largeur": {lg:.2f}, "nom": "", "credit": "Auteur, licence, lien"}}\nRegardez l\'image avant de la publier : un arbre, un fil ou un bord de ciel demandent souvent un point de plus.')
if __name__ == '__main__': main()
