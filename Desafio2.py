import json
import re
import time
from typing import Union, Tuple, Dict, List
import unicodedata


class VerificadorPalindromo:
    """
    Clase principal para verificar palíndromos
    """
    
    def __init__(self):
        self.estadisticas = {
            'total_verificados': 0,
            'total_palindromos': 0,
            'tiempo_total': 0.0
        }
    
    def verificar(self, texto: Union[str, int, float]) -> Tuple[bool, Dict]:
        """
        Verifica si el texto es un palíndromo
        """
        inicio = time.time()
        
        # Limpiar texto
        texto_str = self._limpiar_texto(str(texto))
        
        # Verificar con slicing (más rápido)
        es_palindromo = texto_str == texto_str[::-1]
        
        tiempo = time.time() - inicio
        self._actualizar_estadisticas(es_palindromo, tiempo)
        
        return es_palindromo, {
            'texto_limpio': texto_str,
            'tiempo': f"{tiempo:.6f}s",
            'longitud': len(texto_str)
        }
    
    def _limpiar_texto(self, texto: str) -> str:
        """Limpia el texto eliminando espacios, acentos y caracteres especiales"""
        texto = texto.lower()
        texto = unicodedata.normalize('NFKD', texto)
        texto = ''.join(c for c in texto if not unicodedata.combining(c))
        texto = re.sub(r'[^a-z0-9]', '', texto)
        return texto
    
    def _actualizar_estadisticas(self, es_palindromo: bool, tiempo: float):
        """Actualiza las estadísticas globales"""
        self.estadisticas['total_verificados'] += 1
        if es_palindromo:
            self.estadisticas['total_palindromos'] += 1
        self.estadisticas['tiempo_total'] += tiempo
    
    def verificar_multiple(self, textos: List[Union[str, int, float]]) -> List[Dict]:
        """Verifica múltiples textos"""
        resultados = []
        for texto in textos:
            es_pal, stats = self.verificar(texto)
            resultados.append({
                'texto_original': texto,
                'es_palindromo': es_pal,
                'estadisticas': stats
            })
        return resultados


def cargar_desde_json():
    """Carga datos de prueba desde el archivo Desafio2.json"""
    try:
        with open('Desafio2.json', 'r', encoding='utf-8') as archivo:
            datos = json.load(archivo)
            return datos.get('textos_prueba', [])
    except FileNotFoundError:
        print("⚠️  Archivo Desafio2.json no encontrado. Usando textos por defecto.")
        return [
            "anita lava la tina",
            "reconocer",
            "hola",
            "12321",
            "python"
        ]
    except json.JSONDecodeError:
        print("❌ Error: Archivo JSON inválido.")
        return []


def programa_principal():
    """Función principal del programa"""
    verificador = VerificadorPalindromo()
    
    print("=" * 60)
    print("🔄 DESAFÍO 2: VERIFICADOR DE PALÍNDROMOS")
    print("=" * 60)
    
    while True:
        print("\n📌 MENÚ")
        print("  1. Ejecutar con textos del archivo JSON")
        print("  2. Verificar un texto manualmente")
        print("  3. Ver estadísticas")
        print("  4. Salir")
        
        opcion = input("\n➡️  Selecciona una opción (1-4): ")
        
        if opcion == '1':
            textos = cargar_desde_json()
            if textos:
                print("\n📊 Ejecutando pruebas...")
                for texto in textos:
                    es_pal, stats = verificador.verificar(texto)
                    icono = "✅" if es_pal else "❌"
                    print(f"\n{icono} '{texto}'")
                    print(f"  → Es palíndromo: {es_pal}")
                    print(f"  → Texto limpio: '{stats['texto_limpio']}'")
                    print(f"  → Tiempo: {stats['tiempo']}")
        
        elif opcion == '2':
            texto = input("\nIngresa el texto o número a verificar: ")
            print("\n🔍 Verificando...")
            es_pal, stats = verificador.verificar(texto)
            
            print(f"\n✅ Resultado:")
            print(f"  Texto: '{texto}'")
            print(f"  ¿Es palíndromo? {es_pal}")
            print(f"  Texto limpio: '{stats['texto_limpio']}'")
            print(f"  Tiempo: {stats['tiempo']}")
        
        elif opcion == '3':
            print("\n📊 ESTADÍSTICAS GLOBALES:")
            print(f"  Total verificados: {verificador.estadisticas['total_verificados']}")
            print(f"  Total palíndromos: {verificador.estadisticas['total_palindromos']}")
            if verificador.estadisticas['total_verificados'] > 0:
                porcentaje = (verificador.estadisticas['total_palindromos'] / 
                            verificador.estadisticas['total_verificados'] * 100)
                print(f"  Porcentaje de palíndromos: {porcentaje:.2f}%")
            print(f"  Tiempo total: {verificador.estadisticas['tiempo_total']:.6f}s")
        
        elif opcion == '4':
            print("\n👋 ¡Hasta luego!")
            break
        
        else:
            print("❌ Opción inválida")


if __name__ == "__main__":
    programa_principal()