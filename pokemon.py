from attaque import Attaque

class Pokemon:
    def __init__(self, nom, prix, types, pv, niveau, attaque, attaque_speciale, defense, defense_speciale, vitesse):
        self.nom = nom
        self.types = types # Liste des types (ex: ["Feu", "Vol"])
        self.prix = prix
        self.pv_max = pv
        self.pv = pv
        self.niveau = niveau
        self.attaque = attaque
        self.attaque_speciale = attaque_speciale
        self.defense = defense
        self.defense_speciale = defense_speciale
        self.vitesse = vitesse
        self.attaques = []  # Liste des attaques

    def reinitialiser(self):
        """Réinitialise les PV du Pokémon à leur valeur maximale."""
        self.pv = self.pv_max

    def ajouter_attaque(self, attaque):
        if len(self.attaques) < 4:
            self.attaques.append(attaque)
        else:
            print("Ce Pokémon a déjà 4 attaques.")

    def attaquer(self, cible, attaque):
        degats = attaque.calculer_degats(self, cible)
        cible.pv -= degats
        attaque.pp -= 1
        print(f"{self.nom} utilise {attaque.nom} et inflige {degats} dégâts à {cible.nom} !")

    def est_ko(self):
        return self.pv <= 0

    def afficher_attaques(self):
        return "\n".join([f"{i+1}. {attaque.afficher()}" for i, attaque in enumerate(self.attaques)])

    def afficher(self):
        return (f"{self.nom} (Type(s): {', '.join(self.types)}, PV: {self.pv}, Niveau: {self.niveau}, "
                f"Attaque: {self.attaque}, Défense: {self.defense}, Vitesse: {self.vitesse})")
        
