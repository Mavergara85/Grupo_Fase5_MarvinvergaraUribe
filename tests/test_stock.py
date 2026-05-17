import unittest
from stock import calcular_pedido

class TestCalcularPedido(unittest.TestCase):
    def test_cuando_stock_menor_que_minimo(self):
        self.assertEqual(calcular_pedido(3, 10), 7)

    def test_cuando_stock_igual_al_minimo(self):
        self.assertEqual(calcular_pedido(5, 5), 0)

    def test_cuando_stock_mayor_que_minimo(self):
        self.assertEqual(calcular_pedido(20, 15), 0)

if __name__ == '__main__':
    unittest.main()
