<template>
  <div>
    <div class="page-head">
      <h1 class="page-title">📦 Productos <span class="count-badge">{{ productos.length }}</span></h1>
      <div class="head-actions">
        <input
          v-model="busqueda"
          type="text"
          placeholder="🔍 Buscar..."
          class="search-input"
        />
        <RouterLink to="/nuevo" class="btn btn-primary">+ Nuevo producto</RouterLink>
      </div>
    </div>

    <!-- Estado de carga -->
    <div v-if="cargando" class="estado-box">
      <span class="spinner">⏳</span> Cargando productos...
    </div>

    <div v-else-if="error" class="estado-box estado-box--error">
      ❌ Error: {{ error }}
    </div>

    <!-- Tabla de productos -->
    <div v-else class="tabla-wrapper">
      <table class="tabla">
        <thead>
          <tr>
            <th>ID</th>
            <th>Imagen</th>
            <th>Nombre</th>
            <th>Categoría</th>
            <th>Precio</th>
            <th>Score</th>
            <th>Badges</th>
            <th>Estado</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in productosFiltrados" :key="p.id" :class="{ 'fila-inactiva': !p.activo }">
            <td class="td-id">#{{ p.id }}</td>
            <td class="td-img">
              <img :src="p.imagen" :alt="p.nombre" class="thumb" @error="onImgError" />
            </td>
            <td class="td-nombre">
              <div class="nombre-text">{{ p.nombre }}</div>
              <div class="slug-text">{{ p.slug }}</div>
            </td>
            <td>
              <span class="cat-badge">{{ categoriaEmoji(p.categoria) }} {{ p.categoria }}</span>
            </td>
            <td class="td-precio">
              <div>{{ formatPrecio(p.precio) }}</div>
              <div v-if="p.precio_antes" class="precio-antes">{{ formatPrecio(p.precio_antes) }}</div>
            </td>
            <td class="td-score">
              <div class="score-chip" :style="scoreColor(p.viral_score)">
                🔥 {{ p.viral_score }}
              </div>
            </td>
            <td class="td-badges">
              <span v-for="b in (p.badges || [])" :key="b" class="badge-chip">{{ b }}</span>
            </td>
            <td>
              <button
                class="toggle-btn"
                :class="p.activo ? 'toggle-btn--on' : 'toggle-btn--off'"
                @click="toggleActivo(p)"
              >
                {{ p.activo ? '✅ Activo' : '⏸ Oculto' }}
              </button>
            </td>
            <td class="td-acciones">
              <RouterLink :to="`/editar/${p.id}`" class="btn btn-ghost btn-sm">✏️ Editar</RouterLink>
              <button class="btn btn-danger btn-sm" @click="confirmarBorrar(p)">🗑️</button>
            </td>
          </tr>
        </tbody>
      </table>

      <div v-if="productosFiltrados.length === 0" class="empty-state">
        No hay productos que coincidan con tu búsqueda.
      </div>
    </div>

    <!-- Modal confirmar borrar -->
    <div v-if="productoABorrar" class="modal-overlay" @click.self="productoABorrar = null">
      <div class="modal">
        <h3>¿Borrar producto?</h3>
        <p>Vas a eliminar <strong>{{ productoABorrar.nombre }}</strong>. Esta acción no se puede deshacer.</p>
        <div class="modal-actions">
          <button class="btn btn-secondary" @click="productoABorrar = null">Cancelar</button>
          <button class="btn btn-danger" @click="borrarProducto">Sí, borrar</button>
        </div>
      </div>
    </div>

    <!-- Toast -->
    <div v-if="toast.visible" class="toast" :class="toast.tipo === 'ok' ? 'toast--ok' : 'toast--error'">
      {{ toast.msg }}
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { supabase } from '../supabase'

const productos        = ref([])
const cargando         = ref(true)
const error            = ref(null)
const busqueda         = ref('')
const productoABorrar  = ref(null)
const toast            = ref({ visible: false, msg: '', tipo: 'ok' })

const categorias = {
  gadgets:  '⚡',
  belleza:  '✨',
  hogar:    '🏠',
  fitness:  '💪',
  cocina:   '🍳',
  mascotas: '🐾'
}

function categoriaEmoji(id) { return categorias[id] || '📦' }
function formatPrecio(p)    { return p != null ? p.toFixed(2) + ' €' : '' }
function onImgError(e)      { e.target.src = 'https://placehold.co/48x48/1a1a1a/555?text=?' }

function scoreColor(score) {
  const h = Math.round((score / 100) * 120)
  return { color: `hsl(${h}, 70%, 60%)` }
}

const productosFiltrados = computed(() => {
  const q = busqueda.value.toLowerCase().trim()
  if (!q) return productos.value
  return productos.value.filter(p =>
    p.nombre.toLowerCase().includes(q) ||
    p.categoria?.toLowerCase().includes(q) ||
    p.slug.toLowerCase().includes(q)
  )
})

async function cargar() {
  cargando.value = true
  error.value    = null
  const { data, error: err } = await supabase
    .from('productos')
    .select('*')
    .order('id', { ascending: false })

  if (err) { error.value = err.message }
  else      { productos.value = data }
  cargando.value = false
}

async function toggleActivo(p) {
  const { error: err } = await supabase
    .from('productos')
    .update({ activo: !p.activo })
    .eq('id', p.id)

  if (err) { mostrarToast('Error al actualizar: ' + err.message, 'error') }
  else {
    p.activo = !p.activo
    mostrarToast(p.activo ? 'Producto activado' : 'Producto ocultado', 'ok')
  }
}

function confirmarBorrar(p) { productoABorrar.value = p }

async function borrarProducto() {
  const p = productoABorrar.value
  const { error: err } = await supabase.from('productos').delete().eq('id', p.id)
  if (err) {
    mostrarToast('Error al borrar: ' + err.message, 'error')
  } else {
    productos.value = productos.value.filter(x => x.id !== p.id)
    mostrarToast('Producto eliminado', 'ok')
  }
  productoABorrar.value = null
}

function mostrarToast(msg, tipo = 'ok') {
  toast.value = { visible: true, msg, tipo }
  setTimeout(() => { toast.value.visible = false }, 3000)
}

onMounted(cargar)
</script>

<style scoped>
.page-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1.5rem;
  gap: 1rem;
  flex-wrap: wrap;
}

.count-badge {
  background: #2a2a2a;
  color: #aaa;
  font-size: 13px;
  padding: 2px 10px;
  border-radius: 20px;
  font-weight: 500;
  vertical-align: middle;
}

.head-actions {
  display: flex;
  align-items: center;
  gap: 10px;
}

.search-input {
  background: #1a1a1a;
  border: 1px solid #333;
  border-radius: 8px;
  color: #e0e0e0;
  padding: 7px 14px;
  font-size: 13px;
  outline: none;
  width: 220px;
  transition: border-color 0.15s;
}
.search-input:focus { border-color: #ff0050; }

.estado-box {
  background: #1a1a1a;
  border: 1px solid #2a2a2a;
  border-radius: 12px;
  padding: 3rem;
  text-align: center;
  color: #aaa;
  font-size: 15px;
}
.estado-box--error { color: #f87171; border-color: #3a1a1a; }

.tabla-wrapper {
  background: #1a1a1a;
  border: 1px solid #2a2a2a;
  border-radius: 12px;
  overflow: auto;
}

.tabla {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
}

.tabla thead th {
  background: #141414;
  color: #666;
  font-weight: 600;
  text-transform: uppercase;
  font-size: 11px;
  letter-spacing: 0.06em;
  padding: 12px 14px;
  text-align: left;
  border-bottom: 1px solid #2a2a2a;
  white-space: nowrap;
}

.tabla tbody tr {
  border-bottom: 1px solid #222;
  transition: background 0.1s;
}
.tabla tbody tr:last-child { border-bottom: none; }
.tabla tbody tr:hover { background: #202020; }
.fila-inactiva { opacity: 0.45; }

.tabla td { padding: 10px 14px; vertical-align: middle; }

.td-id    { color: #555; font-size: 12px; white-space: nowrap; }
.td-img   { width: 56px; }

.thumb {
  width: 48px;
  height: 48px;
  object-fit: cover;
  border-radius: 8px;
  background: #2a2a2a;
}

.td-nombre { max-width: 220px; }
.nombre-text { color: #e0e0e0; font-weight: 500; line-height: 1.3; }
.slug-text   { color: #555; font-size: 11px; margin-top: 2px; }

.cat-badge {
  background: #2a2a2a;
  padding: 3px 10px;
  border-radius: 20px;
  font-size: 12px;
  white-space: nowrap;
  color: #bbb;
}

.td-precio { white-space: nowrap; }
.precio-antes { color: #555; text-decoration: line-through; font-size: 12px; }

.td-score { white-space: nowrap; }
.score-chip { font-weight: 700; font-size: 13px; }

.td-badges { white-space: nowrap; }
.badge-chip {
  display: inline-block;
  background: #2a2a2a;
  color: #aaa;
  font-size: 11px;
  padding: 2px 8px;
  border-radius: 20px;
  margin-right: 4px;
}

.toggle-btn {
  border: none;
  border-radius: 20px;
  padding: 4px 12px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  white-space: nowrap;
  transition: all 0.15s;
}
.toggle-btn--on  { background: #1a3a1a; color: #4ade80; }
.toggle-btn--off { background: #2a2a2a; color: #666; }

.td-acciones { white-space: nowrap; }

.btn-sm {
  padding: 5px 10px;
  font-size: 12px;
  margin-right: 4px;
}

.empty-state {
  text-align: center;
  padding: 3rem;
  color: #555;
}

/* Modal */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 200;
}

.modal {
  background: #1a1a1a;
  border: 1px solid #333;
  border-radius: 16px;
  padding: 2rem;
  max-width: 420px;
  width: 90%;
}

.modal h3 { font-size: 18px; color: #fff; margin-bottom: 12px; }
.modal p   { color: #aaa; line-height: 1.5; margin-bottom: 1.5rem; }
.modal p strong { color: #fff; }

.modal-actions { display: flex; gap: 10px; justify-content: flex-end; }
</style>
