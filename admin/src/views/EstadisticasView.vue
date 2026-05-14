<template>
  <div>
    <div class="page-head">
      <h1 class="page-title">📊 Estadísticas de clics</h1>
      <div class="head-actions">
        <select v-model="periodo" class="select-periodo" @change="cargar">
          <option value="7">Últimos 7 días</option>
          <option value="30">Últimos 30 días</option>
          <option value="90">Últimos 90 días</option>
          <option value="0">Todo el tiempo</option>
        </select>
        <button class="btn btn-secondary" @click="cargar">🔄 Actualizar</button>
      </div>
    </div>

    <div v-if="cargando" class="estado-box">⏳ Cargando estadísticas...</div>
    <div v-else-if="error" class="estado-box estado-box--error">❌ {{ error }}</div>

    <template v-else>

      <!-- Tarjetas resumen -->
      <div class="kpi-grid">
        <div class="kpi-card">
          <div class="kpi-icon">👆</div>
          <div class="kpi-valor">{{ totalClics }}</div>
          <div class="kpi-label">Clics totales</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon">📦</div>
          <div class="kpi-valor">{{ productosConClics }}</div>
          <div class="kpi-label">Productos con clics</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon">🏆</div>
          <div class="kpi-valor">{{ topProducto?.nombre?.split(' ').slice(0, 2).join(' ') || '—' }}</div>
          <div class="kpi-label">Producto #1</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-icon">📅</div>
          <div class="kpi-valor">{{ clicsHoy }}</div>
          <div class="kpi-label">Clics hoy</div>
        </div>
      </div>

      <!-- Ranking de productos -->
      <div class="seccion">
        <h2 class="seccion-titulo">🏆 Ranking de productos</h2>
        <div class="tabla-wrapper">
          <table class="tabla">
            <thead>
              <tr>
                <th>#</th>
                <th>Producto</th>
                <th>Categoría</th>
                <th>Tienda</th>
                <th>Clics</th>
                <th>Barra</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(item, i) in rankingProductos" :key="item.producto_id">
                <td class="td-pos">
                  <span class="pos-badge" :class="posClass(i)">{{ i + 1 }}</span>
                </td>
                <td class="td-nombre">
                  <div class="nombre-text">{{ item.nombre }}</div>
                  <div class="slug-text">{{ item.slug }}</div>
                </td>
                <td>
                  <span class="cat-chip">{{ item.categoria }}</span>
                </td>
                <td>
                  <span class="tienda-chip" :class="tiendaClass(item.tienda)">{{ item.tienda }}</span>
                </td>
                <td class="td-clics">
                  <strong>{{ item.total }}</strong>
                </td>
                <td class="td-barra">
                  <div class="barra-bg">
                    <div
                      class="barra-fill"
                      :style="{ width: barraAncho(item.total) + '%' }"
                    ></div>
                  </div>
                </td>
              </tr>
              <tr v-if="rankingProductos.length === 0">
                <td colspan="6" class="empty-state">No hay clics registrados aún en este período.</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Clics por día -->
      <div class="seccion" v-if="clicksPorDia.length > 0">
        <h2 class="seccion-titulo">📅 Clics por día</h2>
        <div class="chart-wrapper">
          <div class="chart">
            <div
              v-for="dia in clicksPorDia"
              :key="dia.fecha"
              class="chart-col"
              :title="`${dia.fecha}: ${dia.total} clics`"
            >
              <div class="chart-bar-wrap">
                <div
                  class="chart-bar"
                  :style="{ height: alturaBar(dia.total) + '%' }"
                ></div>
              </div>
              <div class="chart-label">{{ diaCorto(dia.fecha) }}</div>
              <div class="chart-val">{{ dia.total }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- Desglose por tienda -->
      <div class="seccion" v-if="totalClics > 0">
        <h2 class="seccion-titulo">🏪 Por tienda</h2>
        <div class="tienda-grid">
          <div v-for="t in clicksPorTienda" :key="t.tienda" class="tienda-card">
            <div class="tienda-icon">{{ t.tienda === 'Amazon' ? '🟠' : t.tienda === 'AliExpress' ? '🔴' : '🌐' }}</div>
            <div class="tienda-nombre">{{ t.tienda }}</div>
            <div class="tienda-clics">{{ t.total }} clics</div>
            <div class="tienda-pct">{{ Math.round(t.total / totalClics * 100) }}%</div>
          </div>
        </div>
      </div>

    </template>

    <!-- Toast -->
    <div v-if="toast.visible" class="toast" :class="toast.tipo === 'ok' ? 'toast--ok' : 'toast--error'">
      {{ toast.msg }}
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { supabase } from '../supabase'

const cargando = ref(true)
const error    = ref(null)
const periodo  = ref(30)
const toast    = ref({ visible: false, msg: '', tipo: 'ok' })

const clicks        = ref([])
const productos     = ref([])
const clicksRaw     = ref([])

async function cargar() {
  cargando.value = true
  error.value    = null

  // Fecha límite según período
  let desde = null
  if (periodo.value > 0) {
    desde = new Date()
    desde.setDate(desde.getDate() - parseInt(periodo.value))
    desde = desde.toISOString()
  }

  // Cargar clicks
  let query = supabase.from('clicks').select('producto_id, tienda, created_at')
  if (desde) query = query.gte('created_at', desde)
  const { data: clicksData, error: err1 } = await query.order('created_at', { ascending: true })

  if (err1) { error.value = err1.message; cargando.value = false; return }
  clicksRaw.value = clicksData || []

  // Cargar productos para enriquecer los datos
  const { data: prodData, error: err2 } = await supabase
    .from('productos').select('id, nombre, slug, categoria, tienda')
  if (err2) { error.value = err2.message; cargando.value = false; return }
  productos.value = prodData || []

  cargando.value = false
}

// ── Métricas ───────────────────────────────────────────────────
const totalClics = computed(() => clicksRaw.value.length)

const clicsHoy = computed(() => {
  const hoy = new Date().toISOString().slice(0, 10)
  return clicksRaw.value.filter(c => c.created_at.slice(0, 10) === hoy).length
})

const rankingProductos = computed(() => {
  const conteo = {}
  clicksRaw.value.forEach(c => {
    conteo[c.producto_id] = (conteo[c.producto_id] || 0) + 1
  })

  return Object.entries(conteo)
    .map(([id, total]) => {
      const prod = productos.value.find(p => p.id === parseInt(id))
      return {
        producto_id: parseInt(id),
        nombre:      prod?.nombre   || `Producto #${id}`,
        slug:        prod?.slug     || '',
        categoria:   prod?.categoria || '—',
        tienda:      prod?.tienda   || '—',
        total
      }
    })
    .sort((a, b) => b.total - a.total)
})

const productosConClics = computed(() => rankingProductos.value.length)
const topProducto       = computed(() => rankingProductos.value[0] || null)

const maxClics = computed(() =>
  rankingProductos.value.length ? rankingProductos.value[0].total : 1
)

const clicksPorDia = computed(() => {
  const conteo = {}
  clicksRaw.value.forEach(c => {
    const fecha = c.created_at.slice(0, 10)
    conteo[fecha] = (conteo[fecha] || 0) + 1
  })
  return Object.entries(conteo)
    .map(([fecha, total]) => ({ fecha, total }))
    .sort((a, b) => a.fecha.localeCompare(b.fecha))
    .slice(-30) // max 30 días en el gráfico
})

const maxDia = computed(() =>
  clicksPorDia.value.length ? Math.max(...clicksPorDia.value.map(d => d.total)) : 1
)

const clicksPorTienda = computed(() => {
  const conteo = {}
  clicksRaw.value.forEach(c => {
    const t = c.tienda || 'Amazon'
    conteo[t] = (conteo[t] || 0) + 1
  })
  return Object.entries(conteo)
    .map(([tienda, total]) => ({ tienda, total }))
    .sort((a, b) => b.total - a.total)
})

// ── Helpers visuales ───────────────────────────────────────────
function barraAncho(total) {
  return Math.round((total / maxClics.value) * 100)
}

function alturaBar(total) {
  return Math.max(4, Math.round((total / maxDia.value) * 100))
}

function posClass(i) {
  if (i === 0) return 'pos-gold'
  if (i === 1) return 'pos-silver'
  if (i === 2) return 'pos-bronze'
  return ''
}

function tiendaClass(tienda) {
  if (tienda === 'Amazon')     return 'tienda-amazon'
  if (tienda === 'AliExpress') return 'tienda-ali'
  return ''
}

function diaCorto(fecha) {
  const d = new Date(fecha + 'T12:00:00')
  return d.toLocaleDateString('es-ES', { day: '2-digit', month: 'numeric' })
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

.head-actions { display: flex; align-items: center; gap: 10px; }

.select-periodo {
  background: #1a1a1a;
  border: 1px solid #333;
  border-radius: 8px;
  color: #e0e0e0;
  padding: 7px 14px;
  font-size: 13px;
  outline: none;
  cursor: pointer;
  transition: border-color 0.15s;
}
.select-periodo:focus { border-color: #ff0050; }

.estado-box {
  background: #1a1a1a;
  border: 1px solid #2a2a2a;
  border-radius: 12px;
  padding: 3rem;
  text-align: center;
  color: #aaa;
}
.estado-box--error { color: #f87171; }

/* KPIs */
.kpi-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 1rem;
  margin-bottom: 2rem;
}

@media (max-width: 800px) { .kpi-grid { grid-template-columns: repeat(2, 1fr); } }

.kpi-card {
  background: #1a1a1a;
  border: 1px solid #2a2a2a;
  border-radius: 12px;
  padding: 1.25rem;
  text-align: center;
  transition: border-color 0.15s;
}
.kpi-card:hover { border-color: #ff0050; }

.kpi-icon  { font-size: 28px; margin-bottom: 8px; }
.kpi-valor { font-size: 26px; font-weight: 800; color: #fff; line-height: 1.1; }
.kpi-label { font-size: 12px; color: #666; margin-top: 4px; }

/* Secciones */
.seccion { margin-bottom: 2.5rem; }
.seccion-titulo {
  font-size: 16px;
  font-weight: 700;
  color: #fff;
  margin-bottom: 1rem;
}

/* Tabla ranking */
.tabla-wrapper {
  background: #1a1a1a;
  border: 1px solid #2a2a2a;
  border-radius: 12px;
  overflow: auto;
}

.tabla { width: 100%; border-collapse: collapse; font-size: 13px; }
.tabla thead th {
  background: #141414;
  color: #666;
  font-weight: 700;
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  padding: 12px 14px;
  text-align: left;
  border-bottom: 1px solid #2a2a2a;
  white-space: nowrap;
}
.tabla tbody tr { border-bottom: 1px solid #222; transition: background 0.1s; }
.tabla tbody tr:last-child { border-bottom: none; }
.tabla tbody tr:hover { background: #202020; }
.tabla td { padding: 12px 14px; vertical-align: middle; }

.td-pos { width: 48px; text-align: center; }
.pos-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  font-size: 12px;
  font-weight: 800;
  background: #2a2a2a;
  color: #666;
}
.pos-gold   { background: #3a2e00; color: #fbbf24; }
.pos-silver { background: #1e2228; color: #94a3b8; }
.pos-bronze { background: #2a1a0e; color: #cd7c2f; }

.td-nombre { max-width: 220px; }
.nombre-text { color: #e0e0e0; font-weight: 600; }
.slug-text   { color: #555; font-size: 11px; margin-top: 2px; }

.cat-chip {
  background: #2a2a2a;
  color: #aaa;
  padding: 2px 10px;
  border-radius: 20px;
  font-size: 11px;
}

.tienda-chip {
  padding: 3px 10px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
  background: #2a2a2a;
  color: #aaa;
}
.tienda-amazon { background: #2a1e00; color: #fb923c; }
.tienda-ali    { background: #2a0a0a; color: #f87171; }

.td-clics { font-size: 16px; font-weight: 800; color: #ff0050; white-space: nowrap; }

.td-barra { width: 140px; }
.barra-bg   { background: #222; border-radius: 4px; height: 8px; overflow: hidden; }
.barra-fill { background: linear-gradient(90deg, #ff0050, #ff6b35); height: 100%; border-radius: 4px; transition: width 0.6s ease; }

.empty-state { text-align: center; padding: 2rem; color: #555; }

/* Gráfico de barras */
.chart-wrapper {
  background: #1a1a1a;
  border: 1px solid #2a2a2a;
  border-radius: 12px;
  padding: 1.5rem;
  overflow-x: auto;
}

.chart {
  display: flex;
  align-items: flex-end;
  gap: 6px;
  min-height: 140px;
  min-width: max-content;
}

.chart-col {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  min-width: 36px;
}

.chart-bar-wrap {
  height: 100px;
  display: flex;
  align-items: flex-end;
  width: 100%;
}

.chart-bar {
  width: 100%;
  background: linear-gradient(180deg, #ff0050, #ff6b35);
  border-radius: 4px 4px 0 0;
  min-height: 4px;
  transition: height 0.4s ease;
}

.chart-label { font-size: 10px; color: #555; white-space: nowrap; }
.chart-val   { font-size: 11px; color: #888; font-weight: 600; }

/* Tiendas */
.tienda-grid {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
}

.tienda-card {
  background: #1a1a1a;
  border: 1px solid #2a2a2a;
  border-radius: 12px;
  padding: 1.25rem 1.75rem;
  text-align: center;
  min-width: 140px;
  flex: 1;
}

.tienda-icon   { font-size: 28px; margin-bottom: 6px; }
.tienda-nombre { font-size: 13px; font-weight: 700; color: #ccc; margin-bottom: 4px; }
.tienda-clics  { font-size: 22px; font-weight: 800; color: #fff; }
.tienda-pct    { font-size: 12px; color: #666; margin-top: 2px; }
</style>
