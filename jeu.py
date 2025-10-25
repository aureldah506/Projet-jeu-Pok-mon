
from joueur import Joueur
from pokemon import Pokemon
from attaque import Attaque

class Jeu:
    def __init__(self):
        self.joueurs = []



    def determiner_vainqueur(self):
        """
        Détermine et affiche le vainqueur final du jeu.
        """
        print(f"\n--- Résultat final ---")
        print(f"{self.joueurs[0].nom} a gagné {self.joueurs[0].manche_gagnee} manche(s).")
        print(f"{self.joueurs[1].nom} a gagné {self.joueurs[1].manche_gagnee} manche(s).")
        
        if self.joueurs[0].manche_gagnee > self.joueurs[1].manche_gagnee:
            print(f"\n{self.joueurs[0].nom} remporte la victoire finale !")
        elif self.joueurs[1].manche_gagnee > self.joueurs[0].manche_gagnee:
            print(f"\n{self.joueurs[1].nom} remporte la victoire finale !")
        else:
            print("Match nul !")


    def combattre_round(self):
        """
        Gère un round de combat entre les Pokémon des deux joueurs.
        Chaque round consiste en un seul échange d'attaques.
        """
        # Choisir un Pokémon pour chaque joueur
        for joueur in self.joueurs:
            print(f"\n{joueur.nom}, choisissez un Pokémon pour ce round :")
            print(joueur.afficher_pokemons())
            while True:
                try:
                    choix = int(input("Choisissez un Pokémon (1-3): ")) - 1
                    if 0 <= choix < len(joueur.pokemons):
                        joueur.pokemon_actuel = joueur.pokemons[choix]
                        joueur.pokemon_actuel.reinitialiser()  # Réinitialiser les PV
                        break
                    else:
                        print("Choix invalide. Veuillez réessayer.")
                except ValueError:
                    print("Veuillez entrer un nombre valide.")

        pokemon1 = self.joueurs[0].pokemon_actuel
        pokemon2 = self.joueurs[1].pokemon_actuel
        print(f"\n{self.joueurs[0].nom} utilise {pokemon1.nom} !")
        print(f"\n{self.joueurs[1].nom} utilise {pokemon2.nom} !")

        # Demander au joueur 1 de choisir une attaque
        print(f"\n{self.joueurs[0].nom}, c'est à vous de jouer !")
        attaque1 = self.joueurs[0].choisir_attaque(pokemon1)

        # Demander au joueur 2 de choisir une attaque
        print(f"\n{self.joueurs[1].nom}, c'est à vous de jouer !")
        attaque2 = self.joueurs[1].choisir_attaque(pokemon2)

        # Appliquer les attaques en fonction de la vitesse
        if pokemon1.vitesse > pokemon2.vitesse:
            pokemon1.attaquer(pokemon2, attaque1)
            if not pokemon2.est_ko():
                pokemon2.attaquer(pokemon1, attaque2)
        else:
            pokemon2.attaquer(pokemon1, attaque2)
            if not pokemon1.est_ko():
                pokemon1.attaquer(pokemon2, attaque1)

        # Déterminer le gagnant du round
        if pokemon1.est_ko():
            print(f"{pokemon2.nom} gagne le round !")
            self.joueurs[1].manche_gagnee += 1
        elif pokemon2.est_ko():
            print(f"{pokemon1.nom} gagne le round !")
            self.joueurs[0].manche_gagnee += 1
        else:
            # Si aucun Pokémon n'est KO, le Pokémon avec le plus de PV gagne
            if pokemon1.pv > pokemon2.pv:
                print(f"{pokemon1.nom} gagne le round !")
                self.joueurs[0].manche_gagnee += 1
            elif pokemon2.pv > pokemon1.pv:
                print(f"{pokemon2.nom} gagne le round !")
                self.joueurs[1].manche_gagnee += 1
            else:
                print(f"\nLe round est un match nul !")

    def jouer(self):
        #def jouer(self):
        # Création des joueurs
        for i in range(2):
            while True:
                try:
                    nom = input(f"Nom du joueur {i+1}: ")
                    if nom.strip():  # Vérifie que le nom n'est pas vide
                        self.joueurs.append(Joueur(nom))
                        break
                    else:
                        print(f"\nLe nom ne peut pas être vide. Veuillez réessayer.")
                except Exception as e:
                    print(f"\nUne erreur s'est produite : {e}. Veuillez réessayer.")
        
        # Choix des Pokémon
        liste_pokemons = self.creer_liste_pokemons()
        for joueur in self.joueurs:
            joueur.choisir_pokemon(liste_pokemons)
        
        # Début des combats (3 rounds)
        for round in range(3):
            print(f"\n--- Round {round + 1} ---")
            self.combattre_round()
            
            # Afficher le vainqueur du round
            if self.joueurs[0].manche_gagnee > self.joueurs[1].manche_gagnee:
                print(f"{self.joueurs[0].nom} remporte le round {round + 1} !")
            elif self.joueurs[1].manche_gagnee > self.joueurs[0].manche_gagnee:
                print(f"{self.joueurs[1].nom} remporte le round {round + 1} !")
            else:
                print(f"\nLe round {round + 1} est un match nul !")
            
            # Pause avant de passer au round suivant
            if round < 2:  # Pas besoin de demander après le dernier round
                input("\nAppuyez sur Entrée pour passer au round suivant...")
        
        # Détermination du vainqueur final
        self.determiner_vainqueur()


    def creer_liste_pokemons(self):
    # Créer la liste des attaques disponibles
        liste_attaques = self.creer_liste_attaques()

        # Créer les Pokémon avec leurs attaques spécifiques
        pikachu = Pokemon("Pikachu", 300, ["Électrik"], 35, 5, 55, 50, 40, 50, 90)
        pikachu.ajouter_attaque(liste_attaques[0])  # Éclair
        pikachu.ajouter_attaque(liste_attaques[10])  # Vive-Attaque
        pikachu.ajouter_attaque(liste_attaques[11])  # Tonnerre
        pikachu.ajouter_attaque(liste_attaques[13])  # Poing-Karaté

        dracaufeu = Pokemon("Dracaufeu", 500, ["Feu", "Vol"], 78, 8, 84, 85, 78, 85, 100)
        dracaufeu.ajouter_attaque(liste_attaques[1])  # Lance-Flammes
        dracaufeu.ajouter_attaque(liste_attaques[6])  # Cru-Aile
        dracaufeu.ajouter_attaque(liste_attaques[5])  # Draco-Rage
        dracaufeu.ajouter_attaque(liste_attaques[10])  # Vive-Attaque

        tortank = Pokemon("Tortank", 500, ["Eau"], 79, 8, 83, 85, 100, 85, 78)
        tortank.ajouter_attaque(liste_attaques[2])  # Hydrocanon
        tortank.ajouter_attaque(liste_attaques[10])  # Vive-Attaque
        tortank.ajouter_attaque(liste_attaques[14])  # Tranch'Herbe
        tortank.ajouter_attaque(liste_attaques[9])  # Séisme

        florizarre = Pokemon("Florizarre", 500, ["Plante", "Poison"], 80, 8, 82, 85, 83, 85, 80)
        florizarre.ajouter_attaque(liste_attaques[3])  # Fouet Lianes
        florizarre.ajouter_attaque(liste_attaques[14])  # Tranch'Herbe
        florizarre.ajouter_attaque(liste_attaques[10])  # Vive-Attaque
        florizarre.ajouter_attaque(liste_attaques[9])  # Séisme

        ectoplasma = Pokemon("Ectoplasma", 450, ["Spectre", "Poison"], 60, 7, 65, 85, 60, 85, 110)
        ectoplasma.ajouter_attaque(liste_attaques[4])  # Ball'Ombre
        ectoplasma.ajouter_attaque(liste_attaques[10])  # Vive-Attaque
        ectoplasma.ajouter_attaque(liste_attaques[13])  # Poing-Karaté
        ectoplasma.ajouter_attaque(liste_attaques[12])  # Laser Glace

        dracolosse = Pokemon("Dracolosse", 600, ["Dragon", "Sol"], 91, 10, 134, 100, 95, 100, 80)
        dracolosse.ajouter_attaque(liste_attaques[5])  # Draco-Rage
        dracolosse.ajouter_attaque(liste_attaques[9])  # Séisme
        dracolosse.ajouter_attaque(liste_attaques[10])  # Vive-Attaque
        dracolosse.ajouter_attaque(liste_attaques[13])  # Poing-Karaté

        roucarnage = Pokemon("Roucarnage", 350, ["Vol", "Normal"], 83, 6, 80, 70, 75, 70, 101)
        roucarnage.ajouter_attaque(liste_attaques[6])  # Cru-Aile
        roucarnage.ajouter_attaque(liste_attaques[10])  # Vive-Attaque
        roucarnage.ajouter_attaque(liste_attaques[13])  # Poing-Karaté
        roucarnage.ajouter_attaque(liste_attaques[12])  # Laser Glace

        arcanin = Pokemon("Arcanin", 550, ["Feu"], 90, 9, 110, 100, 80, 80, 95)
        arcanin.ajouter_attaque(liste_attaques[1])  # Lance-Flammes
        arcanin.ajouter_attaque(liste_attaques[7])  # Déflagration
        arcanin.ajouter_attaque(liste_attaques[10])  # Vive-Attaque
        arcanin.ajouter_attaque(liste_attaques[13])  # Poing-Karaté

        alakazam = Pokemon("Alakazam", 500, ["Psy"], 55, 9, 50, 135, 45, 85, 120)
        alakazam.ajouter_attaque(liste_attaques[8])  # Psyko
        alakazam.ajouter_attaque(liste_attaques[10])  # Vive-Attaque
        alakazam.ajouter_attaque(liste_attaques[12])  # Laser Glace
        alakazam.ajouter_attaque(liste_attaques[13])  # Poing-Karaté

        rhinoféros = Pokemon("Rhinoféros", 600, ["Roche", "Sol"], 105, 10, 130, 55, 120, 65, 40)
        rhinoféros.ajouter_attaque(liste_attaques[9])  # Séisme
        rhinoféros.ajouter_attaque(liste_attaques[10])  # Vive-Attaque
        rhinoféros.ajouter_attaque(liste_attaques[13])  # Poing-Karaté
        rhinoféros.ajouter_attaque(liste_attaques[12])  # Laser Glace

        return [pikachu, dracaufeu, tortank, florizarre, ectoplasma, dracolosse, roucarnage, arcanin, alakazam, rhinoféros]
    

    
    def creer_liste_attaques(self):
      

        return [
        Attaque("Éclair", "Électrik", "spéciale", 100, 40, 35),
        Attaque("Lance-Flammes", "Feu", "spéciale", 100, 90, 15),
        Attaque("Hydrocanon", "Eau", "spéciale", 80, 110, 5),
        Attaque("Fouet Lianes", "Plante", "physique", 100, 45, 25),
        Attaque("Ball'Ombre", "Spectre", "spéciale", 100, 80, 15),
        Attaque("Draco-Rage", "Dragon", "spéciale", 100, 40, 10),
        Attaque("Cru-Aile", "Vol", "physique", 100, 60, 25),
        Attaque("Déflagration", "Feu", "spéciale", 85, 110, 5),
        Attaque("Psyko", "Psy", "spéciale", 100, 90, 10),
        Attaque("Séisme", "Sol", "physique", 100, 100, 10),
        Attaque("Vive-Attaque", "Normal", "physique", 100, 40, 30),
        Attaque("Tonnerre", "Électrik", "spéciale", 70, 110, 10),
        Attaque("Laser Glace", "Glace", "spéciale", 90, 95, 10),
        Attaque("Poing-Karaté", "Combat", "physique", 100, 50, 25),
        Attaque("Tranch'Herbe", "Plante", "physique", 95, 55, 25),
    ]
