class Attaque:
    def __init__(self, nom, type_attaque, categorie, precision, puissance, pp):
        self.nom = nom
        self.type_attaque = type_attaque
        self.categorie = categorie  # "physique" ou "spéciale"
        self.precision = precision
        self.puissance = puissance
        self.pp = pp

    def calculer_degats(self, attaquant, cible):
        # Calcul des dégâts en fonction de la catégorie de l'attaque
        if self.categorie == "physique":
            attaque_stat = attaquant.attaque
            defense_stat = cible.defense
        else:  # Attaque spéciale
            attaque_stat = attaquant.attaque_speciale
            defense_stat = cible.defense_speciale

        # Calcul du STAB (Same-Type Attack Bonus)
        stab = 1.5 if self.type_attaque in attaquant.types else 1.0

        # Formule de calcul des dégâts
        degats = (((2 * attaquant.niveau / 5 + 2) * self.puissance * attaque_stat / defense_stat) / 50 + 2) * stab

        # Application de la précision
        if self.precision < 100:
            # Simuler un jet de dé pour la précision
            import random
            if random.randint(1, 100) > self.precision:
                return 0  # L'attaque rate

        return int(degats)

    def afficher(self):
        return f"{self.nom} (Type: {self.type_attaque}, Catégorie: {self.categorie}, Puissance: {self.puissance}, PP: {self.pp})"