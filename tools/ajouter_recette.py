#!/usr/bin/env python3
"""Ajoute une recette à l'app : python3 tools/ajouter_recette.py r30 "Titre" "Catégorie" "tags" page1.png [page2.png]
Convertit les pages en WebP (pages/rN-k.webp), crée la miniature thumbs/rN.webp et met à jour recipes.json.
À lancer depuis la racine du dépôt. Option : --thumb x,y,largeur pour choisir la miniature. Nécessite Pillow (pip install pillow)."""
import sys, json, datetime, os
from PIL import Image

def main():
    if len(sys.argv) < 6:
        sys.exit(__doc__)
    global THUMB
    args = sys.argv[1:]
    THUMB = None
    if '--thumb' in args:
        i = args.index('--thumb'); THUMB = tuple(int(v) for v in args[i + 1].split(',')); del args[i:i + 2]
    rid, title, cat, tags, *imgs = args
    data = json.load(open('recipes.json', encoding='utf-8'))
    if cat not in data['categories']:
        sys.exit('Catégorie inconnue. Choix : ' + ' | '.join(data['categories']))
    pages = []
    for k, src in enumerate(imgs):
        im = Image.open(src).convert('RGB')
        if max(im.size) > 1600:
            im.thumbnail((1600, 1600), Image.LANCZOS)
        out = f'pages/{rid}-{k}.webp'
        if os.path.exists(out):
            out = f'pages/{rid}-{k}-{datetime.date.today():%Y%m%d}.webp'
        im.save(out, quality=80)
        pages.append(out)
        if k == 0:
            w, h = im.size
            # par défaut : coin haut-droit (là où est le plat sur les pages aquarelle) ; ajustable avec --thumb x,y,largeur
            x, y, cw = THUMB or (int(w * 0.4), 0, int(w * 0.6))
            th = im.crop((x, y, x + cw, y + int(cw * 2 / 3))).resize((480, 320), Image.LANCZOS)
            th.save(f'thumbs/{rid}.webp', quality=72)
    entry = {"id": rid, "title": title, "category": cat, "tags": tags,
             "thumb": f"thumbs/{rid}.webp", "pages": pages, "added": f"{datetime.date.today():%Y-%m-%d}"}
    data['recipes'] = [r for r in data['recipes'] if r['id'] != rid]
    # insérer à la fin de sa catégorie
    idx = max([i for i, r in enumerate(data['recipes']) if r['category'] == cat], default=len(data['recipes']) - 1) + 1
    data['recipes'].insert(idx, entry)
    json.dump(data, open('recipes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('OK :', rid, title, pages)

main()
