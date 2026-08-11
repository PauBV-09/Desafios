"""
Pruebas unitarias para el Desafío 1
Archivo: test1.py
"""

import unittest
import sys
import os

# Agregar el directorio actual al path para importar Desafio1
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Desafio1 import EliminadorDuplicados


class TestEliminadorDuplicados(unittest.TestCase):
    """Pruebas para el eliminador de duplicados"""
    
    def setUp(self):
        """Configuración inicial para cada prueba"""
        self.eliminador = EliminadorDuplicados()
    
    def test_eliminar_numeros_duplicados(self):
        """Prueba con números enteros"""
        array = [1, 2, 2, 3, 4, 4, 5]
        resultado = self.eliminador.eliminar_duplicados(array)
        self.assertEqual(resultado, [1, 2, 3, 4, 5])
    
    def test_eliminar_strings_duplicados(self):
        """Prueba con strings"""
        array = ['a', 'b', 'a', 'c', 'b', 'd']
        resultado = self.eliminador.eliminar_duplicados(array)
        self.assertEqual(resultado, ['a', 'b', 'c', 'd'])
    
    def test_array_vacio(self):
        """Prueba con array vacío"""
        array = []
        resultado = self.eliminador.eliminar_duplicados(array)
        self.assertEqual(resultado, [])
    
    def test_preserva_orden(self):
        """Verifica que se preserve el orden original"""
        array = [3, 1, 2, 1, 3, 4]
        resultado = self.eliminador.eliminar_duplicados(array)
        self.assertEqual(resultado, [3, 1, 2, 4])
    
    def test_sin_duplicados(self):
        """Prueba con array sin duplicados"""
        array = [1, 2, 3, 4, 5]
        resultado = self.eliminador.eliminar_duplicados(array)
        self.assertEqual(resultado, [1, 2, 3, 4, 5])
    
    def test_con_flotantes(self):
        """Prueba con números flotantes"""
        array = [1.5, 2.3, 1.5, 3.7, 2.3]
        resultado = self.eliminador.eliminar_duplicados(array)
        self.assertEqual(resultado, [1.5, 2.3, 3.7])


if __name__ == '__main__':
    unittest.main()