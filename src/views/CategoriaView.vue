<template>
  <div class="categoria-page" v-if="categoria">
    <div class="container">

      <!-- Hero categoría -->
      <div class="categoria-hero">
        <div class="categoria-hero__emoji">{{ categoria.emoji }}</div>
        <div class="categoria-hero__info">
          <nav class="breadcrumb" aria-label="Ruta">
            <RouterLink to="/" class="breadcrumb__item">Inicio</RouterLink>
            <span class="breadcrumb__sep">›</span>
            <RouterLink to="/catalogo" class="breadcrumb__item">Catálogo</RouterLink>
            <span class="breadcrumb__sep">›</span>
            <span class="breadcrumb__current">{{ categoria.nombre }}</span>
          </nav>
          <h1 class="categoria-hero__title">
            {{ categoria.nombre }}
            <span class="text-gradient">Viral</span>
          </h1>
          <p class="categoria-hero__desc">{{ categoria.descripcion }}</p>
          <div class="categoria-hero__count">
            {{ productosCategoria.length }} productos virales
          </div>
        </div>
      </div>

      <!-- Filtros unificados (misma barra que el catálogo) -->
      <FiltrosBar />

      <!-- Grid -->
      <div class="products-grid" v-if="store.productosFiltrados.length">
        <ProductCard
          v-for="(prod, i) in store.productosFiltrados"
          :key="prod.id"
          :producto="prod"
          :style="{ animationDelay: `${i * 0.07}s` }"
          class="animate-fade-in-up"
        />
      </div>

      <div v-else class="empty-state">
        <div class="empty-icon">{{ categoria.emoji }}</div>
        <h3>No hay productos con ese filtro</h3>
        <button class="btn btn-primary" @click="store.resetFiltros()">
          Ver todos
        </button>
      </div>

      <!-- Otras categorías -->
      <section class="otras-categorias">
        <h2 class="section-title">Explorar otras <span class="text-gradient">categorías</span></h2>
        <div class="otras-grid">
          <RouterLink
            v-for="cat in otrasCategories"
            :key="cat.id"
            :to="`/categoria/${cat.slug}`"
            class="otra-cat"
          >
            <span class="otra-cat__emoji">{{ cat.emoji }}</span>
            <span class="otra-cat__name">{{ cat.nombre }}</span>
          </RouterLink>
        </div>
      </section>

    </div>
  </div>

  <div v-else class="not-found-cat">
    <div class="container">
      <div class="empty-state">
        <div class="empty-icon">😕</div>
        <h2>Categoría no encontrada</h2>
        <RouterLink to="/" class="btn btn-primary">Ir al inicio</RouterLink>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, watch, onUnmounted } from 'vue'
import { useRoute } from 'vue-router'
import { useProductosStore } from '@/stores/productos'
import FiltrosBar from '@/components/FiltrosBar.vue'
import ProductCard from '@/components/ProductCard.vue'

const route = useRoute()
const store = useProductosStore()

const categoria = computed(() => store.getCategoriaPorSlug(route.params.slug))
const productosCategoria = computed(() =>
  categoria.value ? store.getProductosPorCategoria(categoria.value.id) : []
)
const otrasCategories = computed(() =>
  store.categorias.filter(c => c.id !== categoria.value?.id)
)

// Al entrar a una categoría, preseleccionamos su filtro automáticamente
watch(categoria, (cat) => {
  if (cat) store.setFiltroCategoria(cat.id)
}, { immediate: true })

// Al salir limpiamos para no dejar el filtro activo en otras páginas
onUnmounted(() => {
  store.resetFiltros()
})
</script>

<style scoped>
.categoria-page { padding: var(--space-8) 0 var(--space-20); }
.not-found-cat { padding: var(--space-20) 0; }

/* Hero */
.categoria-hero {
  display: flex;
  align-items: center;
  gap: var(--space-8);
  padding: var(--space-10) 0 var(--space-12);
  border-bottom: 1px solid var(--color-border);
  margin-bottom: var(--space-10);
}

.categoria-hero__emoji {
  font-size: 5rem;
  line-height: 1;
  flex-shrink: 0;
  animation: float 3s ease-in-out infinite;
}

.categoria-hero__info {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
}

.breadcrumb {
  display: flex;
  align-items: center;
  gap: var(--space-2);
}

.breadcrumb__item {
  font-size: var(--font-size-sm);
  color: var(--color-text-muted);
  transition: color var(--transition-fast);
}
.breadcrumb__item:hover { color: var(--color-text); }
.breadcrumb__sep { color: var(--color-text-subtle); font-size: var(--font-size-sm); }
.breadcrumb__current { font-size: var(--font-size-sm); color: var(--color-text); font-weight: 500; }

.categoria-hero__title {
  font-size: clamp(1.8rem, 4vw, 3rem);
  font-weight: 900;
  line-height: 1.1;
}

.categoria-hero__desc {
  font-size: var(--font-size-lg);
  color: var(--color-text-muted);
}

.categoria-hero__count {
  display: inline-flex;
  padding: var(--space-1) var(--space-3);
  background: rgba(255,0,80,0.1);
  border: 1px solid rgba(255,0,80,0.3);
  border-radius: var(--radius-full);
  font-size: var(--font-size-xs);
  color: var(--color-primary);
  font-weight: 700;
}

/* Otras */
.otras-categorias {
  margin-top: var(--space-20);
  padding-top: var(--space-12);
  border-top: 1px solid var(--color-border);
}
.otras-categorias .section-title { margin-bottom: var(--space-6); }

.otras-grid {
  display: flex;
  flex-wrap: wrap;
  gap: var(--space-3);
}

.otra-cat {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  padding: var(--space-3) var(--space-5);
  background: var(--color-bg-card);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-full);
  font-size: var(--font-size-sm);
  font-weight: 500;
  color: var(--color-text-muted);
  transition: all var(--transition-fast);
}

.otra-cat:hover {
  border-color: var(--color-primary);
  color: var(--color-primary);
}

.otra-cat__emoji { font-size: 1.2rem; }

/* Empty */
.empty-state {
  text-align: center;
  padding: var(--space-16) 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-4);
}

.empty-icon { font-size: 4rem; }
.empty-state h3 { font-size: var(--font-size-2xl); font-weight: 700; }

@media (max-width: 640px) {
  .categoria-hero {
    flex-direction: column;
    text-align: center;
    gap: var(--space-4);
  }
}
</style>
