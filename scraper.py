import subprocess
import json
import os

def ejecutar_scraping(fuente, keywords, inicio, fin, output_name, exact_match=False):
    """
    Ejecuta el scraper YAMS con los parámetros dados.
    """
    print(f"[*] Iniciando scraping en '{fuente}' con YAMS...")
    print(f"    Fechas: {inicio} al {fin}")
    print(f"    Palabras clave: {', '.join(keywords)} (Exactas: {exact_match})")
    
    cmd = [
        "yams", "start", "newspaper", fuente,
        "-o", output_name,
        "-s", inicio,
        "-t", fin
    ]

    if exact_match:
        cmd.append("--exact-match")
    
    for kw in keywords:
        cmd.extend(["-k", kw])

    # Forzar el entorno para que YAMS imprima en utf-8 sin crashear por culpa de la barra de progreso (alive_progress)
    env_vars = os.environ.copy()
    env_vars["PYTHONIOENCODING"] = "utf-8"
    env_vars["PYTHONUTF8"] = "1"

    try:
        # Ejecutar el comando YAMS
        result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env_vars)
        
        if result.returncode == 0:
            print(f"[+] Scraping YAMS completado.")
            
            # cli-yams añade la extensión .json
            json_file = f"{output_name}.json" if not output_name.endswith('.json') else output_name
            
            if os.path.exists(json_file):
                with open(json_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                print(f"[-] Extraño: YAMS terminó exitosamente pero no veo el archivo {json_file}. Puede que no haya resultados.")
                return []
        else:
            print(f"[-] Error en YAMS: {result.stderr}")
            return []
            
    except Exception as e:
        print(f"[-] Excepción ejecutando el comando: {e}")
        return []
