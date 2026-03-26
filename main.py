import yaml
import os
import sys
from scraper import ejecutar_scraping
from analizador import procesar_noticias
from database import guardar_en_db

# Forzar utf-8 en la salida de consola de Windows para evitar errores de charmap
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

def asegurar_dependencias_nlp():
    """Descarga los diccionarios de NLTK que usan los parsers como YAMS."""
    try:
        import nltk
        nltk.download('stopwords', quiet=True)
        nltk.download('punkt', quiet=True)
        nltk.download('punkt_tab', quiet=True)
    except Exception:
        pass

def main():
    asegurar_dependencias_nlp()
    
    print("=========================================================")
    print("=  SCRAPING MÚLTIPLE PARA ARTÍCULO (AREQUIPA 2026)      =")
    print("=========================================================\n")
    
    config_file = "configuracion.yaml"
    
    # 1. Archivo de configuración por defecto si no existe
    if not os.path.exists(config_file):
        print("[!] No se encontró configuracion.yaml. Creando el template por defecto...")
        configuracion = {
            "scraping": {
                "fuentes": ["diariocorreo", "elcomercio", "peru21"], 
                "fecha_inicio": "2026-01-01",
                "fecha_fin": "2026-03-24",
                "keywords": [
                    "mujer", "ingeniera", "sistemas", "tecnología", 
                    "sostenibilidad", "liderazgo", "ética", "arequipa"
                ],
                "archivo_intermedio": "datos_crudos_arequipa"
            },
            "analisis": {
                "archivo_resultados": "resultados_articulo.yaml",
                "base_datos": "noticias_articulos.db"
            }
        }
        with open(config_file, 'w', encoding='utf-8') as f:
            yaml.dump(configuracion, f, allow_unicode=True, default_flow_style=False, sort_keys=False)
            
    # Leer el YAML de configuración
    print(f"[*] Cargando configuración desde {config_file}...")
    with open(config_file, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
        
    cfg_scrap = config["scraping"]
    cfg_analisis = config["analisis"]
    
    # Compatibilidad por si en el archivo aún dice "fuente" (singular) en vez de "fuentes"
    fuentes_lista = cfg_scrap.get("fuentes", [])
    if not fuentes_lista and "fuente" in cfg_scrap:
        fuentes_lista = [cfg_scrap["fuente"]]
    elif not fuentes_lista:
        fuentes_lista = ["diariocorreo", "elcomercio", "peru21"]
    
    # 2. Paso de Extracción múltiple (YAMS)
    print("\n--- PASO 1: EXTRACCIÓN (MÚLTIPLES PERIÓDICOS) ---")
    todas_las_noticias = []
    
    for fuente in fuentes_lista:
        # Generar nombre de archivo único para no chocar datos
        nombre_intermedio = f"{cfg_scrap.get('archivo_intermedio', 'temp')}_{fuente}"
        
        datos = ejecutar_scraping(
            fuente=fuente,
            keywords=cfg_scrap.get("keywords", []),
            inicio=cfg_scrap.get("fecha_inicio", "2026-01-01"),
            fin=cfg_scrap.get("fecha_fin", "2026-03-24"),
            output_name=nombre_intermedio,
            exact_match=cfg_scrap.get("exact_match", False)
        )
        
        # Etiquetar cada noticia para saber de dónde proviene y agregarla al listado maestro
        for d in datos:
            d["fuente"] = fuente
            todas_las_noticias.append(d)
    
    # 3. Paso de Almacenamiento en DB
    print("\n--- PASO 2: ALMACENAMIENTO (BASE DE DATOS Y SQL) ---")
    if todas_las_noticias:
        nombre_db = cfg_analisis.get("base_datos", "noticias_articulos.db")
        guardar_en_db(todas_las_noticias, db_path=nombre_db)
    else:
        print("[-] No se descargaron noticias para agregar a la base de datos.")
    
    # 4. Paso de Análisis Analítico de Texto
    print("\n--- PASO 3: ANÁLISIS SINTÉTICO ---")
    if todas_las_noticias:
        procesar_noticias(todas_las_noticias, cfg_analisis.get("archivo_resultados", "resultados_articulo.yaml"))
    else:
        print("[-] Finalizado sin datos para analizar. Asegúrate de que las fechas sean correctas.")

if __name__ == "__main__":
    main()
