# Nos recettes

Application web installable (iPhone et Android) du livre de recettes illustré.
Hébergée par GitHub Pages depuis la branche `main`.

## Ajouter une recette

1. Mettre les pages aquarelle (carrées, ~1254 px, WebP qualité ~80) dans `pages/` : `rN-0.webp`, `rN-1.webp`.
2. Générer la miniature 480×320 (le plat, en haut à droite de la page 1, ratio 3:2) dans `thumbs/rN.webp` :
   `python3 tools/ajouter_recette.py rN "Titre" "Catégorie" "tag · tag · tag" page1.png [page2.png]`
   (le script fait les WebP, la miniature et l'entrée `recipes.json` d'un coup).
3. Commit + push sur `main`. GitHub Pages republie en ~1 minute ; les téléphones voient la recette à la prochaine ouverture.

Règles :
- Ne jamais réutiliser un nom d'image modifiée : `rN-0-v2.webp` (les images sont gardées en cache sur les téléphones).
- Catégories : `Pains, pizzas & pâtes`, `Plats principaux`, `Entrées, soupes & accompagnements`, `Desserts & boissons`.
- `added` (AAAA-MM-JJ) affiche le badge « Nouveau » pendant 21 jours.
