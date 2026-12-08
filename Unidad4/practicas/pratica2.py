def suma(numero1,numero2):
    return numero1+numero2
class PruebaSuma(unittest.TestCase):
    def test_suma(self):
        self.assertEqual(suma(5,6) ,11)

def resta(numero1,numero2):
    return numero1-numero2
class PruebaResta(unittest.TestCase):
    def test_resta(self):
        self.assertEqual(resta(20,5) ,15)