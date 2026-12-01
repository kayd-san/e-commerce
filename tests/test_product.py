import unittest
from src.product import Product


class TestProduct(unittest.TestCase):

    def test_criar_produto(self):
        p = Product("Camiseta", 3.5)
        self.assertEqual(p.price, 4.0)

    def test_nome_produto(self):
        p = Product("Camiseta", 3.5)
        self.assertEqual(p.name, "Camiseta")


if __name__ == "__main__":
    unittest.main()
