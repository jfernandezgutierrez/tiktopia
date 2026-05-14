<template>
  <article class="product-card" @click="irADetalle">
    <!-- Imagen -->
    <div class="product-card__image-wrap">
      <img
        :src="producto.imagen"
        :alt="producto.nombre"
        class="product-card__image"
        loading="lazy"
      />
      <!-- Badges -->
      <div class="product-card__badges">
        <span
          v-for="badge in producto.badges"
          :key="badge"
          :class="`badge badge-${badge}`"
        >
          {{ badgeLabel(badge) }}
        </span>
      </div>
      <!-- Viral score chip -->
      <div class="product-card__score">
        <span class="score-fire">🔥</span>
        <span class="score-number">{{ producto.viralScore }}</span>
      </div>
    </div>

    <!-- Info -->
    <div class="product-card__body">
      <p class="product-card__category">{{ categoriaEmoji }} {{ categoriaNombre }}</p>
      <h3 class="product-card__name">{{ producto.nombre }}</h3>
      <p class="product-card__desc">{{ producto.descripcion }}</p>

      <!-- Likes -->
      <div class="product-card__likes" v-if="producto.likes">
        <span class="likes-icon">❤️</span>
        <span class="likes-count">{{ producto.likes }} views</span>
      </div>

      <!-- Viral bar -->
      <div class="product-card__viral">
        <div class="viral-bar">
          <div class="viral-bar-fill" :style="{ width: producto.viralScore + '%' }"></div>
        </div>
      </div>

      <!-- Precio + CTA -->
      <div class="product-card__footer">
        <div class="product-card__prices">
          <span class="price-current">{{ formatPrice(producto.precio) }}</span>
          <span v-if="producto.precioAntes" class="price-before">{{ formatPrice(producto.precioAntes) }}</span>
          <span v-if="descuento" class="price-discount">-{{ descuento }}%</span>
        </div>
        <a
          :href="producto.afiliado"
          target="_blank"
          rel="noopener noreferrer sponsored"
          class="btn btn-primary btn-sm product-card__btn"
          @click.stop
        >
          Ver en {{ producto.tienda }} →
        </a>
      </div>
    </div>
  </article>
</template>

<script setup>
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import { useProductosStore } from '@/stores/productos'

const props = defineProps({
  producto: {
    type: Object,
    required: true
  }
})

const router = useRouter()
const store = useProductosStore()

const categoria = computed(() =>
  store.categorias.find(c => c.id === props.producto.categoria)
)

const categoriaNombre = computed(() => categoria.value?.nombre || '')
const categoriaEmoji = computed(() => categoria.value?.emoji || '')

const descuento = computed(() => {
  if (!props.producto.precioAntes) return null
  return Math.round((1 - props.producto.precio / props.producto.precioAntes) * 100)
})

function formatPrice(price) {
  return new Intl.NumberFormat('es-ES', { style: 'currency', currency: 'EUR' }).format(price)
}

function irADetalle() {
  router.push(`/producto/${props.producto.slug}`)
}

function badgeLabel(badge) {
  const labels = {
    viral: '🔥 Viral',
    nuevo: '✨ Nuevo',
    oferta: '🏷️ Oferta',
    top: '⭐ Top',
    agotado: '❌ Agotado'
  }
  return labels[badge] || badge
}
</script>

<style scoped>
.product-card {
  background: var(--color-bg-card);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  overflow: hidden;
  cursor: pointer;
  transition: all var(--transition-base);
  display: flex;
  flex-direction: column;
}

.product-card:hover {
  border-color: rgba(255, 0, 80, 0.4);
  transform: translateY(-4px);
  box-shadow: var(--shadow-lg), 0 0 30px rgba(255,0,80,0.1);
}

/* Image */
.product-card__image-wrap {
  position: relative;
  aspect-ratio: 1;
  overflow: hidden;
  background: var(--color-bg-elevated);
}

.product-card__image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform var(--transition-slow);
}

.product-card:hover .product-card__image {
  transform: scale(1.05);
}

/* Badges */
.product-card__badges {
  position: absolute;
  top: var(--space-3);
  left: var(--space-3);
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-1);
}

/* Viral score */
.product-card__score {
  position: absolute;
  top: var(--space-3);
  right: var(--space-3);
  background: rgba(0,0,0,0.7);
  backdrop-filter: blur(8px);
  border-radius: var(--radius-full);
  padding: 4px 10px;
  display: flex;
  align-items: center;
  gap: 4px;
  border: 1px solid rgba(255,255,255,0.1);
}

.score-fire { font-size: 0.8rem; }
.score-number {
  font-size: var(--font-size-xs);
  font-weight: 800;
  color: white;
}

/* Body */
.product-card__body {
  padding: var(--space-4);
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
  flex: 1;
}

.product-card__category {
  font-size: var(--font-size-xs);
  color: var(--color-text-subtle);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  font-weight: 600;
}

.product-card__name {
  font-size: var(--font-size-base);
  font-weight: 700;
  line-height: 1.3;
  color: var(--color-text);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.product-card__desc {
  font-size: var(--font-size-xs);
  color: var(--color-text-muted);
  line-height: 1.5;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  flex: 1;
}

/* Likes */
.product-card__likes {
  display: flex;
  align-items: center;
  gap: var(--space-1);
}

.likes-icon { font-size: 0.8rem; }
.likes-count {
  font-size: var(--font-size-xs);
  color: var(--color-text-subtle);
  font-weight: 500;
}

/* Viral bar */
.product-card__viral {
  padding: var(--space-1) 0;
}

/* Footer */
.product-card__footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--space-2);
  padding-top: var(--space-2);
  border-top: 1px solid var(--color-border);
  margin-top: auto;
}

.product-card__prices {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.price-current {
  font-size: var(--font-size-lg);
  font-weight: 800;
  color: var(--color-text);
}

.price-before {
  font-size: var(--font-size-xs);
  color: var(--color-text-subtle);
  text-decoration: line-through;
}

.price-discount {
  font-size: var(--font-size-xs);
  font-weight: 700;
  color: #ffd700;
}

.product-card__btn {
  flex-shrink: 0;
  font-size: 0.65rem;
  padding: var(--space-2) var(--space-3);
}
</style>
