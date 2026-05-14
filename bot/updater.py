"""
=============================================================
TIKTOPIA BOT — Actualizador del store de Pinia
=============================================================
Lee los productos detectados por detector.py y los inyecta
en src/stores/productos.js manteniendo los productos existentes.
=============================================================
"""

import os
import re
import json
import logging
import shutil
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

log = logging.getLogger('tiktopia-bot')

STORE_PATH = os.getenv('STORE_PATH', '../src/stores/productos.js')


# =============================================================
# LEER PRODUCTOS EXISTENTES DEL STORE
# =============================================================
def leer_ids_existentes(store_path: str) -> set:
    """
    Lee el store de Pinia y devuelve el conjunto de IDs
    ya existentes para no duplicar productos.
    """
    ids = set()
    slugs = set()
    try:
        with open(store_path, 'r', encoding='utf-8') as f:
            contenido = f.read()

        # Buscar todos los id: N del store
        for match in re.finditer(r'id:\s*(\d+)', contenido):
            ids.add(int(match.group(1)))

        # Buscar todos los slugs existentes
        for match in re.finditer(r"slug:\s*'([^']+)'", contenido):
            slugs.add(match.group(1))

        log.info(f'  Store actual: {len(ids)} productos existentes (IDs: {sorted(ids)})')

    except FileNotFoundError:
        log.warning(f'  Store no encontrado en: {store_path}')

    return ids, slugs


def siguiente_id(ids_existentes: set) -> int:
    """Devuelve el siguiente ID disponible."""
    if not ids_existentes:
        return 1
    return max(ids_existentes) + 1


# =============================================================
# CONVERTIR PRODUCTO DETECTADO → BLOQUE JS
# =============================================================
def producto_a_js(prod: dict) -> str:
    """
    Convierte un dict de producto en un bloque JavaScript
    listo para insertar en el array productos del store.
    """
    def js_str(val):
        if val is None:
            return 'null'
        return f"'{str(val).replace(chr(39), chr(96))}'"

    def js_arr(arr):
        if not arr:
            return '[]'
        items = ', '.join(f"'{str(i).replace(chr(39), chr(96))}'" for i in arr)
        return f'[{items}]'

    nombre        = prod.get('nombre', 'Producto Viral')
    slug          = prod.get('slug', 'producto-viral')
    categoria     = prod.get('categoria', 'gadgets')
    precio        = prod.get('precio', 0.0)
    precio_antes  = prod.get('precioAntes')
    imagen        = prod.get('imagen', '')
    imagenes      = prod.get('imagenes', [imagen] if imagen else [])
    descripcion   = prod.get('descripcion', '')
    desc_larga    = prod.get('descripcionLarga', '')
    afiliado      = prod.get('afiliado', '')
    viral_score   = prod.get('viralScore', prod.get('viral_score', 70))
    badges        = prod.get('badges', [])
    tiktok_url    = prod.get('tiktokUrl')
    likes         = prod.get('likes', '0')
    destacado     = 'true' if prod.get('destacado', False) else 'false'
    activo        = 'true' if prod.get('activo', True) else 'false'
    tags          = prod.get('tags', [])
    id_prod       = prod.get('id', 99)
    generado      = prod.get('_generado', datetime.now().strftime('%Y-%m-%d'))

    precio_antes_js = str(precio_antes) if precio_antes else 'null'

    imagenes_js = '[\n        ' + ',\n        '.join(
        f"'{img}'" for img in imagenes if img
    ) + '\n      ]' if imagenes else '[]'

    badges_js = '[' + ', '.join(f"'{b}'" for b in badges) + ']'
    tags_js   = '[' + ', '.join(f"'{t}'" for t in tags) + ']'

    # Escapar comillas simples en strings
    def esc(s):
        return str(s).replace("'", "`").replace('\n', ' ').strip()

    return f"""    {{
      id: {id_prod},
      nombre: '{esc(nombre)}',
      slug: '{esc(slug)}',
      categoria: '{categoria}',
      precio: {precio},
      precioAntes: {precio_antes_js},
      imagen: '{esc(imagen)}',
      imagenes: {imagenes_js},
      descripcion: '{esc(descripcion)}',
      descripcionLarga: '<p><strong>{esc(nombre)}</strong> es uno de los productos mas virales del momento, detectado automaticamente el {generado}.</p><p>Comprueba disponibilidad y precio en Amazon.</p>',
      afiliado: '{esc(afiliado)}',
      tienda: 'Amazon',
      viralScore: {viral_score},
      badges: {badges_js},
      tiktokUrl: null,
      likes: '{likes}',
      destacado: {destacado},
      activo: {activo},
      tags: {tags_js}
    }}"""


# =============================================================
# INSERTAR PRODUCTOS EN EL STORE
# =============================================================
def insertar_en_store(nuevos_productos: list[dict], store_path: str) -> int:
    """
    Inserta los nuevos productos en el array del store de Pinia.
    Hace un backup antes de modificar.
    Devuelve el número de productos insertados.
    """
    if not nuevos_productos:
        log.info('  No hay productos nuevos para insertar.')
        return 0

    path = Path(store_path)
    if not path.exists():
        log.error(f'  Store no encontrado: {store_path}')
        return 0

    # ── Backup ──────────────────────────────────────────────
    backup_path = path.with_suffix(f'.js.bak.{datetime.now().strftime("%Y%m%d_%H%M%S")}')
    shutil.copy2(path, backup_path)
    log.info(f'  Backup creado: {backup_path.name}')

    # ── Leer store actual ────────────────────────────────────
    with open(path, 'r', encoding='utf-8') as f:
        contenido = f.read()

    # ── Preparar bloques JS de los nuevos productos ──────────
    bloques_nuevos = []
    for prod in nuevos_productos:
        bloque = producto_a_js(prod)
        bloques_nuevos.append(bloque)

    nuevos_js = ',\n'.join(bloques_nuevos)

    # ── Encontrar el punto de inserción ──────────────────────
    # Buscamos el último producto en el array (antes del cierre ])
    # Patrón: buscar el último } seguido de espacios y ] del array productos
    patron = r'(const productos = ref\(\[)(.*?)(  \]\))'

    match = re.search(patron, contenido, re.DOTALL)
    if not match:
        # Intento alternativo: buscar el último objeto del array
        log.warning('  Patrón principal no encontrado, intentando alternativo...')
        # Buscar el último closing brace antes del cierre del array
        idx = contenido.rfind('\n    }')
        if idx == -1:
            log.error('  No se encontró el punto de inserción en el store.')
            return 0

        insercion = contenido[:idx + 6] + ',\n' + nuevos_js + contenido[idx + 6:]
        with open(path, 'w', encoding='utf-8') as f:
            f.write(insercion)

        log.info(f'  ✅ {len(nuevos_productos)} productos insertados (método alternativo)')
        return len(nuevos_productos)

    # Insertar al final del array existente
    array_actual = match.group(2).rstrip()

    # Eliminar coma trailing si la hay
    if array_actual.endswith(','):
        array_actual = array_actual[:-1]

    nuevo_contenido = (
        match.group(1) +
        array_actual +
        ',\n' +
        nuevos_js +
        '\n  ' +
        match.group(3)
    )

    contenido_final = contenido[:match.start()] + nuevo_contenido + contenido[match.end():]

    with open(path, 'w', encoding='utf-8') as f:
        f.write(contenido_final)

    log.info(f'  ✅ {len(nuevos_productos)} productos insertados correctamente')
    return len(nuevos_productos)


# =============================================================
# GUARDAR JSON DE RESULTADOS (para revisión manual)
# =============================================================
def guardar_json_resultados(productos: list[dict], carpeta: str = '.') -> str:
    """Guarda los productos detectados en JSON para revisión."""
    fecha = datetime.now().strftime('%Y%m%d_%H%M%S')
    nombre = f'productos_detectados_{fecha}.json'
    ruta = os.path.join(carpeta, nombre)

    with open(ruta, 'w', encoding='utf-8') as f:
        json.dump(productos, f, ensure_ascii=False, indent=2)

    log.info(f'  JSON guardado: {nombre}')
    return ruta


# =============================================================
# FUNCIÓN PRINCIPAL
# =============================================================
def actualizar_store(productos_nuevos: list[dict]) -> int:
    """
    Proceso completo de actualización del store:
    1. Lee IDs existentes
    2. Filtra duplicados
    3. Asigna nuevos IDs
    4. Inserta en el store
    5. Guarda JSON de log
    """
    store_path = STORE_PATH
    log.info(f'\n📝 Actualizando store: {store_path}')

    # Leer estado actual
    ids_existentes, slugs_existentes = leer_ids_existentes(store_path)

    # Filtrar productos que ya existen (por slug)
    nuevos_filtrados = []
    for prod in productos_nuevos:
        slug = prod.get('slug', '')
        if slug in slugs_existentes:
            log.info(f'  ⏭️  Omitiendo duplicado: {prod.get("nombre", "")[:40]}')
            continue
        nuevos_filtrados.append(prod)

    if not nuevos_filtrados:
        log.info('  Todos los productos ya existen en el store.')
        return 0

    # Asignar IDs correlativos
    siguiente = siguiente_id(ids_existentes)
    for i, prod in enumerate(nuevos_filtrados):
        prod['id'] = siguiente + i

    log.info(f'  Productos nuevos a añadir: {len(nuevos_filtrados)}')
    for p in nuevos_filtrados:
        log.info(f"    [{p['id']}] {p.get('nombre', '')[:50]} (score: {p.get('viralScore', p.get('viral_score', '?'))})")

    # Insertar en el store
    insertados = insertar_en_store(nuevos_filtrados, store_path)

    # Guardar JSON de log
    logs_dir = os.path.join(os.path.dirname(__file__), 'logs')
    os.makedirs(logs_dir, exist_ok=True)
    guardar_json_resultados(nuevos_filtrados, logs_dir)

    return insertados


if __name__ == '__main__':
    # Test: carga un JSON y actualiza el store
    import sys
    json_path = sys.argv[1] if len(sys.argv) > 1 else 'productos_detectados.json'

    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            productos = json.load(f)
        log.info(f'Cargados {len(productos)} productos desde {json_path}')
        actualizar_store(productos)
    except FileNotFoundError:
        log.error(f'Archivo no encontrado: {json_path}')
        log.error('Ejecuta primero: python detector.py')
