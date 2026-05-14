<template>
  <div class="home">
    <!-- Hero -->
    <HeroSection />

    <!-- Trending now -->
    <section class="section-trending">
      <div class="container">
        <div class="section-head">
          <div>
            <h2 class="section-title">🔥 Trending <span class="text-gradient">Ahora</span></h2>
            <p class="section-subtitle">Los más vistos y compartidos esta semana</p>
          </div>
          <RouterLink to="/catalogo" class="btn btn-secondary">
            Ver todos →
          </RouterLink>
        </div>
        <div class="products-grid">
          <ProductCard
            v-for="(prod, i) in trending"
            :key="prod.id"
            :producto="prod"
            :style="{ animationDelay: `${i * 0.1}s` }"
            class="animate-fade-in-up"
          />
        </div>
      </div>
    </section>

    <!-- Categorías -->
    <CategoriasGrid />

    <!-- Banner afiliado -->
    <section class="banner-afiliado">
      <div class="container">
        <div class="banner-inner">
          <div class="banner-icon">🛡️</div>
          <div class="banner-text">
            <h3>Compra 100% segura en Amazon</h3>
            <p>Todos los links llevan a Amazon.es. Nosotros ganamos una pequeña comisión sin coste adicional para ti. ¡Gracias por apoyar a Tiktopia!</p>
          </div>
          <RouterLink to="/catalogo" class="btn btn-primary">
            Ver productos →
          </RouterLink>
        </div>
      </div>
    </section>

    <!-- Ofertas del día -->
    <section class="section-ofertas" v-if="ofertas.length">
      <div class="container">
        <div class="section-head">
          <div>
            <h2 class="section-title">🏷️ Ofertas <span class="text-gradient">del Día</span></h2>
            <p class="section-subtitle">Precios rebajados en productos virales</p>
          </div>
        </div>
        <div class="products-grid">
          <ProductCard
            v-for="prod in ofertas"
            :key="prod.id"
            :producto="prod"
          />
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useProductosStore } from '@/stores/productos'
import HeroSection from '@/components/HeroSection.vue'
import CategoriasGrid from '@/components/CategoriasGrid.vue'
import ProductCard from '@/components/ProductCard.vue'

const store = useProductosStore()

const trending = computed(() =>
  [...store.productosActivos]
    .sort((a, b) => b.viral_score - a.viral_score)
    .slice(0, 6)
)

const ofertas = computed(() =>
  store.productosActivos
    .filter(p => p.badges.includes('oferta'))
    .slice(0, 3)
)
</script>

<style scoped>
.section-trending,
.section-ofertas {
  padding: var(--space-20) 0;
}

.section-head {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  margin-bottom: var(--space-10);
  gap: var(--space-4);
}

/* Banner */
.banner-afiliado {
  padding: var(--space-8) 0;
}

.banner-inner {
  background: var(--color-bg-elevated);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-xl);
  padding: var(--space-8) var(--space-10);
  display: flex;
  align-items: center;
  gap: var(--space-6);
}

.banner-icon {
  font-size: 3rem;
  flex-shrink: 0;
}

.banner-text {
  flex: 1;
}

.banner-text h3 {
  font-size: var(--font-size-xl);
  font-weight: 700;
  margin-bottom: var(--space-2);
}

.banner-text p {
  font-size: var(--font-size-sm);
  color: var(--color-text-muted);
  line-height: 1.6;
}

@media (max-width: 768px) {
  .section-head {
    flex-direction: column;
    align-items: flex-start;
  }

  .banner-inner {
    flex-direction: column;
    text-align: center;
    padding: var(--space-6);
  }
}
</style>
