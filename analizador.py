import yaml
from collections import Counter

def procesar_noticias(noticias, archivo_salida_yaml):
    """
    Analiza y categoriza las noticias en base al enfoque del artículo.
    Genera un archivo YAML con los resultados y métricas para ser citado.
    """
    if not noticias:
        print("[-] No hay noticias para procesar.")
        return
        
    print("[*] Generando estadísticas y resúmenes para el artículo...")
    
    # Textos agrupados
    palabras_tech = ["ingenier", "tecnolog", "sistemas", "software", "stem", "ciencia", "código"]
    palabras_sostenibilidad = ["sostenib", "étic", "etic", "sociedad", "desarrollo", "comunidad", "impacto", "ambiental"]
    palabras_roles = ["rol", "lider", "liderazgo", "gerent", "directora", "jefa", "dirig"]

    menciones_ingenieria_y_tecnologia = 0
    menciones_sostenibilidad_y_etica = 0
    menciones_roles_de_liderazgo = 0
    titulares_destacados_para_citar = []
    
    for n in noticias:
        # Algunos scrapers guardan 'title', 'content', 'link', 'date'
        titulo = n.get('title', '').lower()
        # Si el scraper usó 'text', 'body' o 'content', nos aseguramos:
        contenido = (n.get('content', '') or n.get('text', '') or n.get('body', '')).lower()
        
        texto_completo = f"{titulo} {contenido}"
        
        # Búsqueda de frecuencias
        es_tech = any(p in texto_completo for p in palabras_tech)
        es_sost = any(p in texto_completo for p in palabras_sostenibilidad)
        es_rol = any(p in texto_completo for p in palabras_roles)
        
        if es_tech: menciones_ingenieria_y_tecnologia += 1
        if es_sost: menciones_sostenibilidad_y_etica += 1
        if es_rol: menciones_roles_de_liderazgo += 1
            
        # Extraer noticias jugosas para usar en el artículo
        if (es_tech and es_rol) or es_sost:
            if len(titulares_destacados_para_citar) < 7:
                titulares_destacados_para_citar.append({
                    "titulo": n.get('title', 'Sin título'),
                    "enlace_o_fuente": n.get('link', 'Referencia manual'),
                    "fecha": n.get('date', 'Fecha no disponible')
                })
    
    total = len(noticias)
    porcentaje_tech = round((menciones_ingenieria_y_tecnologia / total) * 100, 1) if total > 0 else 0
    
    # -----------------------------
    # INSIGHTS AUTORA (Ingeniería de Sistemas)
    # -----------------------------
    reflexion = f"Como Ingeniera de Sistemas, analizar estos datos revela que solo el {porcentaje_tech}% de artículos relacionan directamente la labor femenina con la tecnología, demostrando la urgencia de fortalecer nuestro rol en la sociedad digital sostenible."
    
    # Estructuramos la salida en formato compatible con YAML
    reporte_final = {
        "metadatos_del_articulo": {
            "titulo_propuesto": "Mujeres, roles y aportes a una sociedad éticamente sostenible, Arequipa 2026",
            "enfoque_autora": "Ingeniera de Sistemas",
            "total_noticias_analizadas": total
        },
        "hallazgos_cuantitativos": {
            "notas_sobre_ingenieria_y_tecnologia": menciones_ingenieria_y_tecnologia,
            "notas_sobre_sostenibilidad_y_etica": menciones_sostenibilidad_y_etica,
            "notas_sobre_liderazgo_femenino": menciones_roles_de_liderazgo,
            "porcentaje_representacion_stem": porcentaje_tech
        },
        "analisis_experto": [
            reflexion,
            "La sociedad éticamente sostenible en Arequipa requiere que mujeres lideren en la integración y análisis de sistemas de información, impactando cada vez más."
        ],
        "referencias_recomendadas": titulares_destacados_para_citar
    }
    
    # Guardar a YAML (que es muy fácil de leer como raw text)
    with open(archivo_salida_yaml, 'w', encoding='utf-8') as f:
        yaml.dump(reporte_final, f, allow_unicode=True, default_flow_style=False, sort_keys=False)
        
    print(f"[+] Análisis completado. Resultados estructurados guardados en: {archivo_salida_yaml}")
