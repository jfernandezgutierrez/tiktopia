# 🤖 Tiktopia Bot — Detector de productos virales

Detecta automáticamente productos virales en Google Trends, Reddit y Amazon Movers & Shakers, y los añade al store de Vue.

---

## ⚡ Instalación rápida

```bash
# 1. Entra a la carpeta del bot
cd tiktopia/bot

# 2. Instala dependencias
pip install -r requirements.txt

# 3. Crea tu archivo .env
copy .env.example .env
```

---

## ⚙️ Configuración (.env)

Abre el archivo `.env` y rellena:

### Reddit API (opcional pero recomendado)
1. Ve a https://www.reddit.com/prefs/apps
2. Haz clic en **"create another app"**
3. Selecciona tipo **"script"**
4. Nombre: `TiktopiaBot`
5. Redirect URI: `http://localhost`
6. Copia el `client_id` (debajo del nombre de la app) y el `client_secret`

```env
REDDIT_CLIENT_ID=abc123xyz
REDDIT_CLIENT_SECRET=secreto_aqui
REDDIT_USER_AGENT=TiktopiaBot/1.0 by tu_usuario
```

### Ruta al store de Vue
```env
# En Windows (ajusta a tu ruta real):
STORE_PATH=../src/stores/productos.js
```

---

## 🚀 Uso

### Prueba rápida (solo JSON, no toca el store)
```bash
python run.py --dry-run
```

### Ejecutar una vez (detecta y actualiza el store)
```bash
python run.py
```

### Solo generar el JSON (revisar antes de actualizar)
```bash
python run.py --solo-json
# Revisa el JSON en logs/detectados_FECHA.json
# Luego aplícalo manualmente:
python updater.py logs/detectados_FECHA.json
```

### Ejecutar en bucle cada 24h
```bash
python run.py --schedule
```

---

## 📁 Archivos generados

```
bot/
├── logs/
│   ├── bot_20240115.log              ← Log del día
│   └── detectados_20240115_0900.json ← Productos detectados
└── *.bak.*                           ← Backups del store antes de cada modificación
```

---

## 🔍 Cómo funciona

1. **Google Trends** — Detecta keywords de tus categorías que estén en pico de búsqueda en España esta semana
2. **Reddit** — Busca posts con muchos upvotes en subreddits relevantes (r/gadgets, r/SkincareAddiction, etc.)
3. **Amazon Movers & Shakers** — Scrapea la página de productos con mayor subida en ventas en Amazon España
4. **Scoring** — Cruza las 3 fuentes y calcula un viral score del 1 al 100
5. **Actualización** — Inserta los top productos en `productos.js` con todos los campos correctos

---

## ⚠️ Notas importantes

- **Revisa siempre el JSON antes de que toque el store** en producción
- Las imágenes detectadas son del CDN de Amazon y pueden cambiar
- El bot hace un **backup automático** del store antes de cada modificación (`*.bak.*`)
- Para restaurar un backup: renómbralo quitando `.bak.FECHA` al final
- Amazon Movers & Shakers puede bloquear el bot ocasionalmente — es normal, reintenta al cabo de unas horas
