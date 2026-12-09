
# STARK MULTIVERSO
# Sistema de gestion de heroes

universos = {
    "Tierra-616": ["Iron Man", "Thor", "Hulk"],
    "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
    "Tierra-199999": ["Spider-Man", "Ant-Man"],
    "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
    "Tierra-Asgard": ["Thor", "Valkyrie", "Heimdall"],
    "Tierra-Arácnida": ["Spider-Man", "Miles Morales"],
    "Tierra-Mística": ["Doctor Strange", "Wong", "America Chavez"]
}

# Puntuaciones ficticias para el reto individual
poderes_heroes = {
    "Iron Man": 90,
    "Thor": 100,
    "Hulk": 95,
    "Doctor Strange": 98,
    "Capitana Marvel": 100,
    "Spider-Man": 85,
    "Ant-Man": 75,
    "Gwen Stacy": 80,
    "Valkyrie": 90,
    "Heimdall": 82,
    "Miles Morales": 82,
    "Wong": 88,
    "America Chavez": 92
}


def obtener_heroes(universo):
    """Devuelve los heroes de un universo."""
    return universos.get(universo, [])


def contar_heroes(universo):
    """Cuenta cuantos heroes tiene un universo."""
    return len(obtener_heroes(universo))


def agregar_heroe(universo, heroe):
    """Incorpora un heroe a un universo."""
    if universo not in universos:
        universos[universo] = []

    if heroe not in universos[universo]:
        universos[universo].append(heroe)

    return universos[universo]


def existe_heroe(universo, heroe):
    """Comprueba si un heroe existe en un universo."""
    return heroe in obtener_heroes(universo)


def calcular_poder_total(universo):
    """Calcula el poder total de los heroes de un universo."""

    if not isinstance(universo, str):
        raise TypeError("El universo debe ser un texto")

    heroes = obtener_heroes(universo)

    total = sum(
        poderes_heroes.get(heroe, 0)
        for heroe in heroes
    )

    return total


if __name__ == "__main__":
    print("=== SISTEMA STARK MULTIVERSO ===")

    for nombre in universos:
        print(
            f"{nombre}: {contar_heroes(nombre)} heroes"
        )
