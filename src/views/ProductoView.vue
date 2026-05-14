<template>
  <div class="producto-page" v-if="producto">
    <div class="container">
      <!-- Breadcrumb -->
      <nav class="breadcrumb" aria-label="Ruta">
        <RouterLink to="/" class="breadcrumb__item">Inicio</RouterLink>
        <span class="breadcrumb__sep">›</span>
        <RouterLink to="/catalogo" class="breadcrumb__item">Catálogo</RouterLink>
        <span class="breadcrumb__sep">›</span>
        <RouterLink
          v-if="categoria"
          :to="`/categoria/${categoria.slug}`"
          class="breadcrumb__item"
        >{{ categoria.nombre }}</RouterLink>
        <span class="breadcrumb__sep">›</span>
        <span class="breadcrumb__current">{{ producto.nombre }}</span>
      </nav>

      <div class="producto__grid">
        <!-- Galería -->
        <div class="producto__gallery">
          <div class="gallery__main">
            <img
              :src="imagenActiva"
              :alt="producto.nombre"
              class="gallery__main-img"
            />
            <!-- Badges sobre imagen -->
            <div class="gallery__badges">
              <span
                v-for="badge in producto.badges"
                :key="badge"
                :class="`badge badge-${badge}`"
              >{{ badgeLabel(badge) }}</span>
            </div>
          </div>

          <!-- Thumbnails -->
          <div class="gallery__thumbs" v-if="producto.imagenes.length > 1">
            <button
              v-for="(img, i) in producto.imagenes"
              :key="i"
              class="gallery__thumb"
              :class="{ active: imagenActiva === img }"
              @click="imagenActiva = img"
            >
              <img :src="img" :alt="`${producto.nombre} imagen ${i+1}`" />
            </button>
          </div>
        </div>

        <!-- Info -->
        <div class="producto__info">
          <!-- Categoría -->
          <div class="producto__meta">
            <RouterLink
              v-if="categoria"
              :to="`/categoria/${categoria.slug}`"
              class="producto__cat-tag"
            >
              {{ categoria.emoji }} {{ categoria.nombre }}
            </RouterLink>
          </div>

          <h1 class="producto__name">{{ producto.nombre }}</h1>

          <!-- Viral score -->
          <div class="producto__viral">
            <div class="viral-header">
              <span class="viral-label">🔥 Viral Score</span>
              <span class="viral-value">{{ producto.viralScore }}/100</span>
            </div>
            <div class="viral-bar">
              <div class="viral-bar-fill" :style="{ width: producto.viralScore + '%' }"></div>
            </div>
            <div class="viral-likes" v-if="producto.likes">
              ❤️ <strong>{{ producto.likes }}</strong> visualizaciones en redes sociales
            </div>
          </div>

          <!-- Precio -->
          <div class="producto__precio">
            <span class="precio-actual">{{ formatPrice(producto.precio) }}</span>
            <div class="precio-extras" v-if="producto.precioAntes">
              <span class="precio-antes">{{ formatPrice(producto.precioAntes) }}</span>
              <span class="precio-ahorro">Ahorras {{ formatPrice(producto.precioAntes - producto.precio) }} ({{ descuento }}%)</span>
            </div>
            <p class="precio-nota">En {{ producto.tienda }} · Precio actualizado</p>
          </div>

          <!-- CTA principal -->
          <div class="producto__cta">
            <a
              :href="producto.afiliado"
              target="_blank"
              rel="noopener noreferrer sponsored"
              class="btn btn-primary btn-lg cta-main animate-glow"
              @click="registrarClic"
            >
              🛒 Comprar en {{ producto.tienda }}
            </a>
            <p class="cta-disclaimer">
              🔗 Link de afiliado — comprando a través de este enlace nos ayudas a mantener Tiktopia sin coste adicional para ti.
            </p>
          </div>

          <!-- Features rápidas -->
          <div class="producto__features">
            <template v-if="producto.tienda === 'AliExpress'">
              <div class="feature">
                <span class="feature__icon">🚚</span>
                <span>Envío a España disponible</span>
              </div>
              <div class="feature">
                <span class="feature__icon">🔒</span>
                <span>Compra segura en AliExpress</span>
              </div>
              <div class="feature">
                <span class="feature__icon">↩️</span>
                <span>Protección al comprador</span>
              </div>
            </template>
            <template v-else>
              <div class="feature">
                <span class="feature__icon">✅</span>
                <span>Envío rápido con Prime</span>
              </div>
              <div class="feature">
                <span class="feature__icon">🔒</span>
                <span>Compra segura en Amazon</span>
              </div>
              <div class="feature">
                <span class="feature__icon">↩️</span>
                <span>Devolución en 30 días</span>
              </div>
            </template>
            <div class="feature">
              <span class="feature__icon">⭐</span>
              <span>Miles de valoraciones verificadas</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Descripción larga -->
      <div class="producto__description">
        <h2 class="desc-title">Sobre este producto</h2>
        <div class="desc-content" v-html="producto.descripcionLarga"></div>
      </div>

      <!-- Tags -->
      <div class="producto__tags" v-if="producto.tags?.length">
        <h3 class="tags-title">Relacionado con:</h3>
        <div class="tags-list">
          <span
            v-for="tag in producto.tags"
            :key="tag"
            class="tag"
            @click="buscarTag(tag)"
          >#{{ tag }}</span>
        </div>
      </div>

      <!-- Productos relacionados -->
      <section class="producto__relacionados" v-if="relacionados.length">
        <h2 class="section-title">También te puede <span class="text-gradient">gustar</span></h2>
        <div class="products-grid">
          <ProductCard
            v-for="prod in relacionados"
            :key="prod.id"
            :producto="prod"
          />
        </div>
      </section>

      <!-- CTA flotante mobile -->
      <div class="cta-flotante">
        <div class="cta-flotante__info">
          <span class="cta-flotante__name">{{ producto.nombre }}</span>
          <span class="cta-flotante__price">{{ formatPrice(producto.precio) }}</span>
        </div>
        <a
          :href="producto.afiliado"
          target="_blank"
          rel="noopener noreferrer sponsored"
          class="btn btn-primary"
          @click="registrarClic"
        >
          Comprar →
        </a>
      </div>
    </div>
  </div>

  <!-- 404 producto -->
  <div v-else class="not-found-product">
    <div class="container">
      <div class="empty-state">
        <div class="empty-icon">😕</div>
        <h2>Producto no encontrado</h2>
        <p>Este producto no existe o ha sido eliminado</p>
        <RouterLink to="/catalogo" class="btn btn-primary">Ver catálogo</RouterLink>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useProductosStore } from '@/stores/productos'
import { supabase } from '@/supabase'
import ProductCard from '@/components/ProductCard.vue'

const route = useRoute()
const router = useRouter()
const store = useProductosStore()

const producto = computed(() => store.getProductoPorSlug(route.params.slug))
const categoria = computed(() =>
  producto.value ? store.categorias.find(c => c.id === producto.value.categoria) : null
)

const imagenActiva = ref(null)

watch(producto, (p) => {
  if (p) imagenActiva.value = p.imagenes[0] || p.imagen
}, { immediate: true })

const descuento = computed(() => {
  if (!producto.value?.precioAntes) return null
  return Math.round((1 - producto.value.precio / producto.value.precioAntes) * 100)
})

const relacionados = computed(() => {
  if (!producto.value) return []
  return store.productosActivos
    .filter(p => p.id !== producto.value.id && p.categoria === producto.value.categoria)
    .slice(0, 4)
})

function formatPrice(price) {
  return new Intl.NumberFormat('es-ES', { style: 'currency', currency: 'EUR' }).format(price)
}

function badgeLabel(badge) {
  const labels = {
    viral: '🔥 Viral', nuevo: '✨ Nuevo',
    oferta: '🏷️ Oferta', top: '⭐ Top', agotado: '❌ Agotado'
  }
  return labels[badge] || badge
}

function buscarTag(tag) {
  store.setBusqueda(tag)
  router.push('/catalogo')
}

async function registrarClic() {
  if (!producto.value) return
  await supabase.from('clicks').insert({
    producto_id: producto.value.id,
    tienda:      producto.value.tienda || 'Amazon'
  })
}
</script>

<style scoped>
.producto-page {
  padding: var(--space-8) 0 120px;
}

/* Breadcrumb */
.breadcrumb {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  margin-bottom: var(--space-8);
  flex-wrap: wrap;
}

.breadcrumb__item {
  font-size: var(--font-size-sm);
  color: var(--color-text-muted);
  transition: color var(--transition-fast);
}

.breadcrumb__item:hover { color: var(--color-text); }

.breadcrumb__sep {
  color: var(--color-text-subtle);
  font-size: var(--font-size-sm);
}

.breadcrumb__current {
  font-size: var(--font-size-sm);
  color: var(--color-text);
  font-weight: 500;
}

/* Grid */
.producto__grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-12);
  margin-bottom: var(--space-16);
  align-items: start;
}

/* Gallery */
.gallery__main {
  position: relative;
  border-radius: var(--radius-xl);
  overflow: hidden;
  background: var(--color-bg-card);
  aspect-ratio: 1;
}

.gallery__main-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.gallery__badges {
  position: absolute;
  top: var(--space-4);
  left: var(--space-4);
  display: flex;
  gap: var(--space-2);
  flex-wrap: wrap;
}

.gallery__thumbs {
  display: flex;
  gap: var(--space-3);
  margin-top: var(--space-3);
}

.gallery__thumb {
  width: 72px;
  height: 72px;
  border-radius: var(--radius-md);
  overflow: hidden;
  border: 2px solid var(--color-border);
  cursor: pointer;
  transition: all var(--transition-fast);
  flex-shrink: 0;
}

.gallery__thumb:hover,
.gallery__thumb.active {
  border-color: var(--color-primary);
}

.gallery__thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* Info */
.producto__info {
  display: flex;
  flex-direction: column;
  gap: var(--space-6);
  position: sticky;
  top: calc(var(--header-height) + var(--space-4));
}

.producto__meta {
  display: flex;
  gap: var(--space-2);
}

.producto__cat-tag {
  display: inline-flex;
  align-items: center;
  gap: var(--space-1);
  padding: var(--space-1) var(--space-3);
  border-radius: var(--radius-full);
  background: var(--color-bg-elevated);
  border: 1px solid var(--color-border);
  font-size: var(--font-size-xs);
  color: var(--color-text-muted);
  font-weight: 600;
  transition: all var(--transition-fast);
}

.producto__cat-tag:hover {
  border-color: var(--color-primary);
  color: var(--color-primary);
}

.producto__name {
  font-size: clamp(1.5rem, 3vw, 2rem);
  font-weight: 900;
  line-height: 1.2;
}

/* Viral */
.producto__viral {
  background: var(--color-bg-elevated);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: var(--space-4);
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
}

.viral-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.viral-label {
  font-size: var(--font-size-sm);
  font-weight: 600;
  color: var(--color-text-muted);
}

.viral-value {
  font-size: var(--font-size-lg);
  font-weight: 900;
  background: var(--gradient-brand);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.viral-likes {
  font-size: var(--font-size-sm);
  color: var(--color-text-muted);
}

/* Precio */
.producto__precio {
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
}

.precio-actual {
  font-size: var(--font-size-4xl);
  font-weight: 900;
  color: var(--color-text);
}

.precio-extras {
  display: flex;
  align-items: center;
  gap: var(--space-3);
}

.precio-antes {
  font-size: var(--font-size-base);
  color: var(--color-text-subtle);
  text-decoration: line-through;
}

.precio-ahorro {
  font-size: var(--font-size-sm);
  font-weight: 700;
  color: #ffd700;
}

.precio-nota {
  font-size: var(--font-size-xs);
  color: var(--color-text-subtle);
}

/* CTA */
.producto__cta {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
}

.cta-main {
  width: 100%;
  justify-content: center;
  font-size: var(--font-size-lg);
  padding: var(--space-5);
}

.cta-disclaimer {
  font-size: var(--font-size-xs);
  color: var(--color-text-subtle);
  line-height: 1.5;
}

/* Features */
.producto__features {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-3);
}

.feature {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  font-size: var(--font-size-sm);
  color: var(--color-text-muted);
}

.feature__icon { font-size: 1rem; }

/* Description */
.producto__description {
  background: var(--color-bg-card);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-xl);
  padding: var(--space-10);
  margin-bottom: var(--space-8);
}

.desc-title {
  font-size: var(--font-size-2xl);
  font-weight: 800;
  margin-bottom: var(--space-6);
}

.desc-content {
  color: var(--color-text-muted);
  line-height: 1.8;
}

.desc-content :deep(h3) {
  font-size: var(--font-size-xl);
  font-weight: 700;
  color: var(--color-text);
  margin: var(--space-6) 0 var(--space-3);
}

.desc-content :deep(p) {
  margin-bottom: var(--space-4);
}

.desc-content :deep(ul) {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
  margin-bottom: var(--space-4);
}

.desc-content :deep(li) {
  font-size: var(--font-size-sm);
}

.desc-content :deep(strong) {
  color: var(--color-text);
  font-weight: 700;
}

/* Tags */
.producto__tags {
  margin-bottom: var(--space-12);
}

.tags-title {
  font-size: var(--font-size-sm);
  font-weight: 600;
  color: var(--color-text-subtle);
  margin-bottom: var(--space-3);
  text-transform: uppercase;
  letter-spacing: 0.08em;
}

.tags-list {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-2);
}

.tag {
  padding: var(--space-1) var(--space-3);
  border-radius: var(--radius-full);
  background: var(--color-bg-elevated);
  border: 1px solid var(--color-border);
  font-size: var(--font-size-sm);
  color: var(--color-text-muted);
  cursor: pointer;
  transition: all var(--transition-fast);
}

.tag:hover {
  border-color: var(--color-secondary);
  color: var(--color-secondary);
}

/* Relacionados */
.producto__relacionados {
  padding-top: var(--space-12);
  border-top: 1px solid var(--color-border);
  margin-top: var(--space-4);
}

.producto__relacionados .section-title {
  margin-bottom: var(--space-8);
}

/* CTA flotante mobile */
.cta-flotante {
  display: none;
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  z-index: 100;
  background: var(--color-bg-card);
  border-top: 1px solid var(--color-border);
  padding: var(--space-4) var(--space-4) calc(var(--space-4) + env(safe-area-inset-bottom));
  align-items: center;
  gap: var(--space-4);
}

.cta-flotante__info {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.cta-flotante__name {
  font-size: var(--font-size-xs);
  color: var(--color-text-muted);
  display: -webkit-box;
  -webkit-line-clamp: 1;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.cta-flotante__price {
  font-size: var(--font-size-lg);
  font-weight: 800;
}

/* Empty */
.not-found-product {
  padding: var(--space-20) 0;
}

.empty-state {
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-4);
}

.empty-icon { font-size: 4rem; }

/* Responsive */
@media (max-width: 1024px) {
  .producto__grid {
    grid-template-columns: 1fr;
    gap: var(--space-8);
  }

  .producto__info {
    position: static;
  }

  .cta-flotante {
    display: flex;
  }
}

@media (max-width: 640px) {
  .producto-page {
    padding-bottom: 140px;
  }

  .producto__features {
    grid-template-columns: 1fr;
  }
}
</style>
