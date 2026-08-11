"""
Pruebas unitarias para el Desafío 3
Archivo: test3.py
"""

import unittest
import sys
import os

# Agregar el directorio actual al path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Desafio3 import AnalizadorArray, ProcesadorCadenas


class TestAnalizadorArray(unittest.TestCase):
    """Pruebas para el analizador de arrays"""
    
    def setUp(self):
        """Configuración inicial para cada prueba"""
        self.analizador = AnalizadorArray()
    
    def test_encontrar_maximo(self):
        """Prueba encontrar el valor máximo"""
        casos = [
            ([1, 2, 3, 4, 5], 5),
            ([10, 5, 8, 3], 10),
            ([-5, -2, -8, -1], -1),
            ([3.14, 2.71, 1.41], 3.14),
            ([42], 42)
        ]
        
        for array, esperado in casos:
            with self.subTest(array=array):
                resultado = self.analizador.encontrar_maximo(array)
                self.assertEqual(resultado, esperado)
    
    def test_encontrar_minimo(self):
        """Prueba encontrar el valor mínimo"""
        casos = [
            ([1, 2, 3, 4, 5], 1),
            ([10, 5, 8, 3], 3),
            ([-5, -2, -8, -1], -8),
            ([3.14, 2.71, 1.41], 1.41),
            ([42], 42)
        ]
        
        for array, esperado in casos:
            with self.subTest(array=array):
                resultado = self.analizador.encontrar_minimo(array)
                self.assertEqual(resultado, esperado)
    
    def test_array_vacio(self):
        """Prueba con array vacío"""
        array = []
        self.assertIsNone(self.analizador.encontrar_maximo(array))
        self.assertIsNone(self.analizador.encontrar_minimo(array))
    
    def test_encontrar_maximo_minimo(self):
        """Prueba encontrar ambos en una sola pasada"""
        array = [3, 7, 1, 9, 4, 6]
        resultado = self.analizador.encontrar_maximo_minimo(array)
        
        self.assertEqual(resultado['maximo'], 9)
        self.assertEqual(resultado['minimo'], 1)
        self.assertEqual(resultado['tamano'], 6)
    
    def test_analizar_array_completo(self):
        """Prueba el análisis completo del array"""
        array = [1, 2, 3, 4, 5]
        resultado = self.analizador.analizar_array_completo(array)
        
        self.assertEqual(resultado['maximo'], 5)
        self.assertEqual(resultado['minimo'], 1)
        self.assertEqual(resultado['suma'], 15)
        self.assertEqual(resultado['promedio'], 3.0)
        self.assertEqual(resultado['rango'], 4)
        self.assertEqual(resultado['tamano'], 5)


class TestProcesadorCadenas(unittest.TestCase):
    """Pruebas para el procesador de cadenas"""
    
    def setUp(self):
        """Configuración inicial para cada prueba"""
        self.procesador = ProcesadorCadenas()
    
    def test_longitud_cadena(self):
        """Prueba calcular la longitud de una cadena"""
        casos = [
            ("Hola mundo", 10),
            ("Python", 6),
            ("", 0),
            ("   ", 3),
            ("¡Hola! ¿Cómo estás?", 21)
        ]
        
        for texto, esperado in casos:
            with self.subTest(texto=texto):
                resultado = self.procesador.longitud_cadena(texto)
                self.assertEqual(resultado, esperado)
    
    def test_esta_vacia(self):
        """Prueba verificar si una cadena está vacía"""
        casos = [
            ("", True),
            ("   ", False),
            ("Hola", False),
            (" ", False)
        ]
        
        for texto, esperado in casos:
            with self.subTest(texto=texto):
                resultado = self.procesador.esta_vacia(texto)
                self.assertEqual(resultado, esperado)
    
    def test_contar_caracteres(self):
        """Prueba contar caracteres específicos"""
        texto = "Hola mundo"
        
        self.assertEqual(self.procesador.contar_caracteres(texto, 'o'), 2)
        self.assertEqual(self.procesador.contar_caracteres(texto, 'a'), 1)
        self.assertEqual(self.procesador.contar_caracteres(texto, 'z'), 0)
        self.assertEqual(self.procesador.contar_caracteres(texto, ' '), 1)
    
    def test_caracteres_especiales(self):
        """Prueba con caracteres especiales"""
        texto = "¡Hola! ¿Cómo estás?"
        
        self.assertEqual(self.procesador.longitud_cadena(texto), 21)
        self.assertEqual(self.procesador.contar_caracteres(texto, 'a'), 2)
        self.assertEqual(self.procesador.contar_caracteres(texto, '!'), 1)


class TestIntegracion(unittest.TestCase):
    """Pruebas de integración entre ambas funcionalidades"""
    
    def setUp(self):
        self.analizador = AnalizadorArray()
        self.procesador = ProcesadorCadenas()
    
    def test_combinacion_funcionalidades(self):
        """Prueba que ambas funcionalidades funcionen juntas"""
        # Crear un array de números a partir de una cadena
        texto = "1,2,3,4,5"
        numeros = [int(x) for x in texto.split(',')]
        
        # Verificar máximo usando nuestra función
        maximo = self.analizador.encontrar_maximo(numeros)
        self.assertEqual(maximo, 5)
        
        # Verificar longitud de la cadena
        longitud = self.procesador.longitud_cadena(texto)
        self.assertEqual(longitud, 9)  # "1,2,3,4,5" tiene 9 caracteres


def ejecutar_todas_las_pruebas():
    """Función para ejecutar todas las pruebas con resultados detallados"""
    print("\n" + "=" * 70)
    print("🧪 EJECUTANDO TODAS LAS PRUEBAS DEL DESAFÍO 3")
    print("=" * 70)
    
    # Crear suite de pruebas
    suite = unittest.TestLoader().loadTestsFromTestCase(TestAnalizadorArray)
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestProcesadorCadenas))
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestIntegracion))
    
    # Ejecutar pruebas
    runner = unittest.TextTestRunner(verbosity=2)
    resultado = runner.run(suite)
    
    # Mostrar resumen
    print("\n" + "=" * 70)
    print("📊 RESUMEN DE PRUEBAS")
    print("=" * 70)
    print(f"  ✅ Pruebas exitosas: {resultado.testsRun - len(resultado.failures) - len(resultado.errors)}")
    print(f"  ❌ Fallos: {len(resultado.failures)}")
    print(f"  ⚠️ Errores: {len(resultado.errors)}")
    
    if resultado.wasSuccessful():
        print("🎉 ¡TODAS LAS PRUEBAS PASARON EXITOSAMENTE!")
    else:
        print("❌ Algunas pruebas fallaron. Revisa los detalles anteriores.")


if __name__ == '__main__':
    # Ejecutar todas las pruebas
    ejecutar_todas_las_pruebas()
    
    # O ejecutar pruebas individuales
    # unittest.main()