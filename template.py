import subprocess
import json

def scrape_noticias_mujer(keywords, fecha_inicio, fecha_fin, output_file):
    """
    Ejecuta YAMS para scrapear noticias sobre mujeres en Arequipa
    
    Args:
        keywords: Lista de palabras clave
        fecha_inicio: Fecha inicio (YYYY-MM-DD)
        fecha_fin: Fecha fin (YYYY-MM-DD)
        output_file: Nombre del archivo de salida
    """
    # Construir comando base
    cmd = [
        "yams", "start", "newspaper", "diariocorreo",
        "-o", output_file,
        "-s", fecha_inicio,
        "-t", fecha_fin
    ]
    
    # Agregar keywords
    for kw in keywords:
        cmd.extend(["-k", kw])
    
    # Ejecutar scraping
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        print(f"Scraping completado. Archivo: {output_file}.json")
        return cargar_resultados(f"{output_file}.json")
    else:
        print(f"Error: {result.stderr}")
        return None

def cargar_resultados(archivo):
    """Carga los resultados del scraping desde archivo JSON"""
    with open(archivo, 'r', encoding='utf-8') as f:
        return json.load(f)

# Ejemplo de uso
noticias = scrape_noticias_mujer(
    keywords=["mujer", "emprendedora", "violencia", "feminicidio", "arequipa"],
    fecha_inicio="2026-01-01",
    fecha_fin="2026-03-24",
    output_file="noticias_mujer_arequipa"
)

# Procesar resultados
if noticias:
    print(f"Total de noticias encontradas: {len(noticias)}")
    for noticia in noticias[:5]:
        print(f"- {noticia.get('title', 'Sin título')}")