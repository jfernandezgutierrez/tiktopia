<template>
  <div class="admin-layout">
    <header class="admin-header">
      <div class="header-brand">
        <span class="brand-icon">⚡</span>
        <span class="brand-name">Tiktopia <strong>Admin</strong></span>
      </div>
      <nav class="header-nav">
        <RouterLink to="/" class="nav-link">📦 Productos</RouterLink>
        <RouterLink to="/categorias" class="nav-link">🗂️ Categorías</RouterLink>
        <RouterLink to="/estadisticas" class="nav-link">📊 Estadísticas</RouterLink>
        <RouterLink to="/nuevo" class="nav-link nav-link--cta">+ Nuevo producto</RouterLink>
      </nav>
    </header>

    <main class="admin-main">
      <RouterView />
    </main>
  </div>
</template>

<script setup>
</script>

<style>
/* ── Reset & base ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  background: #0f0f0f;
  color: #e0e0e0;
  min-height: 100vh;
  font-size: 14px;
}

button { cursor: pointer; font-family: inherit; }
input, select, textarea { font-family: inherit; }
a { text-decoration: none; color: inherit; }

/* ── Layout ── */
.admin-layout {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

.admin-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 2rem;
  height: 56px;
  background: #1a1a1a;
  border-bottom: 1px solid #2a2a2a;
  position: sticky;
  top: 0;
  z-index: 100;
}

.header-brand {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 16px;
  color: #fff;
}

.brand-icon { font-size: 20px; }

.header-nav {
  display: flex;
  align-items: center;
  gap: 12px;
}

.nav-link {
  padding: 6px 14px;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 500;
  color: #aaa;
  transition: all 0.15s;
}

.nav-link:hover,
.nav-link.router-link-active { background: #2a2a2a; color: #fff; }

.nav-link--cta {
  background: #ff0050;
  color: #fff !important;
  font-weight: 600;
}

.nav-link--cta:hover { background: #e0003f !important; }

.admin-main {
  flex: 1;
  padding: 2rem;
  max-width: 1200px;
  width: 100%;
  margin: 0 auto;
}

/* ── Shared components ── */
.page-title {
  font-size: 22px;
  font-weight: 700;
  color: #fff;
  margin-bottom: 1.5rem;
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 8px 16px;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
  border: none;
  transition: all 0.15s;
}

.btn-primary { background: #ff0050; color: #fff; }
.btn-primary:hover { background: #e0003f; }

.btn-secondary { background: #2a2a2a; color: #ccc; }
.btn-secondary:hover { background: #333; color: #fff; }

.btn-danger { background: #3a1a1a; color: #f87171; }
.btn-danger:hover { background: #4a2020; }

.btn-ghost { background: transparent; color: #aaa; border: 1px solid #333; }
.btn-ghost:hover { border-color: #555; color: #fff; }

/* Notificación toast */
.toast {
  position: fixed;
  bottom: 24px;
  right: 24px;
  padding: 12px 20px;
  border-radius: 10px;
  font-size: 13px;
  font-weight: 600;
  z-index: 9999;
  animation: slideIn 0.2s ease;
}
.toast--ok    { background: #1a3a1a; color: #4ade80; border: 1px solid #2d6a2d; }
.toast--error { background: #3a1a1a; color: #f87171; border: 1px solid #6a2d2d; }

@keyframes slideIn {
  from { transform: translateY(16px); opacity: 0; }
  to   { transform: translateY(0);    opacity: 1; }
}
</style>
