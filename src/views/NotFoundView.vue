<template>
  <div class="not-found">
    <div class="container">
      <div class="not-found__inner">
        <div class="not-found__emoji animate-float">🔥</div>
        <h1 class="not-found__code text-gradient">404</h1>
        <h2 class="not-found__title">Esta página no existe... <br />¡pero los productos sí!</h2>
        <p class="not-found__subtitle">Parece que te has perdido. Vuelve al catálogo y descubre los productos más virales.</p>
        <div class="not-found__actions">
          <RouterLink to="/" class="btn btn-primary btn-lg">🏠 Ir al inicio</RouterLink>
          <RouterLink to="/catalogo" class="btn btn-secondary btn-lg">🔥 Ver trending</RouterLink>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.not-found {
  min-height: 80vh;
  display: flex;
  align-items: center;
  justify-content: center;
}

.not-found__inner {
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--space-4);
}

.not-found__emoji {
  font-size: 5rem;
}

.not-found__code {
  font-size: 8rem;
  font-weight: 900;
  line-height: 1;
}

.not-found__title {
  font-size: var(--font-size-3xl);
  font-weight: 800;
}

.not-found__subtitle {
  font-size: var(--font-size-lg);
  color: var(--color-text-muted);
  max-width: 400px;
}

.not-found__actions {
  display: flex;
  gap: var(--space-4);
  margin-top: var(--space-4);
  flex-wrap: wrap;
  justify-content: center;
}
</style>
