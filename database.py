import sqlite3

def guardar_en_db(noticias, db_path="noticias_articulos.db"):
    """
    Guarda la lista de noticias extraídas en una base de datos SQLite.
    Esto permite organizar, consultar y persistir la información fácilmente.
    """
    print(f"[*] Conectando con la base de datos en '{db_path}'...")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Crear estructura de tabla para el artículo
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS articulos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fuente TEXT,
        titulo TEXT,
        contenido TEXT,
        url TEXT,
        fecha TEXT
    )
    ''')
    
    nuevos = 0
    for n in noticias:
        fuente = n.get('fuente', 'desconocido')
        titulo = n.get('title', 'Sin título')
        
        # Adaptarse a posibles diferencias en las claves del contenido (dependiendo de la web)
        contenido = str(n.get('content') or n.get('text') or n.get('body') or n.get('summary', ''))
        url = n.get('link') or n.get('url', '')
        fecha = n.get('date', '')

        # Inserta solo si no es un artículo duplicado en la misma fuente y con el mismo título
        cursor.execute('SELECT id FROM articulos WHERE titulo = ? AND fuente = ?', (titulo, fuente))
        if cursor.fetchone() is None:
            cursor.execute('''
            INSERT INTO articulos (fuente, titulo, contenido, url, fecha)
            VALUES (?, ?, ?, ?, ?)
            ''', (fuente, titulo, contenido, url, fecha))
            nuevos += 1
            
    conn.commit()
    conn.close()
    
    print(f"[+] Base de datos actualizada con éxito: {nuevos} artículos nuevos ({len(noticias) - nuevos} ya existían).")
