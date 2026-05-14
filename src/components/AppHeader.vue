<template>
  <header class="header" :class="{ 'header--scrolled': scrolled }">
    <div class="container">
      <div class="header__inner">
        <!-- Logo -->
        <RouterLink to="/" class="header__logo">
          <span class="logo-icon">🔥</span>
          <span class="logo-text">Tikto<span class="text-gradient">pia</span></span>
        </RouterLink>

        <!-- Nav desktop -->
        <nav class="header__nav" role="navigation" aria-label="Navegación principal">
          <RouterLink to="/" class="nav-link" :class="{ active: route.name === 'home' }">Inicio</RouterLink>
          <RouterLink to="/catalogo" class="nav-link" :class="{ active: route.name === 'catalogo' }">Catálogo</RouterLink>
          <div class="nav-dropdown">
            <button class="nav-link nav-link--dropdown" @click="toggleCategoriasMenu">
              Categorías <span class="dropdown-arrow" :class="{ open: showCategorias }">▾</span>
            </button>
            <div class="dropdown-menu" v-if="showCategorias" @mouseleave="showCategorias = false">
              <RouterLink
                v-for="cat in store.categorias"
                :key="cat.id"
                :to="`/categoria/${cat.slug}`"
                class="dropdown-item"
                @click="showCategorias = false"
              >
                <span class="dropdown-emoji">{{ cat.emoji }}</span>
                {{ cat.nombre }}
              </RouterLink>
            </div>
          </div>
        </nav>

        <!-- Búsqueda desktop -->
        <div class="header__search">
          <form @submit.prevent="buscar">
            <div class="search-box">
              <span class="search-icon">🔍</span>
              <input
                v-model="searchQuery"
                type="text"
                placeholder="Busca productos virales..."
                class="search-input"
                aria-label="Buscar productos"
              />
            </div>
          </form>
        </div>

        <!-- CTA -->
        <RouterLink to="/catalogo" class="btn btn-primary btn-sm header__cta">
          Ver Trending 🔥
        </RouterLink>

        <!-- Hamburger mobile -->
        <button
          class="header__hamburger"
          @click="toggleMobileMenu"
          :aria-expanded="showMobile"
          aria-label="Menú"
        >
          <span></span><span></span><span></span>
        </button>
      </div>
    </div>

    <!-- Mobile menu -->
    <Transition name="slide-down">
      <div v-if="showMobile" class="mobile-menu">
        <div class="container">
          <form @submit.prevent="buscarMobile" class="mobile-search">
            <div class="search-box">
              <span class="search-icon">🔍</span>
              <input v-model="searchQuery" type="text" placeholder="Buscar..." class="search-input" />
            </div>
          </form>
          <nav class="mobile-nav">
            <RouterLink to="/" class="mobile-link" @click="showMobile = false">🏠 Inicio</RouterLink>
            <RouterLink to="/catalogo" class="mobile-link" @click="showMobile = false">🛒 Catálogo</RouterLink>
            <div class="mobile-separator">Categorías</div>
            <RouterLink
              v-for="cat in store.categorias"
              :key="cat.id"
              :to="`/categoria/${cat.slug}`"
              class="mobile-link"
              @click="showMobile = false"
            >
              {{ cat.emoji }} {{ cat.nombre }}
            </RouterLink>
          </nav>
        </div>
      </div>
    </Transition>
  </header>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useProductosStore } from '@/stores/productos'

const store = useProductosStore()
const router = useRouter()
const route = useRoute()

const scrolled = ref(false)
const showMobile = ref(false)
const showCategorias = ref(false)
const searchQuery = ref('')

function handleScroll() {
  scrolled.value = window.scrollY > 20
}

onMounted(() => window.addEventListener('scroll', handleScroll))
onUnmounted(() => window.removeEventListener('scroll', handleScroll))

function toggleMobileMenu() {
  showMobile.value = !showMobile.value
}

function toggleCategoriasMenu() {
  showCategorias.value = !showCategorias.value
}

function buscar() {
  if (searchQuery.value.trim()) {
    store.setBusqueda(searchQuery.value)
    router.push('/catalogo')
    showMobile.value = false
  }
}

function buscarMobile() {
  buscar()
  showMobile.value = false
}
</script>

<style scoped>
.header {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 1000;
  height: var(--header-height);
  background: rgba(10, 10, 10, 0.7);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-bottom: 1px solid transparent;
  transition: all var(--transition-base);
}

.header--scrolled {
  background: rgba(10, 10, 10, 0.95);
  border-bottom-color: var(--color-border);
}

.header__inner {
  display: flex;
  align-items: center;
  gap: var(--space-6);
  height: var(--header-height);
}

/* Logo */
.header__logo {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  font-size: var(--font-size-xl);
  font-weight: 900;
  letter-spacing: -0.02em;
  flex-shrink: 0;
}

.logo-icon {
  font-size: 1.5rem;
  animation: float 3s ease-in-out infinite;
}

.logo-text {
  font-size: var(--font-size-xl);
}

/* Nav */
.header__nav {
  display: flex;
  align-items: center;
  gap: var(--space-1);
  flex-shrink: 0;
}

.nav-link {
  padding: var(--space-2) var(--space-3);
  border-radius: var(--radius-md);
  font-size: var(--font-size-sm);
  font-weight: 500;
  color: var(--color-text-muted);
  transition: all var(--transition-fast);
  background: none;
  border: none;
  cursor: pointer;
}

.nav-link:hover,
.nav-link.active {
  color: var(--color-text);
  background: var(--color-bg-elevated);
}

.nav-link--dropdown {
  display: flex;
  align-items: center;
  gap: var(--space-1);
}

.dropdown-arrow {
  font-size: 0.7rem;
  transition: transform var(--transition-fast);
}

.dropdown-arrow.open {
  transform: rotate(180deg);
}

.nav-dropdown {
  position: relative;
}

.dropdown-menu {
  position: absolute;
  top: calc(100% + 8px);
  left: 0;
  background: var(--color-bg-elevated);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: var(--space-2);
  min-width: 200px;
  box-shadow: var(--shadow-lg);
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.dropdown-item {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-3) var(--space-4);
  border-radius: var(--radius-md);
  font-size: var(--font-size-sm);
  color: var(--color-text-muted);
  transition: all var(--transition-fast);
}

.dropdown-item:hover {
  background: var(--color-bg-hover);
  color: var(--color-text);
}

.dropdown-emoji {
  font-size: 1.1rem;
}

/* Search */
.header__search {
  flex: 1;
  max-width: 320px;
}

.search-box {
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

.search-icon {
  font-size: 0.9rem;
  opacity: 0.5;
}

.search-input {
  background: none;
  border: none;
  outline: none;
  color: var(--color-text);
  font-size: var(--font-size-sm);
  width: 100%;
}

.search-input::placeholder {
  color: var(--color-text-subtle);
}

/* CTA */
.header__cta {
  flex-shrink: 0;
}

/* Hamburger */
.header__hamburger {
  display: none;
  flex-direction: column;
  gap: 5px;
  padding: var(--space-2);
  margin-left: auto;
}

.header__hamburger span {
  display: block;
  width: 22px;
  height: 2px;
  background: var(--color-text);
  border-radius: 2px;
  transition: all var(--transition-base);
}

/* Mobile menu */
.mobile-menu {
  background: var(--color-bg-card);
  border-top: 1px solid var(--color-border);
  padding: var(--space-4) 0 var(--space-6);
}

.mobile-search {
  margin-bottom: var(--space-4);
}

.mobile-nav {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.mobile-link {
  display: block;
  padding: var(--space-3) var(--space-4);
  border-radius: var(--radius-md);
  font-size: var(--font-size-base);
  color: var(--color-text-muted);
  transition: all var(--transition-fast);
}

.mobile-link:hover {
  background: var(--color-bg-elevated);
  color: var(--color-text);
}

.mobile-separator {
  font-size: var(--font-size-xs);
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: var(--color-text-subtle);
  padding: var(--space-3) var(--space-4) var(--space-1);
  margin-top: var(--space-2);
}

/* Slide down transition */
.slide-down-enter-active,
.slide-down-leave-active {
  transition: all var(--transition-base);
  overflow: hidden;
}

.slide-down-enter-from,
.slide-down-leave-to {
  max-height: 0;
  opacity: 0;
}

.slide-down-enter-to,
.slide-down-leave-from {
  max-height: 500px;
  opacity: 1;
}

/* Responsive */
@media (max-width: 1024px) {
  .header__search {
    display: none;
  }
}

@media (max-width: 768px) {
  .header__nav,
  .header__cta,
  .header__search {
    display: none;
  }

  .header__hamburger {
    display: flex;
  }
}
</style>
