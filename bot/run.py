"""
=============================================================
TIKTOPIA BOT — Orquestador principal
=============================================================
Uso:
  python run.py             → Ejecuta una vez ahora
  python run.py --schedule  → Ejecuta cada 24h en bucle
  python run.py --solo-json → Solo genera el JSON, no modifica el store
  python run.py --dry-run   → Muestra lo que haría sin hacer nada
=============================================================
"""

import os
import sys
import json
import logging
import argparse
import time
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# ── Logging con colores ──────────────────────────────────────
try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    COLOR_OK   = Fore.GREEN
    COLOR_WARN = Fore.YELLOW
    COLOR_ERR  = Fore.RED
    COLOR_INFO = Fore.CYAN
    COLOR_RST  = Style.RESET_ALL
except ImportError:
    COLOR_OK = COLOR_WARN = COLOR_ERR = COLOR_INFO = COLOR_RST = ''

class ColorFormatter(logging.Formatter):
    FORMATS = {
        logging.DEBUG:    f'{COLOR_INFO}%(asctime)s [DEBUG]{COLOR_RST} %(message)s',
        logging.INFO:     f'%(asctime)s [INFO]  %(message)s',
        logging.WARNING:  f'{COLOR_WARN}%(asctime)s [WARN]{COLOR_RST}  %(message)s',
        logging.ERROR:    f'{COLOR_ERR}%(asctime)s [ERROR]{COLOR_RST} %(message)s',
    }
    def format(self, record):
        fmt = self.FORMATS.get(record.levelno, self.FORMATS[logging.INFO])
        formatter = logging.Formatter(fmt, datefmt='%H:%M:%S')
        return formatter.format(record)

handler = logging.StreamHandler()
handler.setFormatter(ColorFormatter())

# También log a archivo
logs_dir = Path(__file__).parent / 'logs'
logs_dir.mkdir(exist_ok=True)
file_handler = logging.FileHandler(
    logs_dir / f'bot_{datetime.now().strftime("%Y%m%d")}.log',
    encoding='utf-8'
)
file_handler.setFormatter(logging.Formatter('%(asctime)s [%(levelname)s] %(message)s'))

logging.basicConfig(level=logging.INFO, handlers=[handler, file_handler])
log = logging.getLogger('tiktopia-bot')


# =============================================================
# EJECUCIÓN PRINCIPAL
# =============================================================
def ejecutar(solo_json: bool = False, dry_run: bool = False):
    """
    Ciclo completo:
    1. Detectar virales
    2. Actualizar store (si no es dry_run ni solo_json)
    3. Guardar JSON de resultados
    """
    inicio = datetime.now()
    log.info('')
    log.info('=' * 60)
    log.info(f'  TIKTOPIA BOT  |  {inicio.strftime("%d/%m/%Y %H:%M:%S")}')
    log.info('=' * 60)

    # ── Paso 1: Detectar ─────────────────────────────────────
    log.info(f'\n{COLOR_INFO}[1/3] Detectando productos virales...{COLOR_RST}')
    try:
        from detector import detectar_virales
        productos = detectar_virales()
    except Exception as e:
        log.error(f'Error en detección: {e}')
        return False

    if not productos:
        log.warning('No se detectaron productos virales. Finalizando.')
        return False

    log.info(f'{COLOR_OK}  ✅ {len(productos)} productos detectados{COLOR_RST}')

    # ── Paso 2: Guardar JSON ──────────────────────────────────
    log.info(f'\n{COLOR_INFO}[2/3] Guardando JSON de resultados...{COLOR_RST}')
    json_path = logs_dir / f'detectados_{inicio.strftime("%Y%m%d_%H%M%S")}.json'
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(productos, f, ensure_ascii=False, indent=2)
    log.info(f'  Guardado en: {json_path}')

    # Mostrar resumen de lo detectado
    log.info('\n  📋 Resumen de productos detectados:')
    for p in productos:
        score = p.get('viral_score', p.get('viralScore', '?'))
        nombre = p.get('nombre', 'Sin nombre')[:50]
        cat = p.get('categoria', '?')
        precio = p.get('precio', 0)
        log.info(f'     [{score:>3}] {nombre:<50} | {cat:<10} | {precio}€')

    # ── Paso 3: Actualizar store ──────────────────────────────
    if dry_run:
        log.info(f'\n{COLOR_WARN}[3/3] DRY RUN — no se modifica el store{COLOR_RST}')
    elif solo_json:
        log.info(f'\n{COLOR_WARN}[3/3] Modo JSON — no se modifica el store{COLOR_RST}')
        log.info(f'  Para insertar manualmente: python updater.py {json_path}')
    else:
        log.info(f'\n{COLOR_INFO}[3/3] Actualizando store de Vue...{COLOR_RST}')
        try:
            from updater import actualizar_store

            # Normalizar campos para el updater
            for p in productos:
                if 'viral_score' in p and 'viralScore' not in p:
                    p['viralScore'] = p['viral_score']

            insertados = actualizar_store(productos)
            if insertados > 0:
                log.info(f'{COLOR_OK}  ✅ {insertados} productos nuevos añadidos al store{COLOR_RST}')
                log.info(f'{COLOR_WARN}  ⚠️  Recuerda hacer "npm run build" para que los cambios sean visibles{COLOR_RST}')
            else:
                log.info('  ℹ️  No había productos nuevos para añadir')
        except Exception as e:
            log.error(f'Error al actualizar store: {e}')
            log.info(f'  El JSON está guardado en: {json_path}')
            log.info(f'  Puedes insertarlo manualmente: python updater.py {json_path}')
            return False

    # ── Resumen final ─────────────────────────────────────────
    duracion = (datetime.now() - inicio).seconds
    log.info('')
    log.info('=' * 60)
    log.info(f'  COMPLETADO en {duracion}s  |  {datetime.now().strftime("%H:%M:%S")}')
    log.info('=' * 60)
    log.info('')
    return True


# =============================================================
# MODO SCHEDULER — ejecuta cada 24h
# =============================================================
def ejecutar_con_schedule(solo_json: bool = False):
    """Ejecuta el bot cada 24 horas en bucle."""
    try:
        import schedule
    except ImportError:
        log.error('schedule no instalado. Ejecuta: pip install schedule')
        return

    log.info(f'{COLOR_OK}Modo scheduler activado — ejecutando cada 24 horas{COLOR_RST}')
    log.info('Presiona Ctrl+C para detener\n')

    # Primera ejecución inmediata
    ejecutar(solo_json=solo_json)

    # Programar siguiente ejecución
    hora_ejecucion = '09:00'  # Cada día a las 9:00
    schedule.every().day.at(hora_ejecucion).do(ejecutar, solo_json=solo_json)
    log.info(f'Próxima ejecución programada a las {hora_ejecucion}')

    while True:
        schedule.run_pending()
        time.sleep(60)


# =============================================================
# CLI
# =============================================================
def main():
    parser = argparse.ArgumentParser(
        description='TIKTOPIA BOT — Detector de productos virales',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos:
  python run.py                  Ejecuta una vez y actualiza el store
  python run.py --solo-json      Solo genera el JSON, no toca el store
  python run.py --dry-run        Muestra resultados sin modificar nada
  python run.py --schedule       Ejecuta cada 24h automáticamente
        """
    )
    parser.add_argument('--solo-json',  action='store_true', help='Solo genera JSON, no actualiza el store')
    parser.add_argument('--dry-run',    action='store_true', help='Simula sin modificar nada')
    parser.add_argument('--schedule',   action='store_true', help='Ejecuta cada 24h en bucle')

    args = parser.parse_args()

    if args.schedule:
        ejecutar_con_schedule(solo_json=args.solo_json)
    else:
        ok = ejecutar(solo_json=args.solo_json, dry_run=args.dry_run)
        sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
