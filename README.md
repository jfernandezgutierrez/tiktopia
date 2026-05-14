# 🔥 Tiktopia — Guía completa

> Web de productos virales de TikTok y redes sociales con monetización por afiliados de Amazon.

---

## 🚀 Instalación y arranque

```bash
# 1. Instalar dependencias
npm install

# 2. Servidor de desarrollo
npm run dev

# 3. Build para producción
npm run build

# 4. Preview del build
npm run preview
```

---

## 📁 Estructura del proyecto

```
tiktopia/
├── src/
│   ├── stores/
│   │   └── productos.js      ← ⭐ AQUÍ van productos y categorías
│   ├── components/
│   │   ├── AppHeader.vue     ← Cabecera y navegación
│   │   ├── AppFooter.vue     ← Pie de página y aviso legal
│   │   ├── HeroSection.vue   ← Sección principal del home
│   │   ├── ProductCard.vue   ← Tarjeta de producto en catálogo
│   │   ├── CategoriasGrid.vue← Grid de categorías en home
│   │   └── FiltrosBar.vue    ← Barra de filtros y búsqueda
│   ├── views/
│   │   ├── HomeView.vue      ← Página de inicio
│   │   ├── CatalogoView.vue  ← Catálogo con filtros
│   │   ├── ProductoView.vue  ← Página de detalle de producto
│   │   ├── CategoriaView.vue ← Página de categoría
│   │   └── NotFoundView.vue  ← Página 404
│   ├── router/index.js       ← Rutas de la web
│   ├── assets/css/main.css   ← Estilos globales y variables CSS
│   ├── App.vue               ← Componente raíz
│   └── main.js               ← Punto de entrada
├── public/
│   └── favicon.svg
├── index.html
├── vite.config.js
└── package.json
```

---

## ➕ Cómo añadir un producto

**El único archivo que necesitas editar es `src/stores/productos.js`.**

Copia este bloque dentro del array `productos` y rellena los campos:

```js
{
  id: 11,                          // ← Número único. Nunca repetir.
  nombre: 'Nombre del producto',
  slug: 'nombre-del-producto',     // ← URL amigable. Solo letras, números y guiones.
  categoria: 'gadgets',            // ← ID de categoría (ver lista abajo)
  precio: 29.99,                   // ← Precio actual en euros (número)
  precioAntes: 49.99,              // ← Precio antes de la oferta (o null si no hay)
  imagen: 'https://...',           // ← URL de la imagen principal
  imagenes: [                      // ← Array de imágenes para la galería del detalle
    'https://...',
    'https://...',
  ],
  descripcion: 'Descripción corta para la card (1-2 frases)',
  descripcionLarga: `
    <p>Descripción completa con HTML. Puedes usar:</p>
    <h3>Subtítulos</h3>
    <ul>
      <li>✅ Característica 1</li>
      <li>✅ Característica 2</li>
    </ul>
    <p>Más texto...</p>
  `,
  afiliado: 'https://www.amazon.es/dp/XXXXXXXXX?tag=TU-TAG-AQUI',
  tienda: 'Amazon',                // ← Nombre de la tienda que se muestra
  viralScore: 85,                  // ← Puntuación viral del 1 al 100
  badges: ['viral'],               // ← Ver lista de badges abajo
  tiktokUrl: null,                 // ← URL del vídeo de TikTok (o null)
  likes: '10.5M',                  // ← Visualizaciones en redes (string)
  destacado: false,                // ← true = aparece en el Hero de la home
  activo: true,                    // ← false = oculto (sin borrar)
  tags: ['tag1', 'tag2', 'tag3']   // ← Palabras clave para búsqueda
},
```

### ⚡ Campos rápidos de referencia

| Campo | Tipo | Obligatorio | Descripción |
|-------|------|-------------|-------------|
| `id` | número | ✅ | Único, nunca repetir |
| `nombre` | string | ✅ | Nombre del producto |
| `slug` | string | ✅ | URL: `nombre-del-producto` |
| `categoria` | string | ✅ | ID de categoría (ver abajo) |
| `precio` | número | ✅ | Precio en € |
| `precioAntes` | número/null | ❌ | Precio original para tachar |
| `imagen` | string | ✅ | URL imagen principal |
| `imagenes` | array | ✅ | Array de URLs para galería |
| `descripcion` | string | ✅ | Texto corto para card |
| `descripcionLarga` | HTML string | ✅ | Descripción completa (admite HTML) |
| `afiliado` | string | ✅ | URL de afiliado con tu tag |
| `tienda` | string | ✅ | Nombre de la tienda |
| `viralScore` | número 1-100 | ✅ | Puntuación viral |
| `badges` | array | ✅ | Etiquetas del producto |
| `tiktokUrl` | string/null | ❌ | URL vídeo TikTok |
| `likes` | string | ❌ | Ej: `"15.3M"` |
| `destacado` | boolean | ✅ | Aparece en hero si `true` |
| `activo` | boolean | ✅ | `false` = oculto |
| `tags` | array | ✅ | Palabras clave de búsqueda |

---

## 🏷️ Badges disponibles

Pon los que apliquen en el array `badges`:

| Badge | Código | Cuándo usarlo |
|-------|--------|---------------|
| 🔥 Viral | `'viral'` | Producto con muchas visualizaciones en TikTok |
| ✨ Nuevo | `'nuevo'` | Producto recién añadido |
| 🏷️ Oferta | `'oferta'` | Tiene precio rebajado (`precioAntes` relleno) |
| ⭐ Top | `'top'` | Mejor valorado o más vendido |
| ❌ Agotado | `'agotado'` | Sin stock (el botón de compra sigue activo) |

```js
badges: ['viral', 'oferta']     // Puedes combinar varios
badges: ['top']                 // O poner solo uno
badges: []                      // O ninguno
```

---

## 📂 Categorías disponibles

Estas son las categorías actuales y sus IDs:

| ID | Emoji | Nombre | Slug |
|----|-------|--------|------|
| `gadgets` | ⚡ | Gadgets | gadgets |
| `belleza` | ✨ | Belleza & Skin | belleza |
| `hogar` | 🏠 | Hogar | hogar |
| `fitness` | 💪 | Fitness | fitness |
| `cocina` | 🍳 | Cocina | cocina |
| `mascotas` | 🐾 | Mascotas | mascotas |

---

## ➕ Cómo añadir una categoría

En `src/stores/productos.js`, dentro del array `categorias`, añade:

```js
{
  id: 'tecnologia',               // ← ID único. Se usa en los productos.
  nombre: 'Tecnología',           // ← Nombre que se muestra
  slug: 'tecnologia',             // ← URL: /categoria/tecnologia
  emoji: '💻',                    // ← Emoji representativo
  descripcion: 'Los mejores gadgets tech que arrasan en TikTok'
},
```

Después, en los productos de esa categoría usa `categoria: 'tecnologia'`.

---

## 🔗 Cómo generar links de afiliado de Amazon

1. Regístrate en [afiliados-amazon.es](https://afiliados-amazon.es) (gratis)
2. Busca el producto en Amazon y copia su URL o ASIN (código tipo `B08XXXX`)
3. En el panel de afiliados, genera el link con tu tag personal
4. El link tendrá esta forma: `https://www.amazon.es/dp/B08XXXX?tag=tu-tag-21`
5. Pega ese link en el campo `afiliado` del producto

**Tu tag de afiliado** se ve así: `tiktopia-21` (Amazon España añade `-21` al final)

> ⚠️ **Importante:** Amazon exige por ley que avises que usas links de afiliado. El footer ya incluye el aviso obligatorio. No lo elimines.

---

## 🖼️ Cómo conseguir imágenes para los productos

### Opción 1 — Imágenes de Amazon (recomendado)
Busca el producto en Amazon, haz clic derecho en la imagen → "Copiar dirección de imagen". Pega esa URL en el campo `imagen`.

> ⚠️ Las imágenes de Amazon pueden cambiar. Para mayor estabilidad, descárgalas y súbelas a tu hosting.

### Opción 2 — Unsplash (placeholder gratuito)
Usa URLs de Unsplash para pruebas: `https://images.unsplash.com/photo-XXXX?w=600&q=80`

### Opción 3 — Tus propias imágenes
Guárdalas en `public/images/` y referéncialas como `/images/mi-producto.jpg`

---

## 🎛️ Opciones de configuración rápida

### Cambiar el número de productos en el Hero de la home
En `src/views/HomeView.vue`:
```js
// Cambia el número 6 por los que quieras mostrar
.slice(0, 6)
```

### Cambiar el orden por defecto del catálogo
En `src/stores/productos.js`:
```js
const ordenPor = ref('viralScore') // opciones: viralScore | precio-asc | precio-desc | nombre
```

### Ocultar un producto sin borrarlo
```js
activo: false   // El producto no aparece en ningún listado
```

### Marcar un producto como destacado en el Hero
```js
destacado: true  // Aparece en la sección de productos del Hero (máx 3 se muestran)
```

---

## 🚀 Despliegue

### Netlify (recomendado — gratis)
1. Sube el proyecto a GitHub
2. Conecta el repo en [netlify.com](https://netlify.com)
3. Build command: `npm run build`
4. Publish directory: `dist`
5. Apunta tu dominio `tiktopia.es` a Netlify

### Vercel (también gratis)
1. Sube a GitHub
2. Importa en [vercel.com](https://vercel.com)
3. Framework: `Vite`
4. Apunta `tiktopia.es` a Vercel

### Configuración de dominio
Para que las rutas funcionen correctamente en producción, asegúrate de configurar los redirects en tu hosting:
- **Netlify:** Crea un archivo `public/_redirects` con: `/* /index.html 200`
- **Apache:** Añade `.htaccess` con `RewriteRule` hacia `index.html`

---

## 💰 Tips para maximizar comisiones

1. **Productos de precio medio-alto** — Las comisiones en % son las mismas, pero ganas más en absoluto. Un producto de 100€ al 3% = 3€ vs uno de 10€ = 0.30€.

2. **Temporadas** — Añade productos específicos de temporada: Navidad, Reyes, Black Friday, verano...

3. **Categorías con mayor comisión en Amazon:**
   - Belleza y cuidado personal: 5-10%
   - Electrónica: 1-3%
   - Hogar y cocina: 3-5%
   - Moda: 5-10%
   - Deportes: 3-5%

4. **Vídeos TikTok** — Cuando añadas el campo `tiktokUrl` de un vídeo que realmente arrasa, la credibilidad del producto aumenta.

5. **Viral Score alto** — Pon un `viralScore` honesto. Los usuarios confían más y hacen clic más.

---

## 📞 Soporte

Web: [tiktopia.es](https://tiktopia.es)  
Email: hola@tiktopia.es
