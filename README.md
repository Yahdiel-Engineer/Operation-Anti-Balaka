<div align="center">

# Operation Anti-Balaka

**Un jeu de tir à la première personne façon *Doom*, codé de zéro en Python : moteur de raycasting, ennemis avec recherche de chemin, trois missions.**

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2-green?style=for-the-badge)
![Raycasting](https://img.shields.io/badge/Moteur-Raycasting-orange?style=for-the-badge)

<img src="docs/screenshots/combat.jpg" alt="Combat contre un soldat" width="780">

</div>

---

## Le projet

> Version originale du jeu. La version retravaillée est dans [Operation-Anti-Balaka-Remaster](https://github.com/Yahdiel-Engineer/Operation-Anti-Balaka-Remaster).

Aucun moteur 3D (ni Unity, ni Unreal) : la perspective est calculée à la main. Le monde est une **grille 2D** ; pour chaque colonne de l'écran, le moteur lance un rayon, mesure la distance au premier mur et en déduit la hauteur de la tranche de texture à dessiner. C'est la technique des premiers FPS des années 90.

Le jeu se déroule en Centrafrique, sur trois missions :

| Mission | Carte |
|---|---|
| 1 | **Military Base** |
| 2 | **Bangui Streets** |
| 3 | **River Operation** |

<table>
<tr>
<td align="center"><img src="docs/screenshots/menu.jpg" width="380"><br><sub>Menu principal</sub></td>
<td align="center"><img src="docs/screenshots/mission3.jpg" width="380"><br><sub>Mission 3 : plusieurs ennemis en approche</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/screenshots/mission1.jpg" width="380"><br><sub>Mission 1 : base militaire</sub></td>
<td align="center"><img src="docs/screenshots/briques.jpg" width="380"><br><sub>Textures de murs et ciel</sub></td>
</tr>
</table>

---

## Fonctionnalités

- **Rendu 3D par raycasting** : murs texturés, ciel, correction de l'effet « fish-eye », tri des sprites par profondeur
- **Ennemis (NPC)** animés (repos, marche, attaque, douleur, mort) qui détectent le joueur, le poursuivent et tirent
- **Recherche de chemin BFS** sur la grille, avec 8 directions et contournement des autres ennemis
- **Arme** animée (PP19 Bizon), munitions, rechargement, dégâts
- **Joueur** : déplacements WASD, visée à la souris, collisions, santé et régénération
- **Menu** : démarrer, choix de la mission, commandes
- **Sons** : tirs, douleur, mort des ennemis, musique d'ambiance
- **Journal d'erreurs** (`error_logger.py`) et mode debug avec mini-carte (touche F3)

---

## Architecture

```mermaid
flowchart TD
    M[main.py<br/>boucle de jeu] --> P[player.py]
    M --> RC[raycasting.py]
    M --> OH[object_handler.py]
    M --> W[weapon.py]
    M --> MN[menu.py]
    RC --> OR[object_renderer.py<br/>murs, ciel, sprites]
    OH --> N[npc.py<br/>IA des ennemis]
    OH --> SO[sprite_object.py]
    N --> PF[pathfinding.py<br/>BFS]
    MAP[map.py<br/>3 missions] --> RC
    MAP --> PF
```

| Fichier | Rôle |
|---|---|
| `main.py` | Point d'entrée, boucle principale (événements → mise à jour → affichage) |
| `raycasting.py` | Cœur du moteur : lancer de rayons et projection |
| `object_renderer.py` | Dessin des murs, du ciel, des écrans de victoire / défaite |
| `map.py` | Cartes des missions (grilles) et chargement |
| `player.py` | Mouvements, collisions, santé, tir |
| `npc.py` | Comportement et animations des ennemis |
| `pathfinding.py` | Recherche de chemin BFS |
| `weapon.py` · `sound.py` | Arme et sons |
| `sprite_object.py` · `object_handler.py` | Objets statiques ou animés, gestion des ennemis actifs |
| `menu.py` | Menus |
| `settings.py` | Constantes : résolution, champ de vision, vitesses, textures |

Une explication détaillée du code, fichier par fichier, est dans [`docs/explication.md`](docs/explication.md).

---

## Jouer

```bash
git clone https://github.com/Yahdiel-Engineer/Operation-Anti-Balaka.git
cd Operation-Anti-Balaka
pip install -r requirements.txt
python main.py
```

| Touche | Action |
|---|---|
| W A S D | Se déplacer |
| Souris | Viser |
| Clic gauche | Tirer (maintenir pour tirer en rafale) |
| Clic droit | Recharger (30 balles) |
| Échap | Menu |
| F3 | Mode debug (mini-carte) |

---

## Crédits

Projet personnel d'apprentissage. Le moteur s'inspire des tutoriels de raycasting en Pygame. Une partie des sprites d'ennemis et d'armes provient de jeux des années 90 (*Doom*, id Software) et n'est utilisée qu'à titre pédagogique.

<div align="center">

**Bryan Stanley Koyaweda**
[GitHub](https://github.com/Yahdiel-Engineer) · [LinkedIn](https://www.linkedin.com/in/bryan-stanley-koyaweda-785b56265)

</div>
