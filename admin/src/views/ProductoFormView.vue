<template>
  <div>
    <div class="page-head">
      <RouterLink to="/" class="btn btn-ghost">← Volver</RouterLink>
      <h1 class="page-title">{{ esEdicion ? '✏️ Editar producto' : '➕ Nuevo producto' }}</h1>
    </div>

    <div v-if="cargando" class="estado-box">⏳ Cargando...</div>

    <form v-else @submit.prevent="guardar" class="form-grid">

      <!-- Columna izquierda -->
      <div class="form-col">

        <fieldset class="card">
          <legend>Información básica</legend>

          <div class="field">
            <label>Nombre *</label>
            <input v-model="f.nombre" @input="generarSlug" required placeholder="Ej: Lámpara LED Lunar 3D" />
          </div>

          <div class="field">
            <label>Slug (URL) *</label>
            <input v-model="f.slug" required placeholder="lampara-led-lunar-3d" />
            <span class="field-hint">Solo letras minúsculas, números y guiones</span>
          </div>

          <div class="field">
            <label>Categoría *</label>
            <select v-model="f.categoria" required>
              <option value="">— Selecciona —</option>
              <option v-for="cat in categorias" :key="cat.id" :value="cat.id">
                {{ cat.emoji }} {{ cat.nombre }}
              </option>
            </select>
          </div>

          <div class="field">
            <label>Descripción corta *</label>
            <textarea v-model="f.descripcion" rows="2" required placeholder="Descripción breve para la tarjeta del producto"></textarea>
          </div>

          <div class="field">
            <label>Descripción larga (HTML)</label>
            <textarea v-model="f.descripcion_larga" rows="6" placeholder="<p>HTML completo para la página de detalle...</p>"></textarea>
          </div>
        </fieldset>

        <fieldset class="card">
          <legend>Precio</legend>
          <div class="field-row">
            <div class="field">
              <label>Precio actual (€) *</label>
              <input v-model.number="f.precio" type="number" step="0.01" min="0" required placeholder="22.99" />
            </div>
            <div class="field">
              <label>Precio anterior (€)</label>
              <input v-model.number="f.precio_antes" type="number" step="0.01" min="0" placeholder="39.99 (opcional)" />
            </div>
          </div>
        </fieldset>

        <fieldset class="card">
          <legend>Tienda & Afiliado</legend>

          <div class="field">
            <label>Tienda *</label>
            <div class="tienda-selector">
              <button
                type="button"
                class="tienda-btn"
                :class="{ active: f.tienda === 'Amazon' }"
                @click="f.tienda = 'Amazon'"
              >
                🟠 Amazon
              </button>
              <button
                type="button"
                class="tienda-btn"
                :class="{ active: f.tienda === 'AliExpress' }"
                @click="f.tienda = 'AliExpress'"
              >
                🔴 AliExpress
              </button>
              <button
                type="button"
                class="tienda-btn"
                :class="{ active: f.tienda === 'Otra' }"
                @click="f.tienda = 'Otra'"
              >
                🌐 Otra
              </button>
            </div>
          </div>

          <div class="field" v-if="f.tienda === 'Amazon'">
            <label>URL afiliado Amazon *</label>
            <input v-model="f.afiliado" type="url" required placeholder="https://amzn.to/xxxxxxx" />
            <span class="field-hint">Usa tu link corto de Amazon Afiliados (amzn.to/...)</span>
          </div>

          <div v-if="f.tienda === 'AliExpress'">
            <div class="field">
              <label>URL afiliado AliExpress *</label>
              <input v-model="f.afiliado" type="url" required placeholder="https://s.click.aliexpress.com/..." />
              <span class="field-hint">Genera el link en el Portal de Afiliados de AliExpress</span>
            </div>
          </div>

          <div v-if="f.tienda === 'Otra'">
            <div class="field">
              <label>Nombre de la tienda</label>
              <input v-model="f.tienda_nombre" placeholder="Ej: Shein, Temu..." />
            </div>
            <div class="field">
              <label>URL del producto *</label>
              <input v-model="f.afiliado" type="url" required placeholder="https://..." />
            </div>
          </div>
        </fieldset>
      </div>

      <!-- Columna derecha -->
      <div class="form-col">

        <fieldset class="card">
          <legend>Imágenes</legend>
          <div class="field">
            <label>Imagen principal (URL) *</label>
            <input v-model="f.imagen" type="url" required placeholder="https://m.media-amazon.com/..." />
          </div>

          <!-- Preview imagen principal -->
          <div v-if="f.imagen" class="img-preview">
            <img :src="f.imagen" alt="preview" @error="onImgError" />
          </div>

          <div class="field">
            <label>Galería de imágenes (una URL por línea)</label>
            <textarea v-model="imagenesTexto" rows="4" placeholder="https://...&#10;https://...&#10;https://..."></textarea>
            <span class="field-hint">La imagen principal se incluye automáticamente</span>
          </div>
        </fieldset>

        <fieldset class="card">
          <legend>Viral & Badges</legend>

          <div class="field">
            <label>Viral Score: <strong>{{ f.viral_score }}</strong>/100</label>
            <input v-model.number="f.viral_score" type="range" min="1" max="100" class="range-input" />
          </div>

          <div class="field">
            <label>Likes en TikTok</label>
            <input v-model="f.likes" placeholder="52.3M" />
          </div>

          <div class="field">
            <label>URL video TikTok</label>
            <input v-model="f.tiktok_url" type="url" placeholder="https://tiktok.com/... (opcional)" />
          </div>

          <div class="field">
            <label>Badges</label>
            <div class="badges-grid">
              <label v-for="b in badgesOpciones" :key="b" class="badge-check">
                <input type="checkbox" :value="b" v-model="f.badges" />
                {{ b }}
              </label>
            </div>
          </div>
        </fieldset>

        <fieldset class="card">
          <legend>Tags & Opciones</legend>

          <div class="field">
            <label>Tags (separados por comas)</label>
            <input v-model="tagsTexto" placeholder="lámpara, led, decoración, regalo" />
          </div>

          <div class="field-row">
            <label class="toggle-label">
              <input type="checkbox" v-model="f.destacado" />
              <span>⭐ Destacado en Hero</span>
            </label>
            <label class="toggle-label">
              <input type="checkbox" v-model="f.activo" />
              <span>✅ Activo (visible)</span>
            </label>
          </div>
        </fieldset>

        <!-- Acciones -->
        <div class="form-actions">
          <RouterLink to="/" class="btn btn-secondary">Cancelar</RouterLink>
          <button type="submit" class="btn btn-primary" :disabled="guardando">
            {{ guardando ? 'Guardando...' : (esEdicion ? '💾 Guardar cambios' : '➕ Crear producto') }}
          </button>
        </div>
      </div>

    </form>

    <!-- Toast -->
    <div v-if="toast.visible" class="toast" :class="toast.tipo === 'ok' ? 'toast--ok' : 'toast--error'">
      {{ toast.msg }}
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { supabase } from '../supabase'

const route   = useRoute()
const router  = useRouter()

const esEdicion = computed(() => !!route.params.id)
const cargando  = ref(false)
const guardando = ref(false)
const toast     = ref({ visible: false, msg: '', tipo: 'ok' })

const categorias = ref([])
const badgesOpciones = ['viral', 'nuevo', 'oferta', 'top', 'agotado']

// Formulario
const f = ref({
  nombre:           '',
  slug:             '',
  categoria:        '',
  precio:           0,
  precio_antes:     null,
  imagen:           '',
  imagenes:         [],
  descripcion:      '',
  descripcion_larga:'',
  afiliado:         '',
  tienda:           'Amazon',
  viral_score:      75,
  badges:           [],
  tiktok_url:       null,
  likes:            '0',
  destacado:        false,
  activo:           true,
  tags:             []
})

// Campos auxiliares de texto
const imagenesTexto = computed({
  get: () => f.value.imagenes.filter(u => u !== f.value.imagen).join('\n'),
  set: val => {
    const extra = val.split('\n').map(s => s.trim()).filter(Boolean)
    f.value.imagenes = f.value.imagen ? [f.value.imagen, ...extra] : extra
  }
})

const tagsTexto = computed({
  get: () => f.value.tags.join(', '),
  set: val => { f.value.tags = val.split(',').map(s => s.trim()).filter(Boolean) }
})

// Generar slug automático desde el nombre
function generarSlug() {
  if (esEdicion.value) return
  f.value.slug = f.value.nombre
    .toLowerCase()
    .normalize('NFD').replace(/[̀-ͯ]/g, '')
    .replace(/[^a-z0-9\s-]/g, '')
    .trim()
    .replace(/\s+/g, '-')
}

function onImgError(e) {
  e.target.style.display = 'none'
}

async function cargarCategorias() {
  const { data } = await supabase.from('categorias').select('*').order('orden')
  categorias.value = data || []
}

async function cargarProducto(id) {
  cargando.value = true
  const { data, error } = await supabase.from('productos').select('*').eq('id', id).single()
  if (error) {
    mostrarToast('Error cargando producto', 'error')
  } else {
    // Rellenar formulario con los datos existentes
    Object.assign(f.value, data)
    f.value.precio_antes = data.precio_antes ?? null
    f.value.tiktok_url   = data.tiktok_url ?? null
  }
  cargando.value = false
}

async function guardar() {
  guardando.value = true

  // Asegurar que imagen principal esté en el array imagenes
  if (f.value.imagen && !f.value.imagenes.includes(f.value.imagen)) {
    f.value.imagenes = [f.value.imagen, ...f.value.imagenes]
  }

  // Limpiar nulls en campos numéricos
  const payload = {
    ...f.value,
    precio_antes:  f.value.precio_antes || null,
    tiktok_url:    f.value.tiktok_url   || null,
  }

  let err
  if (esEdicion.value) {
    const res = await supabase.from('productos').update(payload).eq('id', route.params.id)
    err = res.error
  } else {
    const res = await supabase.from('productos').insert(payload)
    err = res.error
  }

  guardando.value = false

  if (err) {
    mostrarToast('Error: ' + err.message, 'error')
  } else {
    mostrarToast(esEdicion.value ? '¡Producto actualizado!' : '¡Producto creado!', 'ok')
    setTimeout(() => router.push('/'), 1200)
  }
}

function mostrarToast(msg, tipo = 'ok') {
  toast.value = { visible: true, msg, tipo }
  setTimeout(() => { toast.value.visible = false }, 3500)
}

onMounted(async () => {
  await cargarCategorias()
  if (esEdicion.value) await cargarProducto(route.params.id)
})
</script>

<style scoped>
.page-head {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-bottom: 1.5rem;
}

.page-head .page-title { margin-bottom: 0; }

.estado-box {
  background: #1a1a1a;
  border: 1px solid #2a2a2a;
  border-radius: 12px;
  padding: 3rem;
  text-align: center;
  color: #aaa;
}

.form-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.5rem;
  align-items: start;
}

@media (max-width: 900px) {
  .form-grid { grid-template-columns: 1fr; }
}

.form-col { display: flex; flex-direction: column; gap: 1.5rem; }

.card {
  background: #1a1a1a;
  border: 1px solid #2a2a2a;
  border-radius: 12px;
  padding: 1.25rem 1.5rem;
}

.card legend {
  color: #888;
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  padding: 0 4px;
  margin-bottom: 4px;
}

.field {
  display: flex;
  flex-direction: column;
  gap: 6px;
  margin-top: 1rem;
}

.field:first-of-type { margin-top: 0.5rem; }

.field label {
  font-size: 12px;
  font-weight: 600;
  color: #888;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.field input,
.field select,
.field textarea {
  background: #141414;
  border: 1px solid #333;
  border-radius: 8px;
  color: #e0e0e0;
  padding: 8px 12px;
  font-size: 13px;
  outline: none;
  transition: border-color 0.15s;
  width: 100%;
  resize: vertical;
}

.field input:focus,
.field select:focus,
.field textarea:focus { border-color: #ff0050; }

.field select { cursor: pointer; }

.field-hint {
  font-size: 11px;
  color: #555;
}

.field-row {
  display: flex;
  gap: 1rem;
  margin-top: 1rem;
}

.field-row .field { flex: 1; margin-top: 0; }

.img-preview {
  margin-top: 8px;
  border-radius: 8px;
  overflow: hidden;
  max-height: 160px;
  background: #141414;
}

.img-preview img {
  width: 100%;
  height: 160px;
  object-fit: contain;
}

.range-input {
  accent-color: #ff0050;
  width: 100%;
  background: none !important;
  border: none !important;
  padding: 4px 0 !important;
}

.badges-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 4px;
}

.badge-check {
  display: flex;
  align-items: center;
  gap: 6px;
  background: #141414;
  border: 1px solid #333;
  border-radius: 20px;
  padding: 4px 12px;
  font-size: 12px;
  color: #aaa;
  cursor: pointer;
  transition: all 0.15s;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.badge-check:has(input:checked) {
  background: rgba(255,0,80,0.12);
  border-color: #ff0050;
  color: #ff0050;
}

.badge-check input { display: none; }

.toggle-label {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  font-size: 13px;
  color: #ccc;
  flex: 1;
}

.toggle-label input[type="checkbox"] {
  width: 16px;
  height: 16px;
  accent-color: #ff0050;
  cursor: pointer;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* Selector de tienda */
.tienda-selector {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.tienda-btn {
  flex: 1;
  padding: 10px 14px;
  border-radius: 10px;
  border: 1px solid #333;
  background: #141414;
  color: #aaa;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.15s;
  text-align: center;
}

.tienda-btn:hover { border-color: #555; color: #fff; }

.tienda-btn.active {
  border-color: #ff0050;
  background: rgba(255, 0, 80, 0.12);
  color: #ff0050;
}
</style>
