# GridDrake

Bot Python pour le puzzle multijoueur **The Great Escape** (CodinGame) sur un plateau 9x9, conçu avec une séparation claire entre la modélisation du plateau, la recherche de chemin (BFS) et la prise de décision (heuristique + Minimax).

## Objectif du jeu

Sur une grille de **9x9** cases, chaque joueur part d'un bord et doit atteindre le bord opposé avant l'adversaire (en moins de 100 tours) :
* **Joueur `0`** : part du bord gauche et vise le bord droit (`x = 8`).
* **Joueur `1`** : part du bord droit et vise le bord gauche (`x = 0`).

À chaque tour, un joueur peut soit se déplacer d'une case (`UP`, `DOWN`, `LEFT`, `RIGHT`), soit poser un mur de longueur 2 (`putX putY H` ou `putX putY V`, jusqu'à 10 murs par joueur) sans chevauchement interdit ni blocage total du chemin d'un joueur.

## Architecture du projet

* **`bot.py`** : point d'entrée standard CodinGame, lecture des entrées initiales et de chaque tour, envoi de l'action choisie sur la sortie standard.
* **`src/board.py`** : modélisation de `Player` et `Board` (grille 9x9, collisions de murs `H` et `V`, validation de pose de mur et calcul de la distance minimale vers l'objectif via un parcours en largeur **BFS**).
* **`src/ai.py`** : classe `GridDrakeAI` évaluant les positions (écart de distance au bord cible), proposant des poses de murs non bloquantes et sélectionnant l'action via une recherche **Minimax** bornée avec élagage alpha-bêta.

## Lancement en local

```bash
python3 bot.py
