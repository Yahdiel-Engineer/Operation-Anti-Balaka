# 🔫 Operation Anti-Balaka (FPS Engine)

![Python](https://img.shields.io/badge/Language-Python_3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Library-Pygame-snake?style=for-the-badge&logo=pygame&logoColor=white)
![Raycasting](https://img.shields.io/badge/Tech-Raycasting_Engine-orange?style=for-the-badge)

> **Une expérience FPS immersive style "Doom" développée from scratch en Python.**

## 📖 À propos du projet

**Operation Anti-Balaka** est un jeu de tir à la première personne (FPS) développé en Python avec la bibliothèque Pygame. Fortement inspiré par les mécaniques classiques de *Doom*, ce projet n'utilise pas de moteur 3D moderne (comme Unity ou Unreal), mais repose sur une implémentation manuelle du **Raycasting**.

Le but était de créer un moteur performant capable de simuler un environnement 3D à partir d'une grille 2D, tout en gérant l'intelligence artificielle des ennemis, la physique et les interactions.

---

## 🚀 Fonctionnalités Clés

* **Rendu 3D via Raycasting :** Projection mathématique pour créer la perspective 3D.
* **Système de Missions :** Objectifs multiples et progression à travers différentes cartes.
* **Intelligence Artificielle (NPCs) :** Ennemis avec comportements de chasse (Chasing) et d'attaque basés sur des algorithmes de Pathfinding.
* **Système d'Armes :** Gestion des sprites d'armes, des animations de tir et des dégâts.
* **Gestion d'Erreurs :** Système de logs (`error_logger.py`) pour le débogage et le suivi de l'état du jeu.

---

## 📝 Structure du Projet

L'architecture du code est modulaire pour assurer la maintenabilité et l'évolutivité du moteur.

| Fichier | Description |
| :--- | :--- |
| `main.py` | **Point d'entrée.** Initialise le moteur et lance la boucle principale. |
| `raycasting.py` | **Cœur du moteur.** Gère les calculs mathématiques pour le rendu 3D. |
| `npc.py` | Définit les comportements et l'IA des ennemis (Non-Player Characters). |
| `pathfinding.py` | Implémente l'algorithme de recherche de chemin (ex: A* ou BFS) pour les NPCs. |
| `player.py` | Logique du joueur : mouvements, collisions, santé et interactions. |
| `weapon.py` | Gestion des armes, des munitions et des mécaniques de tir. |
| `map.py` | Création et chargement des cartes (grilles 2D converties en 3D). |
| `object_renderer.py` | Gère l'affichage des textures, des murs et du ciel. |
| `sprite_object.py` | Gestion des objets animés et statiques dans l'environnement. |
| `object_handler.py` | Contrôleur central pour les objets et les NPCs actifs. |
| `menu.py` | Interface utilisateur, menus et navigation. |
| `sound.py` | Gestionnaire audio pour les effets sonores et la musique. |
| `settings.py` | Constantes globales (résolution, FOV, vitesse, etc.). |
| `error_logger.py` | Outil de debugging et de log des erreurs. |

### 🗂️ Ressources
* `textures/` : Textures pour les murs et les sols.
* `sprites/` : Sprites animés pour les armes et les ennemis.
* `sound/` : Effets sonores et musiques d'ambiance.

---

## 🎮 Comment jouer ?

### Prérequis
* Python 3.x installé.
* Bibliothèque Pygame :
    ```bash
    pip install pygame
    ```

### Lancement
Exécutez simplement le fichier principal depuis le terminal :

```bash
python main.py
