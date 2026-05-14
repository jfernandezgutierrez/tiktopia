<template>
  <section class="hero">
    <!-- Fondo animado -->
    <div class="hero__bg">
      <div class="hero__blob hero__blob--1"></div>
      <div class="hero__blob hero__blob--2"></div>
      <div class="hero__blob hero__blob--3"></div>
    </div>

    <div class="container">
      <div class="hero__inner">
        <!-- Texto principal -->
        <div class="hero__content">
          <div class="hero__badge">
            <span class="badge badge-viral">🔥 #Trending Now</span>
          </div>
          <h1 class="hero__title">
            Los productos más<br />
            <span class="text-gradient">virales de TikTok</span><br />
            en un solo lugar
          </h1>
          <p class="hero__subtitle">
            Descubre antes que nadie los productos que arrasan en redes sociales.
            Comparamos precios y te llevamos directo a Amazon.
          </p>
          <div class="hero__actions">
            <RouterLink to="/catalogo" class="btn btn-primary btn-lg animate-glow">
              🔥 Ver Trending
            </RouterLink>
            <RouterLink to="/categoria/gadgets" class="btn btn-secondary btn-lg">
              ⚡ Gadgets Virales
            </RouterLink>
          </div>

          <!-- Stats -->
          <div class="hero__stats">
            <div class="stat">
              <span class="stat__number">{{ store.productosActivos.length }}+</span>
              <span class="stat__label">Productos virales</span>
            </div>
            <div class="stat__divider"></div>
            <div class="stat">
              <span class="stat__number">{{ store.categorias.length }}</span>
              <span class="stat__label">Categorías</span>
            </div>
            <div class="stat__divider"></div>
            <div class="stat">
              <span class="stat__number">Amazon</span>
              <span class="stat__label">Compra segura</span>
            </div>
          </div>
        </div>

        <!-- Productos destacados -->
        <div class="hero__products" v-if="store.productosDestacados.length">
          <div class="hero__products-grid">
            <div
              v-for="(prod, i) in store.productosDestacados.slice(0, 3)"
              :key="prod.id"
              class="hero__product-card"
              :class="`hero__product-card--${i}`"
              @click="$router.push(`/producto/${prod.slug}`)"
            >
              <img :src="prod.imagen" :alt="prod.nombre" loading="lazy" />
              <div class="hero__product-info">
                <span class="badge badge-viral">🔥 {{ prod.viralScore }}/100</span>
                <p class="hero__product-name">{{ prod.nombre }}</p>
                <p class="hero__product-price">{{ formatPrice(prod.precio) }}</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Ticker de categorías -->
    <div class="hero__ticker">
      <div class="ticker__track">
        <span
          v-for="cat in [...store.categorias, ...store.categorias]"
          :key="`${cat.id}-${Math.random()}`"
          class="ticker__item"
          @click="$router.push(`/categoria/${cat.slug}`)"
        >
          {{ cat.emoji }} {{ cat.nombre }}
        </span>
      </div>
    </div>
  </section>
</template>

<script setup>
import { useProductosStore } from '@/stores/productos'

const store = useProductosStore()

function formatPrice(price) {
  return new Intl.NumberFormat('es-ES', { style: 'currency', currency: 'EUR' }).format(price)
}
</script>

<style scoped>
.hero {
  position: relative;
  min-height: 90vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  overflow: hidden;
  background: var(--gradient-hero);
  padding: var(--space-16) 0 0;
}

/* Blobs de fondo */
.hero__bg {
  position: absolute;
  inset: 0;
  pointer-events: none;
}

.hero__blob {
  position: absolute;
  border-radius: 50%;
  filter: blur(80px);
  opacity: 0.15;
  animation: float 6s ease-in-out infinite;
}

.hero__blob--1 {
  width: 600px;
  height: 600px;
  background: var(--color-primary);
  top: -200px;
  right: -100px;
  animation-delay: 0s;
}

.hero__blob--2 {
  width: 400px;
  height: 400px;
  background: var(--color-secondary);
  bottom: 0;
  left: -100px;
  animation-delay: 2s;
}

.hero__blob--3 {
  width: 300px;
  height: 300px;
  background: var(--color-accent);
  top: 50%;
  left: 50%;
  animation-delay: 4s;
}

/* Inner */
.hero__inner {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--space-12);
  align-items: center;
  position: relative;
  z-index: 1;
}

/* Content */
.hero__content {
  display: flex;
  flex-direction: column;
  gap: var(--space-6);
}

.hero__badge {
  display: flex;
}

.hero__title {
  font-size: clamp(2rem, 5vw, 3.5rem);
  font-weight: 900;
  line-height: 1.1;
  letter-spacing: -0.03em;
}

.hero__subtitle {
  font-size: var(--font-size-lg);
  color: var(--color-text-muted);
  line-height: 1.6;
  max-width: 480px;
}

.hero__actions {
  display: flex;
  gap: var(--space-4);
  flex-wrap: wrap;
}

/* Stats */
.hero__stats {
  display: flex;
  align-items: center;
  gap: var(--space-6);
  padding-top: var(--space-4);
}

.stat {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.stat__number {
  font-size: var(--font-size-xl);
  font-weight: 900;
  color: var(--color-text);
}

.stat__label {
  font-size: var(--font-size-xs);
  color: var(--color-text-subtle);
  text-transform: uppercase;
  letter-spacing: 0.08em;
}

.stat__divider {
  width: 1px;
  height: 40px;
  background: var(--color-border);
}

/* Productos hero */
.hero__products {
  position: relative;
}

.hero__products-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  grid-template-rows: auto auto;
  gap: var(--space-3);
}

.hero__product-card {
  background: var(--color-bg-card);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  overflow: hidden;
  cursor: pointer;
  transition: all var(--transition-base);
  position: relative;
}

.hero__product-card:hover {
  border-color: rgba(255, 0, 80, 0.5);
  transform: translateY(-4px);
  box-shadow: var(--shadow-glow-red);
}

.hero__product-card img {
  width: 100%;
  aspect-ratio: 1;
  object-fit: cover;
}

.hero__product-card--0 {
  grid-column: 1;
  grid-row: 1 / 3;
  animation: float 4s ease-in-out infinite;
}

.hero__product-card--1 {
  grid-column: 2;
  grid-row: 1;
  animation: float 4s ease-in-out infinite 1s;
}

.hero__product-card--2 {
  grid-column: 2;
  grid-row: 2;
  animation: float 4s ease-in-out infinite 2s;
}

.hero__product-info {
  padding: var(--space-3);
  background: var(--gradient-card);
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  display: flex;
  flex-direction: column;
  gap: var(--space-1);
}

.hero__product-name {
  font-size: var(--font-size-xs);
  font-weight: 700;
  color: white;
  display: -webkit-box;
  -webkit-line-clamp: 1;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.hero__product-price {
  font-size: var(--font-size-sm);
  font-weight: 800;
  color: white;
}

/* Ticker */
.hero__ticker {
  position: relative;
  overflow: hidden;
  padding: var(--space-4) 0;
  background: linear-gradient(180deg, transparent, rgba(255,0,80,0.05));
  border-top: 1px solid var(--color-border);
  margin-top: var(--space-12);
}

.hero__ticker::before,
.hero__ticker::after {
  content: '';
  position: absolute;
  top: 0;
  bottom: 0;
  width: 100px;
  z-index: 1;
}

.hero__ticker::before {
  left: 0;
  background: linear-gradient(to right, var(--color-bg), transparent);
}

.hero__ticker::after {
  right: 0;
  background: linear-gradient(to left, var(--color-bg), transparent);
}

.ticker__track {
  display: flex;
  gap: var(--space-8);
  animation: ticker 20s linear infinite;
  white-space: nowrap;
}

.ticker__item {
  font-size: var(--font-size-sm);
  font-weight: 600;
  color: var(--color-text-muted);
  cursor: pointer;
  transition: color var(--transition-fast);
  padding: var(--space-1) var(--space-3);
  background: var(--color-bg-elevated);
  border-radius: var(--radius-full);
  border: 1px solid var(--color-border);
  flex-shrink: 0;
}

.ticker__item:hover {
  color: var(--color-text);
  border-color: var(--color-primary);
}

@keyframes ticker {
  from { transform: translateX(0); }
  to { transform: translateX(-50%); }
}

/* Responsive */
@media (max-width: 1024px) {
  .hero__inner {
    grid-template-columns: 1fr;
  }

  .hero__products {
    display: none;
  }
}

@media (max-width: 640px) {
  .hero {
    min-height: auto;
    padding: var(--space-10) 0 0;
  }

  .hero__stats {
    gap: var(--space-4);
  }

  .hero__actions {
    flex-direction: column;
  }

  .hero__actions .btn {
    text-align: center;
    justify-content: center;
  }
}
</style>
