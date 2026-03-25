from animal import Animal
from mamifero import Mamifero
from aves import Aves
from cuidador import Cuidador
from jaula import Jaula

def main():
    print("=" * 62)
    print("           SISTEMA DE GESTIÓN DEL ZOOLÓGICO")
    print("=" * 62)

    # --- Cuidadores ---
    print("\n[Cuidadores]")
    c1 = Cuidador("Ana Ruiz", 8)
    c2 = Cuidador("Pedro Soto", 3)
    print(c1)
    print(c2)
    c2.set_aniosExperiencia(4)
    print(f"  (Actualizado) {c2}")

    print("-" * 62)

    # --- Mamíferos ---
    print("\n[Mamíferos]")
    leon  = Mamifero("León",  5, "Panthera leo",    "Corto y dorado")
    tigre = Mamifero("Tigre", 3, "Panthera tigris", "Rayado naranja")
    print(leon)
    print(tigre)
    print(leon.hacerSonido())
    print(leon.comer())
    print(leon.amamantan())
    tigre.set_tipoPelaje("Rayado blanco")
    print(f"  (Actualizado pelaje) {tigre}")

    print("-" * 62)

    # --- Aves ---
    print("\n[Aves]")
    aguila = Aves("Águila Real", 2, "Aquila chrysaetos", 220)
    loro   = Aves("Loro",        1, "Amazona amazonica",  60)
    print(aguila)
    print(loro)
    print(aguila.hacerSonido())
    print(aguila.comer())
    print(aguila.volar())
    loro.set_envergaduraAlas(65)
    print(f"  (Actualizado envergadura) {loro}")

    print("-" * 62)

    # --- Jaulas ---
    print("\n[Jaulas]")
    jaula1 = Jaula(101, 3, c1)
    jaula2 = Jaula(102, 2, c2)
    print(jaula1)
    print(jaula2)

    print("\n  Añadiendo animales a jaula 101:")
    jaula1.agregar_animal(leon)
    jaula1.agregar_animal(tigre)
    jaula1.agregar_animal(aguila)
    jaula1.agregar_animal(loro)   # jaula llena

    print("\n  Añadiendo animales a jaula 102:")
    jaula2.agregar_animal(loro)

    print("-" * 62)

    print("\n[Animales en Jaula 101]")
    jaula1.listar_animales()

    print("\n[Animales en Jaula 102]")
    jaula2.listar_animales()

    print("-" * 62)

    # --- Polimorfismo ---
    print("\n[Polimorfismo - hacerSonido() y comer()]")
    for a in [leon, tigre, aguila, loro]:
        print(f"  {a.hacerSonido()}")
        print(f"  {a.comer()}")

    print("=" * 62)

if __name__ == "__main__":
    main()