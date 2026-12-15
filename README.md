# Jeu d'échecs
 
Jeu d'échecs en Python avec pygame. Le moteur de règles est écrit à la main, sans bibliothèque d'échecs. Le projet est en cours de développement, avec pour objectif final un outil complet : jeu, problèmes, analyse de parties et bot.
 
## Lancer le jeu
 
Prérequis : Python 3 et pygame.
 
```bash
pip install pygame
python main.py
```
 
Le dossier `assets/` doit contenir les images des pièces au format `<piece>_<couleur>.png` (par exemple `pion_blanc.png`, `cavalier_noir.png`, `roi_blanc.png`).
 
## Commandes
 
| Action | Commande |
|---|---|
| Jouer un coup | Clic sur la pièce, puis clic sur la case d'arrivée |
| Choisir la pièce de promotion | `D` dame, `T` tour, `F` fou, `C` cavalier |
| Annuler le dernier coup | `Retour arrière` |
| Sauvegarder la partie | `S` |
| Charger la dernière sauvegarde | `L` |
| Faire défiler la liste des coups | Molette de la souris |
| Revenir au menu | `Échap` |
 
La sauvegarde est écrite en JSON dans le dossier du projet.
 
## Ce qui est fait
 
### Règles
- Déplacements de toutes les pièces : pion (double pas, capture), tour, fou, dame, cavalier, roi
- Refus des coups qui laissent son propre roi en échec
- Échec, échec et mat, pat
- Roque (petit et grand) avec toutes ses conditions de légalité
- Prise en passant
- Promotion avec choix de la pièce par le joueur
- Nulles : matériel insuffisant, règle des 50 coups, triple répétition de position
 
### Historique et notation
- Notation algébrique complète : captures, prise en passant, roque, promotion, `+` pour l'échec et `#` pour le mat
- Panneau des coups à droite du plateau, au format `1. e4 e5`, avec défilement à la molette
- Annulation de coup, qui restaure aussi l'historique, la notation, le compteur des 50 coups et le compteur de répétitions
 
### Interface et structure
- Menu principal : nouvelle partie, reprendre, charger, quitter
- Sauvegarde et chargement d'une partie en JSON
 
La notation utilise les lettres françaises : R roi, D dame, T tour, C cavalier, F fou.
 
## Structure du projet
 
| Fichier | Rôle |
|---|---|
| `main.py` | Boucle principale, menu, gestion des clics et des touches, sauvegarde |
| `Regles.py` | Règles de déplacement, échec, mat, pat, roque, nulles |
| `Plateau.py` | Plateau de départ, dessin du damier et des pièces, notation des coups |
| `Assets.py` | Chargement et mise à l'échelle des images |
| `Constante.py` | Constantes (tailles, dictionnaires de notation) |
 
Le plateau est une liste de listes 8x8. Chaque case contient `None` ou une chaîne de la forme `"pion_noir"`.
 
## Ce qui est prévu
 
### En cours
- Affichage du résultat de la partie à l'écran (mat, pat, nulles)
 
### Court terme
- Clic sur un coup de l'historique pour revenir à cette position
- Sauvegarde de l'historique d'annulation et reconstruction du compteur de répétitions au chargement
- Clé de répétition plus précise (droits de roque, prise en passant)
- Écran "Problemes" et choix entre partie normale et problème
 
### Affichage
- Coordonnées a-h et 1-8
- Surbrillance des coups légaux et du dernier coup
- Pièces capturées et avantage matériel
- Pendule par joueur
- Glisser-déposer et animations
- Sons
- Thèmes de plateau et de pièces
- Rotation du plateau pour le mode joueur contre bot
 
### Stockfish
- Barre d'évaluation
- Stockfish comme adversaire, avec plusieurs niveaux de difficulté
- Indice de coup
- Analyse d'une partie
- Mode revue : charger une partie et la parcourir coup par coup
- Nom de l'ouverture jouée
- Export PGN
 
### Problèmes d'échecs
- Base de données SQLite avec thème et elo de chaque problème
- Suivi de progression : taux de réussite par thème et elo
 
### Analyse de parties Chess.com
- Récupération automatique des parties via l'API publique
- Catégorisation des erreurs : gravité (perte d'évaluation), phase de jeu, type d'erreur, temps
 
### Bot
- Bot ML entraîné sur des positions évaluées par Stockfish, avec recherche minimax alpha-bêta
- Ouverture issue d'une base de données, milieu de jeu appris, finale calculée
- Test contre Stockfish
