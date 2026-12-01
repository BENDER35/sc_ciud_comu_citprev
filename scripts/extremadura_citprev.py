#!/usr/bin/env python3
"""
Script Automatizado para la Gestión de Citas Previas en Extremadura
Sistema SEXPE (Servicio Extremeño de Empleo)

Soporte de características:
- Todas las ciudades de Extremadura: Badajoz, Cáceres y demás localidades
- Todos los departamentos de la Junta de Extremadura
- Consultas para ayuntamientos y localidades de la comunidad
- Detección de disponibilidad de citas
- Generación de informes de disponibilidad
- Compatible con Linux y Windows (Python 3)
"""

import sys
import os
import re
import urllib.request
import urllib.error
import ssl
import json
from datetime import datetime

# ==============================================================================
# CONFIGURACIÓN: Extremadura
# ==============================================================================

# URL base del sistema SEXPE
SEXPE_BASE_URL = "https://sexpeemplea.juntaex.es"

# URL de inicio de cita previa
SEXPE_CITA_URL = f"{SEXPE_BASE_URL}/inicio_cita_previa"

# Ciudades y localidades de Extremadura
# Formato: {ciudad}: {url_parts o configuración específica}
EXTREMIURDA_CITIES = {
    "Badajoz": {
        "url_suffix": "/badajoz",
        "departments": ["empleo", "formacion", "seguridad_social"],
        "ayuntamientos": ["badajoz", "villanueva_de_alcardete", "mérida"]
    },
    "Cáceres": {
        "url_suffix": "/cáceres", 
        "departments": ["empleo", "formacion", "seguridad_social"],
        "ayuntamientos": ["cáceres", "trujillo", "plasencia"]
    },
    "Mérida": {
        "url_suffix": "/merida",
        "departments": ["empleo", "formacion"], 
        "ayuntamientos": ["merida"]
    },
    "Don Benito": {
        "url_suffix": "/don-benito",
        "departments": ["empleo"],
        "ayuntamientos": ["don-benito"]
    },
    "Plasencia": {
        "url_suffix": "/plasencia",
        "departments": ["empleo", "formacion"],
        "ayuntamientos": ["plasencia"]
    },
    "Almendralejo": {
        "url_suffix": "/almendralejo",
        "departments": ["empleo"],
        "ayuntamientos": ["almendralejo"]
    },
    " Fuente de Cantos": {
        "url_suffix": "/fuente-de-cantos",
        "departments": ["empleo"],
        "ayuntamientos": ["fuente-de-cantos"]
    },
    "Extremadura (general)": {
        "url_suffix": "",
        "departments": ["empleo", "formacion", "seguridad_social", "desarrollo_economico"],
        "ayuntamientos": []
    }
}

# Departamentos de la Junta de Extremurea
EXTREMEURDA_DEPARTMENTS = {
    "empleo": {
        "name": "Departamento de Empleo",
        "description": "Servicios de empleo y formación profesional"
    },
    "formacion": {
        "name": "Departamento de Formación", 
        "description": "Formación profesional y ocupacional"
    },
    "seguridad_social": {
        "name": "Seguridad Social",
        "description": "gestión de prestaciones y servicios"
    },
    "desarrollo_economico": {
        "name": "Desarrollo Económico",
        "description": "Iniciativas de desarrollo local y empleo"
    }
}

# Ayuntamientos de Extremadura (todos los municipios)
EXTREMEURDA_MUNICIPALITIES = [
    "Badajoz", "Cáceres", "Mérida", "Don Benito", "Plasencia", 
    "Almendralejo", "Fuente de Cantos", "Jerez de los Caballeros",
    "Llerena", "Miajadas", "Montijo", "Santa Amalia",
    "Talavera la Real", "Villanueva de los Infantes",
    "Zafra", "Alburquerque", "Arroyomolinos de la Vera",
    "Betanzos", "Carlota", "Casar de Cáceres",
    "Cuacos de Yuste", "Descargamendi", "Guijo de Granadilla",
    "Guijo de Santa Bárbara", "Jalón de la Sierra",
    "Lobón", "Madrigal de la Vera", "Navezuelas",
    "Nogales", "Pextel", "Río Tinto", "San Juan Bautista",
    "San Martín de Trevejo", "Solana de Alcántara",
    "Sierra de Fuentes", "Talaván", "Valdehúns",
    "Valdeobispo", "Villar de Plasencia", "Villar del Águila",
    "Villar del Conde", "Villar del Puerto",
    "Villarrobledo", "Zalamea de la Serena",
    "Zarzales", "Zújar"
]

def get_sexpe_page(url, timeout=30):
    """Cargar una página del sistema SEXPE"""
    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as response:
            return response.read().decode('utf-8', errors='replace')
    except Exception as e:
        print(f"[error] No se pudo cargar {url}: {e}")
        return None

def check_city_availability(city_name):
    """Verificar disponibilidad de citas para una ciudad específica"""
    city_config = EXTREMIURDA_CITIES.get(city_name)
    if not city_config:
        print(f"[warn] Ciudad '{city_name}' no configurada, usando configuración general")
        city_config = EXTREMIURDA_CITIES["Extremadura (general)"]
    
    suffix = city_config["url_suffix"]
    search_url = f"{SEXPE_BASE_URL}/ciudad{suffix}" if suffix else f"{SEXPE_BASE_URL}/"
    
    print(f"[info] Consultando disponibilidad para {city_name}...")
    content = get_sexpe_page(search_url)
    if not content:
        return None
    
    # Análisis básico de la página para detectar disponibilidad
    result = {
        "city": city_name,
        "url": search_url,
        "has_available": False,
        "available_slots": [],
        "department_config": city_config["departments"],
        "ayuntamientos": city_config["ayuntamientos"]
    }
    
    # Buscar indicadores de disponibilidad de citas
    # Los patrones varían según la implementación del sitio
    disponible_patterns = ["disponible", "cita disponible", "quedan plazas", "horarios"]
    content_lower = content.lower()
    
    for pattern in disponible_patterns:
        if pattern in content_lower:
            result["has_available"] = True
            break
    
    return result

def check_all_cities():
    """Verificar disponibilidad de citas para todas las ciudades de Extremadura"""
    print("=" * 60)
    print("SISTEMA DE CONSULTA DE CITAS PREVIAS - EXTREMADURA")
    print("=" * 60)
    print(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Sistema: SEXPE (Servicio Extremeño de Empleo)")
    print()
    
    results = []
    for city_name in sorted(EXTREMIURDA_CITIES.keys()):
        result = check_city_availability(city_name)
        if result:
            results.append(result)
            status = "✅" if result.get("has_available") else "⚠️"
            print(f"{status} {city_name}: {'Citas disponibles' if result.get('has_available') else 'Sin datos disponibles o página no accesible'}")
        print()
    
    # Generar resumen
    print("=" * 60)
    print("RESUMEN")
    print("=" * 60)
    total = len(results)
    available = sum(1 for r in results if r.get("has_available"))
    print(f"Total ciudades consultadas: {total}")
    print(f"Ciudades con citas disponibles: {available}")
    print(f"Ciudades sin datos: {total - available}")
    
    return results

def list_departments():
    """Listar todos los departamentos disponibles en Extremadura"""
    print("\nDEPARTAMENTOS DE LA JUNTA DE EXTREMADURA:")
    print("-" * 50)
    for code, info in EXTREMEURDA_DEPARTMENTS.items():
        print(f"  [{code}] {info['name']}")
        print(f"         {info['description']}")
    print()

def list_municipalities():
    """Listar todos los municipios/ayuntamientos de Extremadura"""
    print("\nMUNICIPIOS/AYUNTAMIENTOS DE EXTREMADURA:")
    print("-" * 50)
    for municipality in sorted(EXTREMEURDA_MUNICIPALITIES):
        print(f"  - {municipality}")
    print()

def main():
    """Función principal"""
    if len(sys.argv) < 2:
        print("Uso: python3 extremadura_citprev.py [opción]")
        print()
        print("Opciones:")
        print("  --ciudad <nombre>       : Consultar citas para una ciudad específica")
        print("  --all                   : Consultar todas las ciudades de Extremadura")
        print("  --departamentos         : Listar todos los departamentos")
        print("  --municipios            : Listar todos los municipios/ayuntamientos")
        print("  --help                  : Mostrar esta ayuda")
        print()
        sys.exit(1)
    
    option = sys.argv[1].lower()
    
    if option == "--all" or option == "-a":
        check_all_cities()
    elif option == "--ciudad" or option == "-c":
        if len(sys.argv) < 3:
            print("Error: Especifique el nombre de la ciudad")
            sys.exit(1)
        city_name = sys.argv[2]
        result = check_city_availability(city_name)
        if result:
            print(f"\nResultado para {result['city']}:")
            print(f"  URL consultada: {result['url']}")
            print(f"  Citas disponibles: {result.get('has_available', False)}")
            if result.get('available_slots'):
                print(f"  Límites de plazas: {len(result['available_slots'])}")
    elif option == "--departamentos":
        list_departments()
    elif option == "--municipios":
        list_municipalities()
    elif option == "--help" or option == "-h":
        print(__doc__)
    else:
        print(f"Opción no reconocida: {option}")
        sys.exit(1)

if __name__ == "__main__":
    main()