<template>
  <div class="filtros">

    <!-- Fila 1: Búsqueda + Ordenar -->
    <div class="filtros__top">
      <div class="search-box">
        <span class="search-icon">🔍</span>
        <input
          :value="store.busqueda"
          @input="store.setBusqueda($event.target.value)"
          type="text"
          placeholder="Buscar productos virales..."
          class="search-input"
        />
        <button v-if="store.busqueda" @click="store.setBusqueda('')" class="search-clear" aria-label="Limpiar">✕</button>
      </div>

      <div class="filtros__orden">
        <label class="orden-label" for="orden">Ordenar:</label>
        <select
          id="orden"
          :value="store.ordenPor"
          @change="store.setOrdenPor($event.target.value)"
          class="orden-select"
        >
          <option value="viral_score">🔥 Más viral</option>
          <option value="precio-asc">💰 Precio: menor a mayor</option>
          <option value="precio-desc">💰 Precio: mayor a menor</option>
          <option value="nombre">🔤 A-Z</option>
        </select>
      </div>
    </div>

    <!-- Fila 2: Categorías -->
    <div class="filtros__cats">
      <button
        class="filter-chip"
        :class="{ active: !store.filtroCategoria }"
        @click="seleccionarCategoria(null)"
      >
        🌟 Todos
        <span class="chip-count">{{ store.productosActivos.length }}</span>
      </button>
      <button
        v-for="cat in store.categorias"
        :key="cat.id"
        class="filter-chip"
        :class="{ active: store.filtroCategoria === cat.id }"
        @click="seleccionarCategoria(cat.id)"
      >
        {{ cat.emoji }} {{ cat.nombre }}
        <span class="chip-count">{{ store.productosPorCategoria[cat.id]?.length || 0 }}</span>
      </button>
    </div>

    <!-- Fila 3: Badges -->
    <div class="filtros__badges">
      <span class="badges-label">Filtrar:</span>
      <button
        v-for="badge in badges"
        :key="badge.id"
        class="badge-chip"
        :class="{ active: store.filtroBadge === badge.id }"
        @click="toggleBadge(badge.id)"
      >
        {{ badge.label }}
      </button>

      <!-- Reset inline -->
      <button
        v-if="hayFiltrosActivos"
        class="reset-chip"
        @click="store.resetFiltros()"
      >
        ✕ Limpiar
      </button>
    </div>

    <!-- Resultado count -->
    <div class="filtros__count" v-if="hayFiltrosActivos">
      <span>{{ store.productosFiltrados.length }} producto{{ store.productosFiltrados.length !== 1 ? 's' : '' }} encontrado{{ store.productosFiltrados.length !== 1 ? 's' : '' }}</span>
    </div>

  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useProductosStore } from '@/stores/productos'

const store = useProductosStore()

const badges = [
  { id: 'viral',  label: '🔥 Viral'  },
  { id: 'nuevo',  label: '✨ Nuevo'  },
  { id: 'oferta', label: '🏷️ Oferta' },
  { id: 'top',    label: '⭐ Top'    }
]

const hayFiltrosActivos = computed(() =>
  store.filtroCategoria || store.filtroBadge || store.busqueda.trim()
)

function seleccionarCategoria(cat) {
  store.setFiltroCategoria(cat)
  // Al cambiar categoría limpiamos el badge para evitar resultados vacíos confusos
  store.setFiltroBadge(null)
}

function toggleBadge(badge) {
  store.setFiltroBadge(store.filtroBadge === badge ? null : badge)
}
</script>

<style scoped>
.filtros {
  display: flex;
  flex-direction: column;
  gap: var(--space-3);
  margin-bottom: var(--space-8);
  padding: var(--space-5);
  background: var(--color-bg-card);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-xl);
}

/* Fila 1: búsqueda + orden */
.filtros__top {
  display: flex;
  gap: var(--space-4);
  align-items: center;
}

.search-box {
  flex: 1;
  display: flex;
  align-items: center;
  gap: var(--space-2);
  background: var(--color-bg-elevated);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-full);
  padding: var(--space-2) var(--space-4);
  transition: border-color var(--transition-fast);
}

.search-box:focus-within {
  border-color: var(--color-primary);
}

.search-icon { font-size: 0.9rem; opacity: 0.5; }

.search-input {
  background: none;
  border: none;
  outline: none;
  color: var(--color-text);
  font-size: var(--font-size-sm);
  width: 100%;
}

.search-input::placeholder { color: var(--color-text-subtle); }

.search-clear {
  color: var(--color-text-subtle);
  font-size: var(--font-size-sm);
  transition: color var(--transition-fast);
  cursor: pointer;
}
.search-clear:hover { color: var(--color-primary); }

.filtros__orden {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  flex-shrink: 0;
}

.orden-label {
  font-size: var(--font-size-sm);
  color: var(--color-text-muted);
  white-space: nowrap;
}

.orden-select {
  background: var(--color-bg-elevated);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text);
  padding: var(--space-2) var(--space-3);
  font-size: var(--font-size-sm);
  cursor: pointer;
  outline: none;
  transition: border-color var(--transition-fast);
}

.orden-select:focus { border-color: var(--color-primary); }

/* Separador entre filas */
.filtros__cats,
.filtros__badges {
  padding-top: var(--space-3);
  border-top: 1px solid var(--color-border);
}

/* Fila 2: categorías */
.filtros__cats {
  display: flex;
  gap: var(--space-2);
  flex-wrap: wrap;
  align-items: center;
}

.filter-chip {
  display: inline-flex;
  align-items: center;
  gap: var(--space-2);
  padding: var(--space-2) var(--space-4);
  border-radius: var(--radius-full);
  border: 1px solid var(--color-border);
  background: var(--color-bg-elevated);
  color: var(--color-text-muted);
  font-size: var(--font-size-sm);
  font-weight: 500;
  cursor: pointer;
  transition: all var(--transition-fast);
  white-space: nowrap;
}

.filter-chip:hover {
  border-color: var(--color-border-light);
  color: var(--color-text);
}

.filter-chip.active {
  background: var(--color-primary);
  border-color: var(--color-primary);
  color: white;
}

.chip-count {
  font-size: var(--font-size-xs);
  background: rgba(255,255,255,0.15);
  border-radius: var(--radius-full);
  padding: 1px 6px;
  font-weight: 700;
}

.filter-chip:not(.active) .chip-count {
  background: var(--color-bg-hover);
  color: var(--color-text-subtle);
}

/* Fila 3: badges */
.filtros__badges {
  display: flex;
  gap: var(--space-2);
  flex-wrap: wrap;
  align-items: center;
}

.badges-label {
  font-size: var(--font-size-xs);
  color: var(--color-text-subtle);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  font-weight: 600;
  margin-right: var(--space-1);
}

.badge-chip {
  padding: 4px var(--space-3);
  border-radius: var(--radius-full);
  border: 1px solid var(--color-border);
  background: transparent;
  color: var(--color-text-muted);
  font-size: var(--font-size-xs);
  font-weight: 600;
  cursor: pointer;
  transition: all var(--transition-fast);
}

.badge-chip:hover {
  border-color: var(--color-border-light);
  color: var(--color-text);
}

.badge-chip.active {
  background: rgba(255,0,80,0.12);
  border-color: var(--color-primary);
  color: var(--color-primary);
}

.reset-chip {
  padding: 4px var(--space-3);
  border-radius: var(--radius-full);
  border: 1px dashed var(--color-border-light);
  background: transparent;
  color: var(--color-text-subtle);
  font-size: var(--font-size-xs);
  font-weight: 600;
  cursor: pointer;
  transition: all var(--transition-fast);
  margin-left: auto;
}

.reset-chip:hover {
  border-color: var(--color-primary);
  color: var(--color-primary);
}

/* Count resultado */
.filtros__count {
  font-size: var(--font-size-xs);
  color: var(--color-text-subtle);
  padding-top: var(--space-1);
  text-align: right;
}

/* Responsive */
@media (max-width: 640px) {
  .filtros__top {
    flex-direction: column;
    align-items: stretch;
  }

  .filtros__orden {
    justify-content: space-between;
  }

  .orden-select {
    flex: 1;
  }
}
</style>
