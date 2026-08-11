"""
Pruebas unitarias para el Desafío 2
Archivo: test2.py
"""

import unittest
import sys
import os

# Agregar el directorio actual al path para importar Desafio2
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Desafio2 import VerificadorPalindromo


class TestVerificadorPalindromo(unittest.TestCase):
    """Pruebas para el verificador de palíndromos"""
    
    def setUp(self):
        """Configuración inicial para cada prueba"""
        self.verificador = VerificadorPalindromo()
    
    def test_palindromos_clasicos(self):
        """Prueba con palíndromos clásicos"""
        casos = [
            ('anita lava la tina', True),
            ('reconocer', True),
            ('A man, a plan, a canal: Panama', True),
            ('12321', True),
            ('No subas, abusón', True)
        ]
        
        for texto, esperado in casos:
            with self.subTest(texto=texto):
                es_pal, _ = self.verificador.verificar(texto)
                self.assertEqual(es_pal, esperado)
    
    def test_no_palindromos(self):
        """Prueba con textos que no son palíndromos"""
        casos = [
            ('hola', False),
            ('python', False),
            ('12345', False),
            ('hola mundo', False)
        ]
        
        for texto, esperado in casos:
            with self.subTest(texto=texto):
                es_pal, _ = self.verificador.verificar(texto)
                self.assertEqual(es_pal, esperado)
    
    def test_casos_especiales(self):
        """Prueba con casos especiales"""
        casos = [
            ('', True),
            ('a', True),
            ('   ', True),
            ('!@#$%', True)
        ]
        
        for texto, esperado in casos:
            with self.subTest(texto=texto):
                es_pal, _ = self.verificador.verificar(texto)
                self.assertEqual(es_pal, esperado)
    
    def test_con_numeros(self):
        """Prueba con números"""
        casos = [
            (12321, True),
            (12345, False),
            (123454321, True)
        ]
        
        for numero, esperado in casos:
            with self.subTest(numero=numero):
                es_pal, _ = self.verificador.verificar(numero)
                self.assertEqual(es_pal, esperado)


if __name__ == '__main__':
    unittest.main()