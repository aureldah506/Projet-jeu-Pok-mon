==============================
Simulateur de Combat Pokémon
==============================

Ce projet est un jeu de combat Pokémon en mode texte, développé en Python. Deux joueurs peuvent s'affronter en choisissant chacun une équipe de trois Pokémon parmi une liste prédéfinie. Le jeu se déroule en trois rounds, et le joueur qui remporte le plus de rounds gagne la partie.

Fonctionnalités
---------------

* Deux Joueurs : Le jeu est conçu pour deux joueurs humains.
* Choix d'équipe : Chaque joueur dispose d'un budget initial pour "acheter" 3 Pokémon parmi 10 options.
* Système de Combat :
    * Combat au tour par tour basé sur la statistique de vitesse des Pokémon.
    * Calcul des dégâts prenant en compte l'attaque (physique/spéciale) de l'attaquant, la défense (physique/spéciale) du défenseur et le STAB (Same-Type Attack Bonus).
    * Gestion de la précision des attaques.
* Structure en Rounds : Le jeu se joue en 3 rounds. Le vainqueur de chaque round est déterminé, et un vainqueur final est désigné.

Structure du Projet
-------------------

Le projet est divisé en plusieurs classes, chacune gérant une partie spécifique du jeu :

* main.py : Le point d'entrée du programme. Il initialise et lance le jeu.
* jeu.py : Contient la classe Jeu, qui gère la logique principale du jeu (création des joueurs, déroulement des rounds, détermination du vainqueur).
* joueur.py : Définit la classe Joueur, qui gère le nom du joueur, son argent, sa liste de Pokémon et ses choix.
* pokemon.py : Définit la classe Pokemon, qui contient toutes les statistiques (PV, attaque, défense, etc.) et les méthodes de combat.
* attaque.py : Définit la classe Attaque et contient la logique de calcul des dégâts.

Comment Lancer le Jeu
---------------------

Prérequis:
* Python 3

(Optionnel) Installation de la bibliothèque 'rich' pour un meilleur affichage :
Ouvrez un terminal et tapez :
pip install rich

Exécution:
1.  Placez tous les fichiers .py dans le même dossier.
2.  (Si vous utilisez un environnement virtuel) Activez votre environnement, par exemple : .\.venv\Scripts\Activate
3.  Ouvrez un terminal ou une invite de commandes dans ce dossier.
4.  Exécutez la commande suivante :

    python main.py

5.  Suivez les instructions à l'écran pour entrer les noms des joueurs et choisir vos Pokémon.