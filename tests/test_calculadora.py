"""Pruebas unitarias ejecutadas localmente y por GitHub Actions."""
import unittest
from src.calculadora import dividir, multiplicar, restar, sumar


class CalculadoraTests(unittest.TestCase):
    def test_suma_entera(self):
        self.assertEqual(sumar(2, 3), 5)

    def test_suma_negativos(self):
        self.assertEqual(sumar(-2, -3), -5)

    def test_suma_decimal(self):
        self.assertAlmostEqual(sumar(0.1, 0.2), 0.3)

    def test_resta(self):
        self.assertEqual(restar(8, 3), 5)

    def test_multiplicacion(self):
        self.assertEqual(multiplicar(4, -3), -12)

    def test_division(self):
        self.assertEqual(dividir(12, 4), 3)

    def test_division_decimal(self):
        self.assertAlmostEqual(dividir(5, 2), 2.5)

    def test_division_por_cero(self):
        with self.assertRaises(ValueError):
            dividir(10, 0)


if __name__ == "__main__":
    unittest.main()
