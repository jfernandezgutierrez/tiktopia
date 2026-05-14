"""
=============================================================
TIKTOPIA — Script de diagnóstico Amazon
=============================================================
Ejecuta esto para saber qué estructura devuelve Amazon y
qué selectores funcionan en tu entorno.

Uso: python debug_amazon.py
=============================================================
"""

import random
import time
import requests
from bs4 import BeautifulSoup

HEADERS = {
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
}

URLS_TEST = [
    ('Best Sellers Electronics', 'https://www.amazon.es/gp/bestsellers/electronics/'),
    ('Movers & Shakers Electronics', 'https://www.amazon.es/gp/movers-and-shakers/electronics/'),
    ('Best Sellers Belleza', 'https://www.amazon.es/gp/bestsellers/beauty/'),
    ('Búsqueda: freidora aire', 'https://www.amazon.es/s?k=freidora+aire'),
]

SELECTORES = [
    'div[id^="gridItemRoot"]',
    '.zg-grid-general-faceout',
    'li.zg-item-immersion',
    '.p13n-desktop-grid > div',
    'div.p13n-gridRow div[data-asin]',
    '[data-component-type="s-search-result"]',
    '.s-result-item[data-asin]',
    'div.sg-col-inner div[data-asin]',
    'div[data-asin][data-component-type]',
    'div[data-asin]',
]


def analizar_url(nombre, url):
    print(f'\n{"="*60}')
    print(f'  {nombre}')
    print(f'  URL: {url}')
    print('='*60)

    session = requests.Session()
    # Obtener cookies primero
    try:
        session.get('https://www.amazon.es/', headers=HEADERS, timeout=10)
        time.sleep(random.uniform(1, 3))
    except Exception as e:
        print(f'  [WARN] Cookie fetch: {e}')

    try:
        resp = session.get(url, headers=HEADERS, timeout=25)
        print(f'  Status: {resp.status_code} | Tamaño: {len(resp.text):,} chars')

        if resp.status_code != 200 or len(resp.text) < 5000:
            print(f'  ❌ Respuesta inválida o bloqueada')
            return

        soup = BeautifulSoup(resp.text, 'lxml')

        # Título
        titulo = soup.title.get_text().strip() if soup.title else 'sin título'
        print(f'  Título: {titulo[:80]}')

        # Detectar CAPTCHA
        if any(k in titulo.lower() for k in ['robot', 'captcha', 'sorry', 'access denied']):
            print('  🚫 CAPTCHA DETECTADO — Amazon está bloqueando el acceso')
            return

        # Clases relevantes
        clases = set()
        for el in soup.find_all(class_=True):
            for cls in el.get('class', []):
                if any(k in cls for k in ['zg', 'p13n', 'gridItem', 'product', 'item', 'result']):
                    clases.add(cls)
        if clases:
            print(f'\n  Clases relevantes encontradas:')
            for c in sorted(clases)[:20]:
                print(f'    - {c}')

        # Elementos con data-asin
        asins_els = soup.find_all(attrs={'data-asin': True})
        asins_validos = [e for e in asins_els if len(e.get('data-asin', '')) >= 5]
        print(f'\n  Elementos con data-asin: {len(asins_els)} total, {len(asins_validos)} válidos')

        if asins_validos:
            for el in asins_validos[:3]:
                print(f'    ASIN: {el.get("data-asin")} | tag: {el.name} | clases: {el.get("class", [])}')

        # Probar selectores
        print(f'\n  Resultados por selector:')
        mejor = None
        for sel in SELECTORES:
            found = soup.select(sel)
            estado = f'✅ {len(found)} items' if found else '❌ 0'
            print(f'    {sel:<50} → {estado}')
            if found and mejor is None:
                mejor = (sel, found[0])

        # Mostrar muestra del primer item encontrado
        if mejor:
            sel, item = mejor
            print(f'\n  Muestra del primer item ({sel}):')
            texto = item.get_text(separator=' | ', strip=True)[:200]
            print(f'    Texto: {texto}')

            # Buscar nombre y precio en el item
            spans = item.find_all('span')
            for span in spans[:5]:
                t = span.get_text(strip=True)
                if 5 < len(t) < 150:
                    print(f'    span: {t[:80]}')

        # Guardar HTML completo para inspección manual
        out_file = f'debug_{nombre.replace(" ", "_").replace("/", "-")}.html'
        with open(out_file, 'w', encoding='utf-8') as f:
            f.write(resp.text)
        print(f'\n  📄 HTML guardado: {out_file}')

    except Exception as e:
        print(f'  ❌ Error: {e}')


def main():
    print('TIKTOPIA — Diagnóstico Amazon')
    print('Analizando qué estructura devuelve Amazon España...\n')

    for nombre, url in URLS_TEST[:2]:  # Testear solo las 2 primeras para no saturar
        analizar_url(nombre, url)
        print('\nEsperando 8 segundos entre peticiones...')
        time.sleep(8)

    print('\n\n✅ Diagnóstico completado.')
    print('Revisa los archivos debug_*.html para inspección manual.')
    print('\nSi todos los selectores dan 0 y el HTML está guardado,')
    print('ábrelo en el navegador y busca la clase CSS de los productos.')


if __name__ == '__main__':
    main()
