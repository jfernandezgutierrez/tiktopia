<template>
  <div class="catalogo-page">
    <div class="container">
      <!-- Header -->
      <div class="catalogo-header">
        <h1 class="section-title">Catálogo <span class="text-gradient">Viral</span></h1>
        <p class="section-subtitle">{{ store.productosActivos.length }} productos que arrasan en TikTok y redes sociales</p>
      </div>

      <!-- Filtros -->
      <FiltrosBar />

      <!-- Grid de productos -->
      <div v-if="store.productosFiltrados.length > 0">
        <div class="products-grid">
          <ProductCard
            v-for="(prod, i) in store.productosFiltrados"
            :key="prod.id"
            :producto="prod"
            :style="{ animationDelay: `${(i % 12) * 0.05}s` }"
            class="animate-fade-in-up"
          />
        </div>
      </div>

      <!-- Estado vacío -->
      <div v-else class="empty-state">
        <div class="empty-icon">🔍</div>
        <h3>No encontramos productos</h3>
        <p>Prueba con otros filtros o términos de búsqueda</p>
        <button class="btn btn-primary" @click="store.resetFiltros()">
          Ver todos los productos
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useProductosStore } from '@/stores/productos'
import FiltrosBar from '@/components/FiltrosBar.vue'
import ProductCard from '@/components/ProductCard.vue'

const store = useProductosStore()
</script>

<style scoped>
.catalogo-page {
  padding: var(--space-12) 0 var(--space-20);
}

.catalogo-header {
  margin-bottom: var(--space-10);
}

.empty-state {
  text-align: center;
  padding: var(--space-20) 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-4);
}

.empty-icon {
  font-size: 4rem;
}

.empty-state h3 {
  font-size: var(--font-size-2xl);
  font-weight: 700;
}

.empty-state p {
  color: var(--color-text-muted);
}
</style>
