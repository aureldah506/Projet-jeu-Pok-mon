from jeu import Jeu
from rich.console import Console
from rich.panel import Panel

console = Console()

console.print(Panel("Bienvenue dans le jeu Pokémon !", title="Jeu Pokemon par Aurel", style="bold blue"))

if __name__ == "__main__":
    jeu = Jeu()
    jeu.jouer()

