<template>
  <footer class="footer">
    <div class="container">
      <div class="footer__grid">
        <!-- Branding -->
        <div class="footer__brand">
          <RouterLink to="/" class="footer__logo">
            <span>🔥</span>
            <span>Tikto<span class="text-gradient">pia</span></span>
          </RouterLink>
          <p class="footer__tagline">Los productos más virales de TikTok y redes sociales. Descúbrelos antes que nadie.</p>
          <div class="footer__social">
            <a href="https://www.tiktok.com/@tiktopia_store" target="_blank" rel="noopener" class="social-btn" aria-label="TikTok">
              <svg viewBox="0 0 24 24" fill="currentColor" width="18" height="18"><path d="M19.59 6.69a4.83 4.83 0 01-3.77-4.25V2h-3.45v13.67a2.89 2.89 0 01-2.88 2.5 2.89 2.89 0 01-2.89-2.89 2.89 2.89 0 012.89-2.89c.28 0 .54.04.79.1V9.01a6.27 6.27 0 00-.79-.05 6.34 6.34 0 00-6.34 6.34 6.34 6.34 0 006.34 6.34 6.34 6.34 0 006.33-6.34V8.67a8.21 8.21 0 004.79 1.53V6.75a4.85 4.85 0 01-1.02-.06z"/></svg>
            </a>
            <a href="https://instagram.com/tiktopia.es" target="_blank" rel="noopener" class="social-btn" aria-label="Instagram">
              <svg viewBox="0 0 24 24" fill="currentColor" width="18" height="18"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zM12 0C8.741 0 8.333.014 7.053.072 2.695.272.273 2.69.073 7.052.014 8.333 0 8.741 0 12c0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98C8.333 23.986 8.741 24 12 24c3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98C15.668.014 15.259 0 12 0zm0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zM12 16a4 4 0 110-8 4 4 0 010 8zm6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881z"/></svg>
            </a>
            <a href="https://www.youtube.com/@Tiktopia-es" target="_blank" rel="noopener" class="social-btn" aria-label="YouTube">
  <svg viewBox="0 0 24 24" fill="currentColor" width="18" height="18">
    <path d="M23.498 6.186a2.994 2.994 0 00-2.108-2.118C19.524 3.568 12 3.568 12 3.568s-7.524 0-9.39.5A2.994 2.994 0 00.502 6.186C0 8.066 0 12 0 12s0 3.934.502 5.814a2.994 2.994 0 002.108 2.118c1.866.5 9.39.5 9.39.5s7.524 0 9.39-.5a2.994 2.994 0 002.108-2.118C24 15.934 24 12 24 12s0-3.934-.502-5.814zM9.546 15.568V8.432L15.818 12l-6.272 3.568z"/>
  </svg>
</a>
          </div>
        </div>

        <!-- Categorías -->
        <div class="footer__col">
          <h4 class="footer__col-title">Categorías</h4>
          <ul class="footer__links">
            <li v-for="cat in store.categorias" :key="cat.id">
              <RouterLink :to="`/categoria/${cat.slug}`" class="footer__link">
                {{ cat.emoji }} {{ cat.nombre }}
              </RouterLink>
            </li>
          </ul>
        </div>

        <!-- Info -->
        <div class="footer__col">
          <h4 class="footer__col-title">Info</h4>
          <ul class="footer__links">
            <li><RouterLink to="/catalogo" class="footer__link">Todo el catálogo</RouterLink></li>
            <li><a href="mailto:hola@tiktopia.es" class="footer__link">Contacto</a></li>
          </ul>
        </div>
      </div>

      <!-- Disclaimer afiliados -->
      <div class="footer__disclaimer">
        <p>
          ⚠️ <strong>Aviso de afiliado:</strong> Tiktopia participa en el Programa de Afiliados de Amazon EU, un programa de publicidad para afiliados diseñado para ofrecer a sitios web un medio para obtener comisiones por publicidad, publicitando e incluyendo enlaces a Amazon.es. Como Afiliado de Amazon, obtenemos ingresos por las compras adscritas que cumplen los requisitos aplicables.
        </p>
      </div>

      <div class="footer__bottom">
        <p>© {{ year }} Tiktopia.es — Todos los derechos reservados</p>
        <p class="footer__domain">tiktopia.es</p>
      </div>
    </div>
  </footer>
</template>

<script setup>
import { computed } from 'vue'
import { useProductosStore } from '@/stores/productos'

const store = useProductosStore()
const year = computed(() => new Date().getFullYear())
</script>

<style scoped>
.footer {
  background: var(--color-bg-card);
  border-top: 1px solid var(--color-border);
  padding: var(--space-16) 0 var(--space-8);
  margin-top: var(--space-20);
}

.footer__grid {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr;
  gap: var(--space-12);
  margin-bottom: var(--space-10);
}

.footer__logo {
  display: flex;
  align-items: center;
  gap: var(--space-2);
  font-size: var(--font-size-xl);
  font-weight: 900;
  margin-bottom: var(--space-4);
}

.footer__tagline {
  font-size: var(--font-size-sm);
  color: var(--color-text-muted);
  line-height: 1.6;
  margin-bottom: var(--space-4);
  max-width: 280px;
}

.footer__social {
  display: flex;
  gap: var(--space-3);
}

.social-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 38px;
  height: 38px;
  background: var(--color-bg-elevated);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  color: var(--color-text-muted);
  transition: all var(--transition-base);
}

.social-btn:hover {
  border-color: var(--color-primary);
  color: var(--color-primary);
  background: rgba(255,0,80,0.1);
}

.footer__col-title {
  font-size: var(--font-size-sm);
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: var(--color-text-subtle);
  margin-bottom: var(--space-4);
}

.footer__links {
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
}

.footer__link {
  font-size: var(--font-size-sm);
  color: var(--color-text-muted);
  transition: color var(--transition-fast);
}

.footer__link:hover {
  color: var(--color-text);
}

.footer__disclaimer {
  background: var(--color-bg-elevated);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  padding: var(--space-4);
  margin-bottom: var(--space-6);
}

.footer__disclaimer p {
  font-size: var(--font-size-xs);
  color: var(--color-text-subtle);
  line-height: 1.6;
}

.footer__bottom {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-top: var(--space-6);
  border-top: 1px solid var(--color-border);
}

.footer__bottom p {
  font-size: var(--font-size-xs);
  color: var(--color-text-subtle);
}

.footer__domain {
  font-weight: 700;
  color: var(--color-primary) !important;
}

@media (max-width: 768px) {
  .footer__grid {
    grid-template-columns: 1fr 1fr;
    gap: var(--space-8);
  }

  .footer__brand {
    grid-column: 1 / -1;
  }

  .footer__bottom {
    flex-direction: column;
    gap: var(--space-2);
    text-align: center;
  }
}

@media (max-width: 480px) {
  .footer__grid {
    grid-template-columns: 1fr;
  }
}
</style>
