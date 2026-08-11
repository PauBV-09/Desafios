"""
Desafío 3: Encontrar Máximo/Mínimo y Longitud de Cadena sin Funciones Integradas
Archivo: Desafio3.py
Descripción: 
  - Encuentra el valor máximo o mínimo en un array sin usar max() o min()
  - Determina la longitud de una cadena sin usar len()
"""

import json
import time
from typing import List, Union, Tuple, Dict, Any


class AnalizadorArray:
    """
    Clase para analizar arrays sin usar funciones integradas
    """
    
    def __init__(self):
        self.estadisticas = {
            'total_arrays_procesados': 0,
            'total_cadenas_procesadas': 0,
            'tiempo_total': 0.0
        }
    
    def encontrar_maximo(self, array: List[Union[int, float]]) -> Union[int, float, None]:
        """
        Encuentra el valor máximo en un array sin usar max()
        
        Args:
            array: Lista de números
            
        Returns:
            El valor máximo o None si el array está vacío
            
        Complejidad: O(n)
        """
        if not array:
            return None
        
        maximo = array[0]
        for elemento in array:
            if elemento > maximo:
                maximo = elemento
        
        return maximo
    
    def encontrar_minimo(self, array: List[Union[int, float]]) -> Union[int, float, None]:
        """
        Encuentra el valor mínimo en un array sin usar min()
        
        Args:
            array: Lista de números
            
        Returns:
            El valor mínimo o None si el array está vacío
            
        Complejidad: O(n)
        """
        if not array:
            return None
        
        minimo = array[0]
        for elemento in array:
            if elemento < minimo:
                minimo = elemento
        
        return minimo
    
    def encontrar_maximo_minimo(self, array: List[Union[int, float]]) -> Dict:
        """
        Encuentra ambos, máximo y mínimo, en una sola pasada
        
        Args:
            array: Lista de números
            
        Returns:
            Diccionario con máximo, mínimo y estadísticas
        """
        inicio = tiempo = time.time()
        
        if not array:
            return {
                'maximo': None,
                'minimo': None,
                'tamano': 0,
                'tiempo': f"{time.time() - inicio:.6f}s"
            }
        
        maximo = minimo = array[0]
        
        for elemento in array:
            if elemento > maximo:
                maximo = elemento
            if elemento < minimo:
                minimo = elemento
        
        tiempo = time.time() - inicio
        self.estadisticas['total_arrays_procesados'] += 1
        self.estadisticas['tiempo_total'] += tiempo
        
        return {
            'maximo': maximo,
            'minimo': minimo,
            'tamano': len(array),
            'tiempo': f"{tiempo:.6f}s"
        }
    
    def longitud_cadena(self, texto: str) -> int:
        """
        Calcula la longitud de una cadena sin usar len()
        
        Args:
            texto: String a analizar
            
        Returns:
            Longitud de la cadena
            
        Complejidad: O(n)
        """
        if texto is None:
            return 0
        
        contador = 0
        for _ in texto:
            contador += 1
        
        self.estadisticas['total_cadenas_procesadas'] += 1
        return contador
    
    def analizar_array_completo(self, array: List[Union[int, float]]) -> Dict:
        """
        Analiza un array completo: máximo, mínimo y estadísticas
        
        Args:
            array: Lista de números
            
        Returns:
            Diccionario con todos los resultados
        """
        inicio = time.time()
        
        resultado = self.encontrar_maximo_minimo(array)
        resultado['array_original'] = array
        
        # Calcular suma sin usar sum()
        suma = 0
        for elemento in array:
            suma += elemento
        
        resultado['suma'] = suma
        resultado['promedio'] = suma / len(array) if array else 0
        
        # Calcular rango (máximo - mínimo)
        if resultado['maximo'] is not None and resultado['minimo'] is not None:
            resultado['rango'] = resultado['maximo'] - resultado['minimo']
        else:
            resultado['rango'] = None
        
        resultado['tiempo_total'] = f"{time.time() - inicio:.6f}s"
        
        return resultado


class ProcesadorCadenas:
    """
    Clase para procesar cadenas sin usar funciones integradas
    """
    
    @staticmethod
    def longitud_cadena(texto: str) -> int:
        """
        Calcula la longitud de una cadena sin usar len()
        """
        contador = 0
        for _ in texto:
            contador += 1
        return contador
    
    @staticmethod
    def esta_vacia(texto: str) -> bool:
        """
        Verifica si una cadena está vacía sin usar len()
        """
        for _ in texto:
            return False
        return True
    
    @staticmethod
    def contar_caracteres(texto: str, caracter: str) -> int:
        """
        Cuenta cuántas veces aparece un caracter sin usar count()
        """
        contador = 0
        for c in texto:
            if c == caracter:
                contador += 1
        return contador


def cargar_desde_json():
    """Carga datos de prueba desde el archivo Desafio3.json"""
    try:
        with open('Desafio3.json', 'r', encoding='utf-8') as archivo:
            datos = json.load(archivo)
            return datos
    except FileNotFoundError:
        print("⚠️  Archivo Desafio3.json no encontrado. Usando datos por defecto.")
        return {
            'arrays_prueba': [
                [1, 2, 3, 4, 5],
                [10, 5, 8, 3, 12, 7],
                [-5, -2, -8, -1, -3],
                [3.14, 2.71, 1.41, 1.73],
                [100, 200, 150, 50, 75]
            ],
            'cadenas_prueba': [
                "Hola mundo",
                "Python",
                "",
                "   ",
                "¡Hola! ¿Cómo estás?"
            ]
        }
    except json.JSONDecodeError:
        print("❌ Error: Archivo JSON inválido.")
        return {}


def programa_principal():
    """Función principal del programa"""
    analizador = AnalizadorArray()
    procesador = ProcesadorCadenas()
    
    print("=" * 70)
    print("🔍 DESAFÍO 3: MÁX/MÍN Y LONGITUD SIN FUNCIONES INTEGRADAS")
    print("=" * 70)
    print("\n💡 Objetivo: Encontrar máximo/mínimo sin max()/min()")
    print("   y longitud de cadena sin len()")
    
    while True:
        print("\n📌 MENÚ PRINCIPAL")
        print("  1. Encontrar máximo y mínimo de un array")
        print("  2. Calcular longitud de una cadena")
        print("  3. Ejecutar pruebas con archivo JSON")
        print("  4. Ver estadísticas")
        print("  5. Salir")
        
        opcion = input("\n➡️  Selecciona una opción (1-5): ")
        
        if opcion == '1':
            print("\n--- ENCONTRAR MÁXIMO Y MÍNIMO ---")
            entrada = input("Ingresa números separados por comas: ")
            
            try:
                array = [float(x.strip()) if '.' in x.strip() else int(x.strip()) 
                        for x in entrada.split(',')]
                
                print("\n🔍 Analizando array...")
                resultado = analizador.analizar_array_completo(array)
                
                print(f"\n✅ RESULTADOS:")
                print(f"  Array: {resultado['array_original']}")
                print(f"  📈 Máximo: {resultado['maximo']}")
                print(f"  📉 Mínimo: {resultado['minimo']}")
                print(f"  📊 Suma: {resultado['suma']}")
                print(f"  📊 Promedio: {resultado['promedio']:.2f}")
                print(f"  📊 Rango: {resultado['rango']}")
                print(f"  📏 Tamaño: {resultado['tamano']}")
                print(f"  ⏱️ Tiempo: {resultado['tiempo_total']}")
                
            except ValueError as e:
                print(f"❌ Error: {e}. Por favor ingresa solo números.")
            except Exception as e:
                print(f"❌ Error inesperado: {e}")
        
        elif opcion == '2':
            print("\n--- CALCULAR LONGITUD DE CADENA ---")
            texto = input("Ingresa una cadena de texto: ")
            
            print("\n🔍 Calculando longitud...")
            longitud = procesador.longitud_cadena(texto)
            esta_vacia = procesador.esta_vacia(texto)
            
            print(f"\n✅ RESULTADOS:")
            print(f"  📝 Texto: '{texto}'")
            print(f"  📏 Longitud: {longitud} caracteres")
            print(f"  🟢 ¿Está vacía?: {esta_vacia}")
            
            # Contar caracteres específicos (bonus)
            if not esta_vacia:
                caracter = input("\nIngresa un caracter para contar (opcional): ")
                if len(caracter) == 1:
                    conteo = procesador.contar_caracteres(texto, caracter)
                    print(f"  📊 El caracter '{caracter}' aparece {conteo} veces")
        
        elif opcion == '3':
            print("\n--- EJECUTANDO PRUEBAS DESDE JSON ---")
            datos = cargar_desde_json()
            
            if datos:
                # Probar arrays
                print("\n📊 PRUEBAS CON ARRAYS:")
                arrays = datos.get('arrays_prueba', [])
                for i, array in enumerate(arrays, 1):
                    print(f"\n🔹 Array {i}: {array}")
                    resultado = analizador.analizar_array_completo(array)
                    print(f"  Máximo: {resultado['maximo']}")
                    print(f"  Mínimo: {resultado['minimo']}")
                    print(f"  Tamaño: {resultado['tamano']}")
                    print(f"  Promedio: {resultado['promedio']:.2f}")
                
                # Probar cadenas
                print("\n📝 PRUEBAS CON CADENAS:")
                cadenas = datos.get('cadenas_prueba', [])
                for i, texto in enumerate(cadenas, 1):
                    print(f"\n🔹 Cadena {i}: '{texto}'")
                    longitud = procesador.longitud_cadena(texto)
                    esta_vacia = procesador.esta_vacia(texto)
                    print(f"  Longitud: {longitud}")
                    print(f"  ¿Está vacía?: {esta_vacia}")
        
        elif opcion == '4':
            print("\n📊 ESTADÍSTICAS GLOBALES:")
            print(f"  Arrays procesados: {analizador.estadisticas['total_arrays_procesados']}")
            print(f"  Cadenas procesadas: {analizador.estadisticas['total_cadenas_procesadas']}")
            print(f"  Tiempo total: {analizador.estadisticas['tiempo_total']:.6f}s")
            
            if analizador.estadisticas['total_arrays_procesados'] > 0:
                promedio = (analizador.estadisticas['tiempo_total'] / 
                           analizador.estadisticas['total_arrays_procesados'])
                print(f"  Tiempo promedio por array: {promedio:.6f}s")
        
        elif opcion == '5':
            print("\n👋 ¡Hasta luego! Gracias por usar el programa.")
            break
        
        else:
            print("❌ Opción inválida. Intenta de nuevo.")


def demostracion_completa():
    """
    Función de demostración que muestra todas las funcionalidades
    """
    print("\n" + "=" * 70)
    print("🎯 DEMOSTRACIÓN COMPLETA DEL DESAFÍO 3")
    print("=" * 70)
    
    analizador = AnalizadorArray()
    procesador = ProcesadorCadenas()
    
    # Demostración con arrays
    print("\n📊 EJEMPLO CON ARRAYS:")
    array_ejemplo = [3, 7, 1, 9, 4, 6, 2, 8, 5]
    print(f"Array: {array_ejemplo}")
    
    maximo = analizador.encontrar_maximo(array_ejemplo)
    minimo = analizador.encontrar_minimo(array_ejemplo)
    
    print(f"  📈 Máximo: {maximo}")
    print(f"  📉 Mínimo: {minimo}")
    print(f"  ✅ Verificación: max() = {max(array_ejemplo)}, min() = {min(array_ejemplo)}")
    
    # Demostración con cadenas
    print("\n📝 EJEMPLO CON CADENAS:")
    cadena_ejemplo = "Python es increíble"
    print(f"Cadena: '{cadena_ejemplo}'")
    
    longitud = procesador.longitud_cadena(cadena_ejemplo)
    print(f"  📏 Longitud: {longitud}")
    print(f"  ✅ Verificación: len() = {len(cadena_ejemplo)}")
    
    # Demostración de conteo de caracteres
    caracter = 'e'
    conteo = procesador.contar_caracteres(cadena_ejemplo, caracter)
    print(f"  📊 El caracter '{caracter}' aparece {conteo} veces")


if __name__ == "__main__":
    # Ejecutar demostración rápida
    demostracion_completa()
    
    # Ejecutar programa principal
    programa_principal()