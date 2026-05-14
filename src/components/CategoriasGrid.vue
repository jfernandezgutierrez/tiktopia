<template>
  <section class="categorias">
    <div class="container">
      <div class="categorias__header">
        <h2 class="section-title">Explora por <span class="text-gradient">Categoría</span></h2>
        <p class="section-subtitle">Encuentra lo que está arrasando en cada nicho</p>
      </div>
      <div class="categorias__grid">
        <RouterLink
          v-for="(cat, i) in store.categorias"
          :key="cat.id"
          :to="`/categoria/${cat.slug}`"
          class="cat-card"
          :style="{ '--delay': `${i * 0.08}s` }"
        >
          <div class="cat-card__emoji">{{ cat.emoji }}</div>
          <h3 class="cat-card__name">{{ cat.nombre }}</h3>
          <p class="cat-card__desc">{{ cat.descripcion }}</p>
          <div class="cat-card__count">
            {{ store.productosPorCategoria[cat.id]?.length || 0 }} productos
          </div>
          <div class="cat-card__arrow">→</div>
        </RouterLink>
      </div>
    </div>
  </section>
</template>

<script setup>
import { useProductosStore } from '@/stores/productos'
const store = useProductosStore()
</script>

<style scoped>
.categorias {
  padding: var(--space-20) 0;
}

.categorias__header {
  text-align: center;
  margin-bottom: var(--space-12);
}

.categorias__grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: var(--space-4);
}

.cat-card {
  background: var(--color-bg-card);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-xl);
  padding: var(--space-8) var(--space-6);
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
  cursor: pointer;
  transition: all var(--transition-base);
  position: relative;
  overflow: hidden;
  animation: fadeInUp 0.5s ease both;
  animation-delay: var(--delay, 0s);
}

.cat-card::before {
  content: '';
  position: absolute;
  inset: 0;
  background: var(--gradient-brand);
  opacity: 0;
  transition: opacity var(--transition-base);
}

.cat-card:hover {
  border-color: rgba(255, 0, 80, 0.5);
  transform: translateY(-4px);
  box-shadow: var(--shadow-lg), 0 0 30px rgba(255,0,80,0.1);
}

.cat-card:hover::before {
  opacity: 0.05;
}

.cat-card__emoji {
  font-size: 2.5rem;
  line-height: 1;
  position: relative;
  z-index: 1;
}

.cat-card__name {
  font-size: var(--font-size-xl);
  font-weight: 800;
  position: relative;
  z-index: 1;
}

.cat-card__desc {
  font-size: var(--font-size-sm);
  color: var(--color-text-muted);
  line-height: 1.5;
  position: relative;
  z-index: 1;
  flex: 1;
}

.cat-card__count {
  font-size: var(--font-size-xs);
  color: var(--color-text-subtle);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  position: relative;
  z-index: 1;
}

.cat-card__arrow {
  position: absolute;
  bottom: var(--space-6);
  right: var(--space-6);
  font-size: var(--font-size-xl);
  color: var(--color-text-subtle);
  transition: all var(--transition-base);
}

.cat-card:hover .cat-card__arrow {
  color: var(--color-primary);
  transform: translateX(4px);
}

@media (max-width: 1024px) {
  .categorias__grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .categorias__grid {
    grid-template-columns: 1fr;
  }
}
</style>
