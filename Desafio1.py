import json
from typing import List, Any, Dict
import time


class EliminadorDuplicados:
    """
    Clase principal para eliminar duplicados de arrays
    """
    
    def __init__(self):
        self.estadisticas = {
            'total_procesados': 0,
            'total_duplicados_eliminados': 0
        }
    
    def eliminar_duplicados(self, array: List[Any]) -> List[Any]:
        """
        Elimina duplicados manteniendo el orden original
        Complejidad: O(n)
        """
        vistos = set()
        resultado = []
        
        for elemento in array:
            if elemento not in vistos:
                vistos.add(elemento)
                resultado.append(elemento)
        
        return resultado
    
    def procesar_y_mostrar(self, array: List[Any]) -> Dict:
        """Procesa el array y retorna estadísticas"""
        inicio = time.time()
        resultado = self.eliminar_duplicados(array)
        tiempo = time.time() - inicio
        
        duplicados_eliminados = len(array) - len(resultado)
        
        self.estadisticas['total_procesados'] += len(array)
        self.estadisticas['total_duplicados_eliminados'] += duplicados_eliminados
        
        return {
            'original': array,
            'resultado': resultado,
            'tamano_original': len(array),
            'tamano_resultado': len(resultado),
            'duplicados_eliminados': duplicados_eliminados,
            'tiempo_ejecucion': f"{tiempo:.6f}s"
        }


def cargar_desde_json():
    """Carga datos de prueba desde el archivo Desafio1.json"""
    try:
        with open('Desafio1.json', 'r', encoding='utf-8') as archivo:
            datos = json.load(archivo)
            return datos.get('arrays_prueba', [])
    except FileNotFoundError:
        print("⚠️  Archivo Desafio1.json no encontrado. Usando arrays por defecto.")
        return [
            [1, 2, 2, 3, 4, 4, 5],
            ['a', 'b', 'a', 'c', 'b', 'd'],
            [1.5, 2.3, 1.5, 3.7, 2.3]
        ]
    except json.JSONDecodeError:
        print("❌ Error: Archivo JSON inválido.")
        return []


def programa_principal():
    """Función principal del programa"""
    eliminador = EliminadorDuplicados()
    
    print("=" * 60)
    print("🚀 DESAFÍO 1: ELIMINADOR DE DUPLICADOS")
    print("=" * 60)
    
    while True:
        print("\n📌 MENÚ")
        print("  1. Ejecutar con arrays del archivo JSON")
        print("  2. Ingresar array manualmente")
        print("  3. Ver estadísticas")
        print("  4. Salir")
        
        opcion = input("\n➡️  Selecciona una opción (1-4): ")
        
        if opcion == '1':
            arrays = cargar_desde_json()
            if arrays:
                print("\n📊 Ejecutando pruebas...")
                for i, array in enumerate(arrays, 1):
                    print(f"\n🔹 Prueba {i}:")
                    print(f"  Original: {array}")
                    resultado = eliminador.procesar_y_mostrar(array)
                    print(f"  Sin duplicados: {resultado['resultado']}")
                    print(f"  Eliminados: {resultado['duplicados_eliminados']}")
                    print(f"  Tiempo: {resultado['tiempo_ejecucion']}")
        
        elif opcion == '2':
            entrada = input("\nIngresa elementos separados por comas: ")
            try:
                elementos = []
                for x in entrada.split(','):
                    x = x.strip()
                    try:
                        elementos.append(int(x) if x.isdigit() else float(x))
                    except ValueError:
                        elementos.append(x)
                
                print("\n📊 Procesando...")
                resultado = eliminador.procesar_y_mostrar(elementos)
                print(f"\n✅ Resultado:")
                print(f"  Original: {resultado['original']}")
                print(f"  Sin duplicados: {resultado['resultado']}")
                print(f"  Duplicados eliminados: {resultado['duplicados_eliminados']}")
                
            except Exception as e:
                print(f"❌ Error: {e}")
        
        elif opcion == '3':
            print("\n📊 ESTADÍSTICAS GLOBALES:")
            print(f"  Total elementos procesados: {eliminador.estadisticas['total_procesados']}")
            print(f"  Total duplicados eliminados: {eliminador.estadisticas['total_duplicados_eliminados']}")
            if eliminador.estadisticas['total_procesados'] > 0:
                ratio = (eliminador.estadisticas['total_duplicados_eliminados'] / 
                        eliminador.estadisticas['total_procesados'] * 100)
                print(f"  Porcentaje de duplicados: {ratio:.2f}%")
        
        elif opcion == '4':
            print("\n👋 ¡Hasta luego!")
            break
        
        else:
            print("❌ Opción inválida")


if __name__ == "__main__":
    programa_principal()