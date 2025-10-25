from pokemon import Pokemon


class Joueur:
    def __init__(self, nom):
        self.nom = nom
        self.manche_gagnee = 0
        self.argent = 5000  # Argent initial
        self.pokemons = []

    def choisir_pokemon(self, liste_pokemons):
        print(f"\n{self.nom}, choisissez 3 Pokémon(Inscrivez un chiffre entre 1 et 10) :")
        for i, pokemon in enumerate(liste_pokemons):
            print(f"{i+1}. {pokemon.nom} (Prix: {pokemon.prix})")
        choix = [int(input(f"\nChoix {j+1}: ")) - 1 for j in range(3)]
        for idx in choix:
            self.ajouter_pokemon(liste_pokemons[idx])

    def ajouter_pokemon(self, pokemon):
        if self.argent >= pokemon.prix:
            self.pokemons.append(pokemon)
            self.argent -= pokemon.prix
        else:
            print("Fonds insuffisants.")

    def choisir_attaque(self, pokemon):
        print(pokemon.afficher_attaques())
        choix = int(input(f"\n{self.nom} , Choisissez une attaque (1-4): ")) - 1
        return pokemon.attaques[choix]

    def recuperer_pokemon(self, numero):
        return self.pokemons[numero - 1]

    def afficher_pokemons(self):
        return "\n".join([f"{i+1}. {pokemon.afficher()}" for i, pokemon in enumerate(self.pokemons)])

    def afficher(self):
        return (f"{self.nom} (Manches gagnées: {self.manche_gagnee}, Argent: {self.argent}, "
                f"Pokémons: {len(self.pokemons)})")