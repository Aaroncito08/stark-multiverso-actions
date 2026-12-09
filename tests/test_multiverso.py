
import unittest
from multiverso import (
    obtener_heroes,
    contar_heroes,
    agregar_heroe,
    existe_heroe,
    calcular_poder_total
)


class TestMultiverso(unittest.TestCase):

    def test_obtener_heroes(self):
        self.assertIn("Iron Man", obtener_heroes("Tierra-616"))

    def test_universo_desconocido(self):
        self.assertEqual(obtener_heroes("Tierra-000"), [])

    def test_contar_heroes(self):
        self.assertEqual(contar_heroes("Tierra-838"), 2)

    def test_agregar_heroe(self):
        agregar_heroe("Tierra-Test", "Wolverine")
        self.assertEqual(contar_heroes("Tierra-Test"), 1)

    def test_existe_heroe(self):
        self.assertTrue(existe_heroe("Tierra-616", "Thor"))

    def test_evitar_duplicados(self):
        cantidad_inicial = contar_heroes("Tierra-616")
        agregar_heroe("Tierra-616", "Thor")

        self.assertEqual(
            contar_heroes("Tierra-616"),
            cantidad_inicial
        )

    def test_universo_spiderman(self):
        heroes = obtener_heroes("Tierra-120703")

        self.assertIn("Spider-Man", heroes)
        self.assertIn("Gwen Stacy", heroes)
        self.assertEqual(contar_heroes("Tierra-120703"), 2)

    def test_universo_asgard(self):
        heroes = obtener_heroes("Tierra-Asgard")

        self.assertIn("Thor", heroes)
        self.assertIn("Valkyrie", heroes)
        self.assertIn("Heimdall", heroes)
        self.assertEqual(contar_heroes("Tierra-Asgard"), 3)

    def test_universo_aracnida(self):
        heroes = obtener_heroes("Tierra-Arácnida")

        self.assertIn("Spider-Man", heroes)
        self.assertIn("Miles Morales", heroes)
        self.assertEqual(contar_heroes("Tierra-Arácnida"), 2)

    def test_universo_mistico(self):
        heroes = obtener_heroes("Tierra-Mística")

        self.assertIn("Doctor Strange", heroes)
        self.assertIn("Wong", heroes)
        self.assertIn("America Chavez", heroes)
        self.assertEqual(contar_heroes("Tierra-Mística"), 3)

    # RETO INDIVIDUAL: CALCULAR PODER TOTAL

    def test_poder_total_normal(self):
        self.assertEqual(
            calcular_poder_total("Tierra-616"),
            285
        )

    def test_poder_total_universo_desconocido(self):
        self.assertEqual(
            calcular_poder_total("Tierra-000"),
            0
        )

    def test_poder_total_entrada_incorrecta(self):
        with self.assertRaises(TypeError):
            calcular_poder_total(123)


if __name__ == "__main__":
    unittest.main()
