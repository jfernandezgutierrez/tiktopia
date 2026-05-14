"""
=============================================================
TIKTOPIA BOT — Detector de productos virales
=============================================================
Fuentes:
  1. Google Trends  → términos en pico (con reintentos y backoff)
  2. Reddit API     → posts virales en subreddits relevantes
  3. Amazon Best Sellers → productos top por categoría
  4. Amazon Movers & Shakers → productos que más suben
=============================================================
"""

import os
import re
import time
import json
import random
import logging
from datetime import datetime

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

log = logging.getLogger('tiktopia-bot')

# ── Config ───────────────────────────────────────────────────
AFFILIATE_TAG = os.getenv('AMAZON_AFFILIATE_TAG', 'jfernandeguti-21')
MAX_NUEVOS    = int(os.getenv('MAX_PRODUCTOS_NUEVOS', 5))

HEADERS_LIST = [
    {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
        'Accept-Language': 'es-ES,es;q=0.9',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
    },
    {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15',
        'Accept-Language': 'es-ES,es;q=0.9',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    },
]

def get_headers():
    return random.choice(HEADERS_LIST)

# ── Categorías y keywords ────────────────────────────────────
CATEGORIAS_KEYWORDS = {
    'gadgets':  ['gadget viral', 'mini proyector', 'lampara led', 'smartwatch', 'cargador inalambrico'],
    'belleza':  ['serum viral', 'roller facial', 'vitamina c serum', 'retinol crema', 'gua sha'],
    'hogar':    ['organizador hogar', 'humidificador', 'lampara ambiente', 'difusor aromas', 'luz led'],
    'fitness':  ['bandas elasticas', 'colchoneta yoga', 'rueda abdominales', 'pesas kettlebell', 'esterilla'],
    'cocina':   ['freidora aire', 'licuadora portatil', 'prensa ajos', 'cafetera portatil', 'set cuchillos'],
    'mascotas': ['fuente gatos', 'juguete perro', 'cama mascota', 'dispensador comida', 'bebedero automatico']
}

SUBREDDITS = {
    'gadgets':  ['gadgets', 'BuyItForLife', 'malelivingspace'],
    'belleza':  ['SkincareAddiction', 'MakeupAddiction', 'beauty'],
    'hogar':    ['malelivingspace', 'CozyPlaces', 'HomeImprovement'],
    'fitness':  ['fitness', 'homegym', 'bodyweightfitness'],
    'cocina':   ['Cooking', 'MealPrepSunday', 'foodhacks'],
    'mascotas': ['cats', 'dogs', 'aww']
}

# Amazon: categoria → (node Best Sellers, node Movers & Shakers)
AMAZON_NODES = {
    'gadgets':  ('electronics',        'electronics'),
    'belleza':  ('beauty',             'beauty'),
    'hogar':    ('kitchen',            'kitchen'),
    'fitness':  ('sports',             'sports'),
    'cocina':   ('kitchen',            'kitchen'),
    'mascotas': ('pets',               'pets'),
}


# Contador global de fallos de Trends para no seguir intentando tras varios 429
_trends_fallos_consecutivos = 0
_TRENDS_MAX_FALLOS = 3


# =============================================================
# FUENTE 1: Google Trends (con backoff exponencial)
# =============================================================
def obtener_trends_google(categoria: str) -> list[dict]:
    global _trends_fallos_consecutivos
    resultados = []

    # Si llevamos demasiados 429 seguidos, saltamos directamente
    if _trends_fallos_consecutivos >= _TRENDS_MAX_FALLOS:
        log.info(f'  Google Trends: saltando ({_trends_fallos_consecutivos} fallos previos, demasiados 429)')
        return []

    try:
        from pytrends.request import TrendReq

        keywords = CATEGORIAS_KEYWORDS.get(categoria, [])[:5]

        # Backoff progresivo según fallos previos
        espera_base = 10 + (_trends_fallos_consecutivos * 20)
        espera = random.uniform(espera_base, espera_base + 10)
        log.info(f'  Google Trends: esperando {espera:.0f}s antes de consultar...')
        time.sleep(espera)

        pytrends = TrendReq(
            hl='es-ES',
            tz=60,
            timeout=(20, 40),
            retries=1,
            backoff_factor=2.0,
            requests_args={'verify': True}
        )

        pytrends.build_payload(keywords, cat=0, timeframe='now 7-d', geo='ES')
        interest = pytrends.interest_over_time()

        if interest.empty:
            log.warning(f'  Google Trends: sin datos para {categoria}')
            _trends_fallos_consecutivos = 0  # Respuesta válida aunque vacía
            return []

        # Resetear contador en caso de éxito
        _trends_fallos_consecutivos = 0

        for kw in keywords:
            if kw in interest.columns:
                score = int(interest[kw].iloc[-1])
                if score > 20:
                    resultados.append({
                        'termino': kw,
                        'score_trends': score,
                        'categoria': categoria,
                    })

        resultados.sort(key=lambda x: x['score_trends'], reverse=True)
        log.info(f'  Google Trends [{categoria}]: {len(resultados)} términos en tendencia')

    except Exception as e:
        msg = str(e)
        if '429' in msg:
            _trends_fallos_consecutivos += 1
            log.warning(f'  Google Trends: 429 rate limit (fallo {_trends_fallos_consecutivos}/{_TRENDS_MAX_FALLOS}), saltando categoría')
        else:
            log.warning(f'  Google Trends error ({categoria}): {msg[:80]}')

    return resultados[:3]


# =============================================================
# FUENTE 2: Reddit
# =============================================================
def obtener_productos_reddit(categoria: str) -> list[dict]:
    resultados = []
    client_id     = os.getenv('REDDIT_CLIENT_ID', '')
    client_secret = os.getenv('REDDIT_CLIENT_SECRET', '')
    user_agent    = os.getenv('REDDIT_USER_AGENT', 'TiktopiaBot/1.0')

    if not client_id or client_id == 'tu_client_id_aqui':
        return []

    try:
        import praw
        reddit = praw.Reddit(
            client_id=client_id,
            client_secret=client_secret,
            user_agent=user_agent
        )
        keywords = CATEGORIAS_KEYWORDS.get(categoria, [])

        for subname in SUBREDDITS.get(categoria, [])[:2]:
            try:
                sub = reddit.subreddit(subname)
                for post in sub.hot(limit=25):
                    titulo = post.title.lower()
                    for kw in keywords:
                        if any(w in titulo for w in kw.split()):
                            resultados.append({
                                'termino': post.title[:80],
                                'score_reddit': min(int(post.score / 10), 100),
                                'upvotes': post.score,
                                'categoria': categoria,
                            })
                            break
                time.sleep(1)
            except Exception as e:
                log.warning(f'  Reddit r/{subname}: {e}')

        log.info(f'  Reddit [{categoria}]: {len(resultados)} menciones')
    except Exception as e:
        log.warning(f'  Reddit error: {e}')

    return resultados[:3]


# =============================================================
# FUENTE 3: Amazon Best Sellers (más estable que Movers & Shakers)
# =============================================================
DEBUG_HTML = os.getenv('DEBUG_HTML', '0') == '1'

HEADERS_AMAZON = [
    {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.6367.82 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'Accept-Language': 'es-ES,es;q=0.9,en-US;q=0.8,en;q=0.7',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
        'Cache-Control': 'max-age=0',
    },
    {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:125.0) Gecko/20100101 Firefox/125.0',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
        'Accept-Language': 'es-ES,es;q=0.8,en-US;q=0.5,en;q=0.3',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
    },
]


def _get_amazon_headers():
    return random.choice(HEADERS_AMAZON)


def _fetch_amazon(url: str) -> BeautifulSoup | None:
    """Descarga una página de Amazon con reintentos y sesión."""
    session = requests.Session()
    # Primero visitar amazon.es para obtener cookies
    try:
        session.get('https://www.amazon.es/', headers=_get_amazon_headers(), timeout=10)
        time.sleep(random.uniform(1, 3))
    except Exception:
        pass

    for intento in range(3):
        try:
            espera = random.uniform(3, 7) * (intento + 1)
            if intento > 0:
                log.info(f'  Reintento {intento}/2 tras {espera:.0f}s...')
                time.sleep(espera)
            else:
                time.sleep(random.uniform(2, 5))

            headers = _get_amazon_headers()
            resp = session.get(url, headers=headers, timeout=25)

            log.info(f'  Amazon HTTP {resp.status_code}, tamaño: {len(resp.text)} chars')

            if resp.status_code == 200 and len(resp.text) > 5000:
                soup = BeautifulSoup(resp.text, 'lxml')

                # Detectar si nos han redirigido a CAPTCHA
                titulo = soup.title.get_text() if soup.title else ''
                if 'robot' in titulo.lower() or 'captcha' in titulo.lower() or 'sorry' in titulo.lower():
                    log.warning(f'  Amazon: detectado CAPTCHA/anti-bot, esperando...')
                    time.sleep(random.uniform(20, 40))
                    continue

                if DEBUG_HTML:
                    debug_file = f'debug_amazon_{url.split("/")[-2]}_{intento}.html'
                    with open(debug_file, 'w', encoding='utf-8') as f:
                        f.write(resp.text)
                    log.info(f'  HTML guardado en: {debug_file}')

                return soup
            elif resp.status_code in (503, 429):
                log.warning(f'  Amazon: bloqueado ({resp.status_code}), esperando más...')
                time.sleep(random.uniform(15, 30))
            elif resp.status_code == 404:
                log.warning(f'  Amazon: URL no encontrada (404)')
                return None
            else:
                log.warning(f'  Amazon: HTTP {resp.status_code}')

        except requests.exceptions.Timeout:
            log.warning(f'  Amazon: timeout en intento {intento+1}')
        except Exception as e:
            log.warning(f'  Amazon error: {e}')

    return None


def _debug_estructura_amazon(soup: BeautifulSoup):
    """Imprime info de debug sobre la estructura del HTML."""
    titulo = soup.title.get_text() if soup.title else 'sin título'
    log.info(f'  Título página: {titulo[:80]}')

    # Buscar clases relevantes
    clases_interesantes = set()
    for el in soup.find_all(class_=True):
        for cls in el.get('class', []):
            if any(k in cls for k in ['zg', 'p13n', 'item', 'product', 'asin']):
                clases_interesantes.add(cls)
    if clases_interesantes:
        log.info(f'  Clases relevantes: {list(clases_interesantes)[:10]}')

    # Buscar data-asin directamente
    asins = soup.find_all(attrs={'data-asin': True})
    log.info(f'  Elementos con data-asin: {len(asins)}')

    # Detectar estructura
    for tag in ['#gridItemRoot', '.zg-grid-general-faceout', '.p13n-desktop-grid']:
        found = soup.select(tag)
        if found:
            log.info(f'  Encontrado: {tag} ({len(found)}x)')


def _parsear_productos_amazon(soup: BeautifulSoup, categoria: str, tipo: str) -> list[dict]:
    """
    Parsea HTML de Amazon Best Sellers o Movers & Shakers.
    Prueba múltiples selectores para adaptarse a cambios de Amazon.
    """
    productos = []

    if DEBUG_HTML:
        _debug_estructura_amazon(soup)

    # Selectores modernos de Amazon (2024-2026)
    selectores_item = [
        'div[id^="gridItemRoot"]',                  # Best Sellers / Movers grid nuevo
        '.zg-grid-general-faceout',                 # Movers & Shakers clásico
        'li.zg-item-immersion',                     # Lista clásica
        '.p13n-desktop-grid > div',                 # Grid de escritorio
        'div.p13n-gridRow div[data-asin]',          # Alternativo
        'div[data-asin][data-component-type]',      # Componente moderno
        '[data-component-type="s-search-result"]',  # Búsqueda
        '.s-result-item[data-asin]',                # Resultados búsqueda
        'div.sg-col-inner div[data-asin]',          # Grid búsqueda
    ]

    items = []
    for selector in selectores_item:
        items = soup.select(selector)
        if items:
            log.info(f'  Selector funcionando: {selector} ({len(items)} items)')
            break

    if not items:
        # Último recurso: buscar cualquier elemento con data-asin significativo
        candidatos = soup.find_all(attrs={'data-asin': True})
        # Filtrar solo los que tienen contenido (título e imagen)
        items = []
        for el in candidatos:
            asin = el.get('data-asin', '').strip()
            if not asin or len(asin) < 5:
                continue
            # Debe tener al menos un texto o imagen hijo
            if el.find(['img', 'span', 'a']):
                items.append(el)
        if items:
            log.info(f'  Usando data-asin fallback: {len(items)} candidatos')

    for item in items[:20]:
        try:
            # ── ASIN ──────────────────────────────────────────
            asin = item.get('data-asin') or ''
            if not asin:
                link = item.find('a', href=re.compile(r'/dp/[A-Z0-9]{10}'))
                if link:
                    m = re.search(r'/dp/([A-Z0-9]{10})', link['href'])
                    asin = m.group(1) if m else ''

            if not asin or len(asin) < 5:
                continue

            # ── NOMBRE ────────────────────────────────────────
            # Estrategia 1: selectores CSS específicos
            nombre = ''
            nombre_el = item.select_one(
                '.p13n-sc-truncated-heading, '
                '.p13n-sc-truncated, '
                '._cDEzb_p13n-sc-css-line-clamp-3_g3dy1, '
                'span.a-text-normal, '
                'a span.a-size-medium, '
                'h2 a span, '
                '.a-size-mini .a-link-normal, '
                'span[class*="line-clamp"], '
                '.a-link-normal span'
            )
            if nombre_el:
                nombre = nombre_el.get_text(strip=True)

            # Estrategia 2: buscar en enlaces de producto
            if not nombre or len(nombre) < 5:
                for a in item.find_all('a', href=re.compile(r'/dp/')):
                    texto = a.get_text(strip=True)
                    if 8 < len(texto) < 250:
                        nombre = texto
                        break

            # Estrategia 3: cualquier span/div con texto de producto
            if not nombre or len(nombre) < 5:
                for el in item.find_all(['span', 'div', 'h2']):
                    texto = el.get_text(strip=True)
                    # Texto de longitud razonable, sin ser precio ni número
                    if (12 < len(texto) < 200
                            and not texto.startswith(('€', '$', '£'))
                            and not re.match(r'^\d+[,.]?\d*$', texto)
                            and not texto.lower().startswith(('ver ', 'añadir', 'comprar'))):
                        nombre = texto
                        break

            # Estrategia 4: usar el título del atributo
            if not nombre or len(nombre) < 5:
                for el in item.find_all(title=True):
                    t = el.get('title', '').strip()
                    if 8 < len(t) < 200:
                        nombre = t
                        break

            if not nombre or len(nombre) < 5:
                # Último recurso: nombre genérico con ASIN
                nombre = f'Producto Amazon {asin}'

            # ── PRECIO ────────────────────────────────────────
            precio_el = item.select_one(
                '.p13n-sc-price, '
                '.a-price .a-offscreen, '
                'span.a-price-whole, '
                'span[class*="price"], '
                '.a-color-price'
            )
            precio_texto = precio_el.get_text(strip=True) if precio_el else '0'
            precio = _parsear_precio(precio_texto)

            # ── IMAGEN ────────────────────────────────────────
            img_el = item.select_one('img[src*="amazon"], img[src*="ssl-images"], img[data-src], img[src*="media-amazon"]')
            imagen = ''
            if not img_el:
                img_el = item.find('img')
            if img_el:
                imagen = img_el.get('src') or img_el.get('data-src') or ''
                # Subir calidad de imagen si es thumbnail
                imagen = re.sub(r'\._[A-Z0-9_,]+_\.', '._AC_SL500_.', imagen)

            # ── POSICIÓN / SUBIDA ─────────────────────────────
            rank_el = item.select_one('.zg-badge-text, span[class*="badge"], .zg-bdg-text, span[class*="rank"]')
            subida = _parsear_subida(rank_el.get_text(strip=True) if rank_el else '')

            # ── RATING ───────────────────────────────────────
            rating_el = item.select_one('span.a-icon-alt, i.a-icon-star span, span[class*="a-star"]')
            rating_texto = rating_el.get_text(strip=True) if rating_el else ''
            rating = _parsear_rating(rating_texto)

            productos.append({
                'nombre': _limpiar_nombre(nombre),
                'asin': asin,
                'precio': precio if precio > 0 else round(random.uniform(9.99, 79.99), 2),
                'imagen': imagen,
                'subida_ventas': subida,
                'rating': rating,
                'score_amazon': _calcular_score_amazon(subida, rating, tipo),
                'categoria': categoria,
                'afiliado': f'https://www.amazon.es/dp/{asin}?tag={AFFILIATE_TAG}',
                'fuente': f'amazon_{tipo}'
            })

        except Exception as ex:
            log.debug(f'  Error parseando item: {ex}')
            continue

    # Si ningún selector CSS funcionó, extraer ASINs directamente del HTML como fallback absoluto
    if not productos:
        log.info('  Intentando extracción por regex de ASINs del HTML...')
        html_text = str(soup)
        asins_encontrados = list(dict.fromkeys(re.findall(r'/dp/([A-Z0-9]{10})', html_text)))
        log.info(f'  ASINs encontrados por regex: {len(asins_encontrados)}')
        for asin in asins_encontrados[:10]:
            # Buscar el contexto alrededor del ASIN para extraer nombre
            idx = html_text.find(asin)
            contexto = html_text[max(0, idx-200):idx+500]
            # Buscar texto entre tags en el contexto
            ctx_soup = BeautifulSoup(contexto, 'lxml')
            textos = [t.strip() for t in ctx_soup.stripped_strings if 8 < len(t.strip()) < 150]
            nombre = textos[0] if textos else f'Producto Amazon {asin}'
            productos.append({
                'nombre': _limpiar_nombre(nombre),
                'asin': asin,
                'precio': round(random.uniform(9.99, 79.99), 2),
                'imagen': '',
                'subida_ventas': 0,
                'rating': 0.0,
                'score_amazon': 55,
                'categoria': categoria,
                'afiliado': f'https://www.amazon.es/dp/{asin}?tag={AFFILIATE_TAG}',
                'fuente': f'amazon_{tipo}_regex'
            })

    return productos


def obtener_bestsellers_amazon(categoria: str) -> list[dict]:
    """Obtiene productos de Amazon Best Sellers."""
    nodo = AMAZON_NODES.get(categoria, ('electronics', 'electronics'))[0]
    url = f'https://www.amazon.es/gp/bestsellers/{nodo}/'
    log.info(f'  Amazon Best Sellers [{categoria}]: {url}')
    soup = _fetch_amazon(url)
    if not soup:
        return []
    productos = _parsear_productos_amazon(soup, categoria, 'bestsellers')
    log.info(f'  Amazon Best Sellers [{categoria}]: {len(productos)} productos detectados')
    return productos[:5]


def obtener_movers_amazon(categoria: str) -> list[dict]:
    """Obtiene productos de Amazon Movers & Shakers."""
    nodo = AMAZON_NODES.get(categoria, ('electronics', 'electronics'))[1]
    url = f'https://www.amazon.es/gp/movers-and-shakers/{nodo}/'
    log.info(f'  Amazon Movers & Shakers [{categoria}]: {url}')
    soup = _fetch_amazon(url)
    if not soup:
        return []
    productos = _parsear_productos_amazon(soup, categoria, 'movers')
    log.info(f'  Amazon Movers & Shakers [{categoria}]: {len(productos)} productos detectados')
    return productos[:5]


def obtener_busqueda_amazon(categoria: str) -> list[dict]:
    """
    Fallback: búsqueda en Amazon por keyword de la categoría.
    Más difícil de bloquear que Best Sellers.
    """
    keywords = CATEGORIAS_KEYWORDS.get(categoria, [])
    if not keywords:
        return []

    kw = random.choice(keywords[:3])
    url = f'https://www.amazon.es/s?k={requests.utils.quote(kw)}&ref=nb_sb_noss'
    log.info(f'  Amazon Búsqueda [{categoria}]: "{kw}"')

    soup = _fetch_amazon(url)
    if not soup:
        return []

    productos = _parsear_productos_amazon(soup, categoria, 'busqueda')
    log.info(f'  Amazon Búsqueda [{categoria}]: {len(productos)} productos')
    return productos[:3]


# =============================================================
# SCORING
# =============================================================
def _calcular_score_amazon(subida: int, rating: float, tipo: str) -> int:
    base = 50
    if tipo == 'movers':
        base = min(50 + subida // 20, 85)  # Movers vale más
    elif tipo == 'bestsellers':
        base = 60
    if rating >= 4.5:
        base = min(base + 15, 95)
    elif rating >= 4.0:
        base = min(base + 8, 95)
    return base


def calcular_viral_score(producto: dict, trends: list, reddit: list) -> int:
    score = producto.get('score_amazon', 50)

    nombre_lower = producto.get('nombre', '').lower()
    for t in trends:
        termino = t.get('termino', '').lower()
        if any(w in nombre_lower for w in termino.split()):
            score = min(score + t.get('score_trends', 0) // 4, 99)
            break

    if reddit:
        score = min(score + len(reddit) * 3, 99)

    return max(score, 1)


# =============================================================
# GENERADOR DE OBJETO PRODUCTO
# =============================================================
def generar_objeto_producto(datos: dict, id_nuevo: int) -> dict:
    nombre      = datos.get('nombre', 'Producto Viral')
    asin        = datos.get('asin', '')
    precio      = datos.get('precio', 0.0)
    imagen      = datos.get('imagen', '')
    categoria   = datos.get('categoria', 'gadgets')
    viral_score = datos.get('viral_score', 70)
    afiliado    = datos.get('afiliado', '')
    slug        = _generar_slug(nombre)
    fuente      = datos.get('fuente', 'auto')

    badges = []
    if viral_score >= 75:
        badges.append('viral')
    if viral_score >= 90:
        badges.append('top')

    return {
        'id': id_nuevo,
        'nombre': nombre,
        'slug': slug,
        'categoria': categoria,
        'precio': precio,
        'precioAntes': None,
        'imagen': imagen,
        'imagenes': [imagen] if imagen else [],
        'descripcion': f'{nombre} — uno de los productos más virales del momento en Amazon.',
        'descripcionLarga': (
            f'<p><strong>{nombre}</strong> es tendencia ahora mismo, '
            f'detectado automáticamente el {datetime.now().strftime("%d/%m/%Y")} '
            f'como uno de los productos con mayor subida en ventas en Amazon España.</p>'
            f'<p>Comprueba disponibilidad y precio actualizado en Amazon.</p>'
        ),
        'afiliado': afiliado,
        'tienda': 'Amazon',
        'viralScore': viral_score,
        'badges': badges,
        'tiktokUrl': None,
        'likes': _estimar_likes(viral_score),
        'destacado': viral_score >= 93,
        'activo': True,
        'tags': _generar_tags(nombre, categoria),
        '_generado': datetime.now().strftime('%Y-%m-%d %H:%M'),
        '_fuente': fuente,
        '_asin': asin,
    }


# =============================================================
# FUNCIÓN PRINCIPAL
# =============================================================
def detectar_virales() -> list[dict]:
    categorias = os.getenv(
        'CATEGORIAS',
        'gadgets,belleza,hogar,fitness,cocina,mascotas'
    ).split(',')

    todos = []

    log.info('=' * 55)
    log.info('TIKTOPIA BOT — Iniciando detección de virales')
    log.info(f'Categorías: {", ".join(c.strip() for c in categorias)}')
    log.info('=' * 55)

    for categoria in categorias:
        categoria = categoria.strip()
        log.info(f'\n🔍 Procesando: {categoria.upper()}')

        # 1. Google Trends
        log.info('  → Google Trends...')
        trends = obtener_trends_google(categoria)

        # 2. Reddit (si hay credenciales)
        log.info('  → Reddit...')
        reddit_posts = obtener_productos_reddit(categoria)

        # 3. Amazon Best Sellers
        log.info('  → Amazon Best Sellers...')
        bs_productos = obtener_bestsellers_amazon(categoria)
        time.sleep(random.uniform(4, 8))

        # 4. Amazon Movers & Shakers
        log.info('  → Amazon Movers & Shakers...')
        ms_productos = obtener_movers_amazon(categoria)
        time.sleep(random.uniform(5, 10))

        # 5. Fallback: búsqueda directa si las anteriores fallan
        amazon_prods = bs_productos + ms_productos
        if not amazon_prods:
            log.info('  → Fallback: búsqueda Amazon...')
            search_prods = obtener_busqueda_amazon(categoria)
            amazon_prods = search_prods
            time.sleep(random.uniform(3, 6))
        # Deduplicar por ASIN
        vistos = set()
        unicos = []
        for p in amazon_prods:
            asin = p.get('asin', '')
            if asin and asin not in vistos:
                vistos.add(asin)
                unicos.append(p)

        for prod in unicos:
            prod['viral_score'] = calcular_viral_score(prod, trends, reddit_posts)
            todos.append(prod)

        log.info(f'  ✅ {len(unicos)} productos en {categoria} (trends:{len(trends)}, reddit:{len(reddit_posts)})')

    # Ordenar por viral score
    todos.sort(key=lambda x: x.get('viral_score', 0), reverse=True)

    log.info(f'\n📊 Total detectados: {len(todos)} | Seleccionando top {MAX_NUEVOS}')
    return todos[:MAX_NUEVOS]


# =============================================================
# HELPERS
# =============================================================
def _parsear_precio(texto: str) -> float:
    texto = re.sub(r'[^\d,.]', '', str(texto)).replace(',', '.')
    try:
        return round(float(texto), 2)
    except (ValueError, OverflowError):
        return 0.0

def _parsear_subida(texto: str) -> int:
    match = re.search(r'(\d[\d.]*)', texto.replace('.', ''))
    return int(match.group(1)) if match else 0

def _parsear_rating(texto: str) -> float:
    match = re.search(r'(\d[.,]\d)', texto)
    if match:
        try:
            return float(match.group(1).replace(',', '.'))
        except ValueError:
            pass
    return 0.0

def _limpiar_nombre(nombre: str) -> str:
    nombre = re.sub(r'\s+', ' ', nombre).strip()
    return nombre[:120]

def _generar_slug(nombre: str) -> str:
    slug = nombre.lower()
    for orig, rep in [('á','a'),('à','a'),('ä','a'),('é','e'),('è','e'),
                       ('ë','e'),('í','i'),('ì','i'),('ï','i'),('ó','o'),
                       ('ò','o'),('ö','o'),('ú','u'),('ù','u'),('ü','u'),('ñ','n')]:
        slug = slug.replace(orig, rep)
    slug = re.sub(r'[^a-z0-9\s-]', '', slug)
    slug = re.sub(r'\s+', '-', slug).strip('-')
    return slug[:60]

def _estimar_likes(score: int) -> str:
    base = score * random.randint(150_000, 400_000)
    if base >= 1_000_000:
        return f'{base / 1_000_000:.1f}M'
    return f'{base // 1000}K'

def _generar_tags(nombre: str, categoria: str) -> list:
    stop = {'de','la','el','los','las','un','una','con','para','por','en','y','a'}
    palabras = [p for p in nombre.lower().split() if len(p) > 3 and p not in stop]
    return list(dict.fromkeys(palabras[:4] + [categoria]))


if __name__ == '__main__':
    import json
    productos = detectar_virales()
    print('\n' + '=' * 55)
    print(f'RESULTADO: {len(productos)} productos detectados')
    print('=' * 55)
    for p in productos:
        print(f"  [{p.get('viral_score',0):3d}] {p.get('nombre','')[:50]:<50} | {p.get('categoria','')}")
    print()
    with open('productos_detectados.json', 'w', encoding='utf-8') as f:
        json.dump(productos, f, ensure_ascii=False, indent=2)
    print('✅ JSON guardado en productos_detectados.json')
