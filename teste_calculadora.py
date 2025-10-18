import unittest
from calculadora import somar, subtrair, multiplicar, dividir

class TestCalculadora(unittest. TestCase):

    def test_somar(self):
        self.assertEqual(somar(2, 3), 5)
        self.assertEqual(somar(-1, 1), 0)


    def test_subtrair(self):
        self.assertEqual(subtrair(10, 5), 5)
        self.assertEqual(subtrair(0, 3), -3)

    def test_multiplicar(self):
        self.assertEqual(multiplicar(3, 4), 12)
        self.assertEqual(multiplicar(-2, 6), -12)

    def test_dividir(self):
        self.assertEqual(dividir(10, 2), 5)
        
        self.assertEqual(dividir(5, 0), "Erro: Divisão por zero não é permitida.")

if __name__ == '__main__':
    unittest.main()