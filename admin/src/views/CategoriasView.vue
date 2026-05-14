<template>
  <div>
    <div class="page-head">
      <h1 class="page-title">🗂️ Categorías <span class="count-badge">{{ categorias.length }}</span></h1>
      <button class="btn btn-primary" @click="abrirFormNueva">+ Nueva categoría</button>
    </div>

    <div v-if="cargando" class="estado-box">⏳ Cargando...</div>
    <div v-else-if="error" class="estado-box estado-box--error">❌ {{ error }}</div>

    <div v-else class="tabla-wrapper">
      <table class="tabla">
        <thead>
          <tr>
            <th>Orden</th>
            <th>Emoji</th>
            <th>ID / Slug</th>
            <th>Nombre</th>
            <th>Descripción</th>
            <th>Productos</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="cat in categorias" :key="cat.id">
            <td class="td-orden">
              <div class="orden-btns">
                <button @click="moverArriba(cat)" title="Subir">↑</button>
                <span>{{ cat.orden }}</span>
                <button @click="moverAbajo(cat)" title="Bajar">↓</button>
              </div>
            </td>
            <td class="td-emoji">{{ cat.emoji || '📦' }}</td>
            <td class="td-id">
              <code>{{ cat.id }}</code>
            </td>
            <td class="td-nombre">{{ cat.nombre }}</td>
            <td class="td-desc">{{ cat.descripcion }}</td>
            <td class="td-count">
              <span class="count-badge">{{ conteoPorCategoria[cat.id] ?? '…' }}</span>
            </td>
            <td class="td-acciones">
              <button class="btn btn-ghost btn-sm" @click="abrirFormEditar(cat)">✏️ Editar</button>
              <button class="btn btn-danger btn-sm" @click="confirmarBorrar(cat)">🗑️</button>
            </td>
          </tr>
        </tbody>
      </table>
      <div v-if="categorias.length === 0" class="empty-state">No hay categorías aún.</div>
    </div>

    <!-- Modal formulario -->
    <div v-if="modalAbierto" class="modal-overlay" @click.self="cerrarModal">
      <div class="modal modal-wide">
        <h3>{{ esEdicion ? 'Editar categoría' : 'Nueva categoría' }}</h3>

        <form @submit.prevent="guardarCategoria" class="modal-form">

          <!-- Nombre -->
          <div class="field">
            <label>Nombre *</label>
            <input v-model="form.nombre" required placeholder="Ej: Gadgets" @input="generarId" />
          </div>

          <!-- ID -->
          <div class="field">
            <label>ID / Slug * <span class="field-hint">(no se puede cambiar después)</span></label>
            <input
              v-model="form.id"
              required
              placeholder="gadgets"
              :disabled="esEdicion"
              :class="{ 'input-disabled': esEdicion }"
            />
            <span class="field-hint">Solo letras minúsculas y guiones.</span>
          </div>

          <!-- Emoji picker -->
          <div class="field">
            <label>
              Emoji
              <span v-if="form.emoji" class="emoji-seleccionado">{{ form.emoji }} seleccionado</span>
            </label>

            <!-- Buscador de emojis -->
            <input
              v-model="busquedaEmoji"
              class="emoji-search"
              placeholder="🔍 Buscar emoji..."
              autocomplete="off"
            />

            <!-- Grupos o resultados de búsqueda -->
            <div class="picker-wrapper">
              <template v-if="busquedaEmoji.trim()">
                <div class="emoji-grupo">
                  <div class="emoji-grid">
                    <button
                      v-for="e in emojisFiltrados"
                      :key="e.emoji"
                      type="button"
                      class="emoji-btn"
                      :class="{ selected: form.emoji === e.emoji }"
                      :title="e.nombre"
                      @click="form.emoji = e.emoji"
                    >{{ e.emoji }}</button>
                    <span v-if="emojisFiltrados.length === 0" class="sin-resultados">Sin resultados</span>
                  </div>
                </div>
              </template>

              <template v-else>
                <div v-for="grupo in gruposEmoji" :key="grupo.nombre" class="emoji-grupo">
                  <div class="grupo-titulo">{{ grupo.nombre }}</div>
                  <div class="emoji-grid">
                    <button
                      v-for="e in grupo.emojis"
                      :key="e.emoji"
                      type="button"
                      class="emoji-btn"
                      :class="{ selected: form.emoji === e.emoji }"
                      :title="e.nombre"
                      @click="form.emoji = e.emoji"
                    >{{ e.emoji }}</button>
                  </div>
                </div>
              </template>
            </div>
          </div>

          <!-- Descripción -->
          <div class="field">
            <label>Descripción</label>
            <input v-model="form.descripcion" placeholder="Los gadgets más locos que arrasan en TikTok" />
          </div>

          <!-- Orden -->
          <div class="field">
            <label>Orden</label>
            <input v-model.number="form.orden" type="number" min="0" placeholder="1" />
          </div>

          <div class="modal-actions">
            <button type="button" class="btn btn-secondary" @click="cerrarModal">Cancelar</button>
            <button type="submit" class="btn btn-primary" :disabled="guardando">
              {{ guardando ? 'Guardando...' : (esEdicion ? '💾 Guardar' : '➕ Crear') }}
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- Modal confirmar borrar -->
    <div v-if="categoriaABorrar" class="modal-overlay" @click.self="categoriaABorrar = null">
      <div class="modal">
        <h3>¿Borrar categoría?</h3>
        <p>Vas a eliminar <strong>{{ categoriaABorrar.emoji }} {{ categoriaABorrar.nombre }}</strong>.</p>
        <p class="aviso">⚠️ Los productos de esta categoría quedarán sin categoría asignada.</p>
        <div class="modal-actions">
          <button class="btn btn-secondary" @click="categoriaABorrar = null">Cancelar</button>
          <button class="btn btn-danger" @click="borrarCategoria">Sí, borrar</button>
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

const categorias         = ref([])
const conteoPorCategoria = ref({})
const cargando           = ref(true)
const error              = ref(null)

// ── Emoji picker ───────────────────────────────────────────────
const busquedaEmoji = ref('')

const gruposEmoji = [
  { nombre: '⭐ Populares', emojis: [
    {emoji:'⚡',nombre:'rayo'},{emoji:'✨',nombre:'destellos'},{emoji:'🔥',nombre:'fuego'},
    {emoji:'💥',nombre:'explosion'},{emoji:'🎯',nombre:'diana'},{emoji:'🚀',nombre:'cohete'},
    {emoji:'💎',nombre:'diamante'},{emoji:'👑',nombre:'corona'},{emoji:'🏆',nombre:'trofeo'},
    {emoji:'🌟',nombre:'estrella'},{emoji:'⭐',nombre:'estrella2'},{emoji:'🎁',nombre:'regalo'},
    {emoji:'🎉',nombre:'fiesta'},{emoji:'🎊',nombre:'confeti'},{emoji:'💯',nombre:'100'},
    {emoji:'❤️',nombre:'corazon'},{emoji:'🧡',nombre:'corazon naranja'},{emoji:'💛',nombre:'corazon amarillo'},
    {emoji:'💚',nombre:'corazon verde'},{emoji:'💙',nombre:'corazon azul'},{emoji:'💜',nombre:'corazon morado'},
  ]},
  { nombre: '🛍️ Compras & Productos', emojis: [
    {emoji:'🛍️',nombre:'bolsa compras'},{emoji:'🛒',nombre:'carrito'},{emoji:'💳',nombre:'tarjeta'},
    {emoji:'💰',nombre:'dinero'},{emoji:'💵',nombre:'billete'},{emoji:'🏷️',nombre:'etiqueta'},
    {emoji:'📦',nombre:'caja'},{emoji:'🎀',nombre:'lazo'},{emoji:'🧧',nombre:'sobre rojo'},
    {emoji:'🪙',nombre:'moneda'},{emoji:'💸',nombre:'dinero volando'},{emoji:'🤑',nombre:'cara dinero'},
  ]},
  { nombre: '📱 Tech & Gadgets', emojis: [
    {emoji:'📱',nombre:'movil'},{emoji:'💻',nombre:'portatil'},{emoji:'🖥️',nombre:'monitor'},
    {emoji:'⌨️',nombre:'teclado'},{emoji:'🖱️',nombre:'raton'},{emoji:'🎮',nombre:'mando juego'},
    {emoji:'🕹️',nombre:'joystick'},{emoji:'📷',nombre:'camara'},{emoji:'🎧',nombre:'auriculares'},
    {emoji:'🔌',nombre:'enchufe'},{emoji:'🔋',nombre:'bateria'},{emoji:'💡',nombre:'bombilla'},
    {emoji:'🔦',nombre:'linterna'},{emoji:'📡',nombre:'antena'},{emoji:'🤖',nombre:'robot'},
    {emoji:'⌚',nombre:'reloj'},{emoji:'📺',nombre:'television'},{emoji:'🎙️',nombre:'microfono'},
    {emoji:'🖨️',nombre:'impresora'},{emoji:'🖲️',nombre:'trackball'},{emoji:'💾',nombre:'disco'},
  ]},
  { nombre: '💄 Belleza & Cuidado', emojis: [
    {emoji:'💄',nombre:'pintalabios'},{emoji:'💅',nombre:'uñas'},{emoji:'🧴',nombre:'locion'},
    {emoji:'🧼',nombre:'jabon'},{emoji:'🪥',nombre:'cepillo dientes'},{emoji:'🧽',nombre:'esponja'},
    {emoji:'💆',nombre:'masaje cabeza'},{emoji:'🪮',nombre:'cepillo pelo'},{emoji:'🧖',nombre:'spa'},
    {emoji:'🌸',nombre:'flor rosa'},{emoji:'🌺',nombre:'hibisco'},{emoji:'🌹',nombre:'rosa'},
    {emoji:'🫧',nombre:'burbujas'},{emoji:'🪞',nombre:'espejo'},{emoji:'✂️',nombre:'tijeras'},
    {emoji:'👄',nombre:'labios'},{emoji:'👁️',nombre:'ojo'},{emoji:'🌿',nombre:'hierba'},
  ]},
  { nombre: '🏠 Hogar & Deco', emojis: [
    {emoji:'🏠',nombre:'casa'},{emoji:'🛋️',nombre:'sofa'},{emoji:'🛏️',nombre:'cama'},
    {emoji:'🚿',nombre:'ducha'},{emoji:'🪴',nombre:'planta'},{emoji:'🕯️',nombre:'vela'},
    {emoji:'🪑',nombre:'silla'},{emoji:'🧹',nombre:'escoba'},{emoji:'🧺',nombre:'cesto'},
    {emoji:'🪣',nombre:'cubo'},{emoji:'🫙',nombre:'tarro'},{emoji:'🧲',nombre:'iman'},
    {emoji:'🔑',nombre:'llave'},{emoji:'🪟',nombre:'ventana'},{emoji:'🚪',nombre:'puerta'},
    {emoji:'🖼️',nombre:'cuadro'},{emoji:'🪞',nombre:'espejo'},{emoji:'🛁',nombre:'bañera'},
    {emoji:'🧸',nombre:'osito'},{emoji:'🪆',nombre:'muneca'},{emoji:'🎨',nombre:'paleta'},
  ]},
  { nombre: '🍳 Cocina & Comida', emojis: [
    {emoji:'🍳',nombre:'fritura'},{emoji:'🥘',nombre:'cazuela'},{emoji:'🫕',nombre:'fondue'},
    {emoji:'🍽️',nombre:'plato'},{emoji:'🥗',nombre:'ensalada'},{emoji:'🍕',nombre:'pizza'},
    {emoji:'🍔',nombre:'hamburguesa'},{emoji:'🌮',nombre:'taco'},{emoji:'🍣',nombre:'sushi'},
    {emoji:'🧁',nombre:'cupcake'},{emoji:'🍰',nombre:'tarta'},{emoji:'☕',nombre:'cafe'},
    {emoji:'🫖',nombre:'tetera'},{emoji:'🥤',nombre:'vaso'},{emoji:'🍷',nombre:'vino'},
    {emoji:'🔪',nombre:'cuchillo'},{emoji:'🥄',nombre:'cuchara'},{emoji:'🫙',nombre:'tarro'},
    {emoji:'🧂',nombre:'sal'},{emoji:'🫒',nombre:'aceituna'},{emoji:'🧄',nombre:'ajo'},
  ]},
  { nombre: '💪 Fitness & Deporte', emojis: [
    {emoji:'💪',nombre:'musculo'},{emoji:'🏋️',nombre:'pesas'},{emoji:'🧘',nombre:'yoga'},
    {emoji:'🏃',nombre:'corriendo'},{emoji:'🚴',nombre:'bicicleta'},{emoji:'⚽',nombre:'futbol'},
    {emoji:'🏀',nombre:'baloncesto'},{emoji:'🎾',nombre:'tenis'},{emoji:'🏊',nombre:'natacion'},
    {emoji:'🥊',nombre:'boxeo'},{emoji:'🤸',nombre:'gimnasia'},{emoji:'🧗',nombre:'escalada'},
    {emoji:'🏄',nombre:'surf'},{emoji:'⛷️',nombre:'esqui'},{emoji:'🎿',nombre:'skis'},
    {emoji:'🏅',nombre:'medalla'},{emoji:'🥇',nombre:'medalla oro'},{emoji:'🎽',nombre:'camiseta deporte'},
    {emoji:'🦺',nombre:'chaleco'},{emoji:'👟',nombre:'zapatilla'},{emoji:'🩳',nombre:'shorts'},
  ]},
  { nombre: '🐾 Mascotas', emojis: [
    {emoji:'🐾',nombre:'huellas'},{emoji:'🐶',nombre:'perro'},{emoji:'🐱',nombre:'gato'},
    {emoji:'🐰',nombre:'conejo'},{emoji:'🐹',nombre:'hamster'},{emoji:'🦜',nombre:'loro'},
    {emoji:'🐠',nombre:'pez'},{emoji:'🐢',nombre:'tortuga'},{emoji:'🦎',nombre:'lagarto'},
    {emoji:'🐾',nombre:'patas'},{emoji:'🦴',nombre:'hueso'},{emoji:'🐟',nombre:'pez2'},
    {emoji:'🌾',nombre:'paja'},{emoji:'🪺',nombre:'nido'},{emoji:'🎾',nombre:'pelota'},
  ]},
  { nombre: '👗 Moda & Ropa', emojis: [
    {emoji:'👗',nombre:'vestido'},{emoji:'👔',nombre:'camisa'},{emoji:'👕',nombre:'camiseta'},
    {emoji:'👖',nombre:'pantalon'},{emoji:'🧥',nombre:'abrigo'},{emoji:'👚',nombre:'sudadera'},
    {emoji:'👒',nombre:'sombrero'},{emoji:'🎩',nombre:'chistera'},{emoji:'🧢',nombre:'gorra'},
    {emoji:'👠',nombre:'tacon'},{emoji:'👟',nombre:'zapatilla2'},{emoji:'👜',nombre:'bolso'},
    {emoji:'💍',nombre:'anillo'},{emoji:'📿',nombre:'collar'},{emoji:'⌚',nombre:'reloj2'},
    {emoji:'🕶️',nombre:'gafas sol'},{emoji:'👓',nombre:'gafas'},{emoji:'🧣',nombre:'bufanda'},
    {emoji:'🧤',nombre:'guantes'},{emoji:'🧦',nombre:'calcetines'},{emoji:'👙',nombre:'bikini'},
  ]},
  { nombre: '✈️ Viajes & Aventura', emojis: [
    {emoji:'✈️',nombre:'avion'},{emoji:'🧳',nombre:'maleta'},{emoji:'🗺️',nombre:'mapa'},
    {emoji:'🏖️',nombre:'playa'},{emoji:'⛰️',nombre:'montaña'},{emoji:'🏕️',nombre:'camping'},
    {emoji:'🚗',nombre:'coche'},{emoji:'🛵',nombre:'moto'},{emoji:'🚂',nombre:'tren'},
    {emoji:'🚢',nombre:'barco'},{emoji:'🌍',nombre:'mundo'},{emoji:'🧭',nombre:'brujula'},
    {emoji:'⛺',nombre:'tienda camping'},{emoji:'🪂',nombre:'paracaidas'},{emoji:'🤿',nombre:'buceo'},
  ]},
  { nombre: '📚 Educación & Libros', emojis: [
    {emoji:'📚',nombre:'libros'},{emoji:'📖',nombre:'libro abierto'},{emoji:'✏️',nombre:'lapiz'},
    {emoji:'🖊️',nombre:'boligrafo'},{emoji:'📝',nombre:'notas'},{emoji:'🎓',nombre:'graduacion'},
    {emoji:'🔬',nombre:'microscopio'},{emoji:'🔭',nombre:'telescopio'},{emoji:'🧪',nombre:'tubo ensayo'},
    {emoji:'💡',nombre:'idea'},{emoji:'🧠',nombre:'cerebro'},{emoji:'📐',nombre:'escuadra'},
  ]},
  { nombre: '🎵 Música & Arte', emojis: [
    {emoji:'🎵',nombre:'nota musical'},{emoji:'🎶',nombre:'notas'},{emoji:'🎸',nombre:'guitarra'},
    {emoji:'🎹',nombre:'piano'},{emoji:'🥁',nombre:'bateria'},{emoji:'🎷',nombre:'saxofon'},
    {emoji:'🎺',nombre:'trompeta'},{emoji:'🎻',nombre:'violin'},{emoji:'🎤',nombre:'microfono'},
    {emoji:'🎧',nombre:'auriculares2'},{emoji:'🎼',nombre:'partitura'},{emoji:'🎭',nombre:'teatro'},
    {emoji:'🎨',nombre:'arte'},{emoji:'🖌️',nombre:'pincel'},{emoji:'📸',nombre:'foto'},
  ]},
  { nombre: '🌱 Naturaleza & Eco', emojis: [
    {emoji:'🌱',nombre:'brote'},{emoji:'🌿',nombre:'hoja'},{emoji:'🍃',nombre:'hojas'},
    {emoji:'🌲',nombre:'arbol'},{emoji:'🌴',nombre:'palmera'},{emoji:'🌵',nombre:'cactus'},
    {emoji:'🌸',nombre:'flor2'},{emoji:'🌻',nombre:'girasol'},{emoji:'🍀',nombre:'trebol'},
    {emoji:'♻️',nombre:'reciclaje'},{emoji:'🌍',nombre:'tierra'},{emoji:'☀️',nombre:'sol'},
    {emoji:'🌊',nombre:'ola'},{emoji:'❄️',nombre:'nieve'},{emoji:'🌈',nombre:'arcoiris'},
  ]},
  { nombre: '😀 Caras & Gestos', emojis: [
    {emoji:'😍',nombre:'enamorado'},{emoji:'🤩',nombre:'estrellado'},{emoji:'😎',nombre:'guay'},
    {emoji:'🥳',nombre:'celebrando'},{emoji:'😂',nombre:'riendo'},{emoji:'🤣',nombre:'carcajada'},
    {emoji:'🥰',nombre:'adorable'},{emoji:'😊',nombre:'sonriente'},{emoji:'🤪',nombre:'loco'},
    {emoji:'👍',nombre:'ok'},{emoji:'👏',nombre:'aplausos'},{emoji:'🙌',nombre:'manos arriba'},
    {emoji:'🤝',nombre:'apretón'},{emoji:'✌️',nombre:'victoria'},{emoji:'🤞',nombre:'dedos cruzados'},
  ]},
]

const todosLosEmojis = gruposEmoji.flatMap(g => g.emojis)

const emojisFiltrados = computed(() => {
  const q = busquedaEmoji.value.toLowerCase().trim()
  if (!q) return todosLosEmojis
  return todosLosEmojis.filter(e =>
    e.nombre.toLowerCase().includes(q) || e.emoji.includes(q)
  )
})
const guardando          = ref(false)
const modalAbierto       = ref(false)
const esEdicion          = ref(false)
const categoriaABorrar   = ref(null)
const toast              = ref({ visible: false, msg: '', tipo: 'ok' })

const form = ref({ id: '', slug: '', nombre: '', emoji: '', descripcion: '', orden: 0 })

// ── Carga ──────────────────────────────────────────────────────
async function cargar() {
  cargando.value = true
  const { data, error: err } = await supabase
    .from('categorias')
    .select('*')
    .order('orden', { ascending: true })

  if (err) { error.value = err.message }
  else {
    categorias.value = data
    await cargarConteos()
  }
  cargando.value = false
}

async function cargarConteos() {
  const { data } = await supabase
    .from('productos')
    .select('categoria')

  const conteos = {}
  if (data) {
    data.forEach(p => {
      conteos[p.categoria] = (conteos[p.categoria] || 0) + 1
    })
  }
  conteoPorCategoria.value = conteos
}

// ── Formulario ─────────────────────────────────────────────────
function abrirFormNueva() {
  esEdicion.value    = false
  busquedaEmoji.value = ''
  form.value         = { id: '', slug: '', nombre: '', emoji: '', descripcion: '', orden: categorias.value.length + 1 }
  modalAbierto.value = true
}

function abrirFormEditar(cat) {
  esEdicion.value    = true
  busquedaEmoji.value = ''
  form.value         = { ...cat }
  modalAbierto.value = true
}

function cerrarModal() { modalAbierto.value = false }

function generarId() {
  if (esEdicion.value) return
  form.value.id = form.value.nombre
    .toLowerCase()
    .normalize('NFD').replace(/[̀-ͯ]/g, '')
    .replace(/[^a-z0-9\s-]/g, '')
    .trim()
    .replace(/\s+/g, '-')
  form.value.slug = form.value.id
}

async function guardarCategoria() {
  guardando.value = true
  const payload = {
    nombre:      form.value.nombre,
    slug:        form.value.id,
    emoji:       form.value.emoji,
    descripcion: form.value.descripcion,
    orden:       form.value.orden ?? 0
  }

  let err
  if (esEdicion.value) {
    const res = await supabase.from('categorias').update(payload).eq('id', form.value.id)
    err = res.error
  } else {
    const res = await supabase.from('categorias').insert({ id: form.value.id, ...payload })
    err = res.error
  }

  guardando.value = false
  if (err) {
    mostrarToast('Error: ' + err.message, 'error')
  } else {
    mostrarToast(esEdicion.value ? 'Categoría actualizada' : 'Categoría creada', 'ok')
    cerrarModal()
    await cargar()
  }
}

// ── Borrar ─────────────────────────────────────────────────────
function confirmarBorrar(cat) { categoriaABorrar.value = cat }

async function borrarCategoria() {
  const cat = categoriaABorrar.value
  const { error: err } = await supabase.from('categorias').delete().eq('id', cat.id)
  if (err) {
    mostrarToast('Error al borrar: ' + err.message, 'error')
  } else {
    categorias.value = categorias.value.filter(c => c.id !== cat.id)
    mostrarToast('Categoría eliminada', 'ok')
  }
  categoriaABorrar.value = null
}

// ── Reordenar ──────────────────────────────────────────────────
async function moverArriba(cat) {
  const idx = categorias.value.findIndex(c => c.id === cat.id)
  if (idx === 0) return
  await intercambiarOrden(categorias.value[idx - 1], cat)
}

async function moverAbajo(cat) {
  const idx = categorias.value.findIndex(c => c.id === cat.id)
  if (idx === categorias.value.length - 1) return
  await intercambiarOrden(cat, categorias.value[idx + 1])
}

async function intercambiarOrden(a, b) {
  const orA = a.orden
  const orB = b.orden
  await supabase.from('categorias').update({ orden: orB }).eq('id', a.id)
  await supabase.from('categorias').update({ orden: orA }).eq('id', b.id)
  await cargar()
}

// ── Toast ──────────────────────────────────────────────────────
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
}

.count-badge {
  background: #2a2a2a;
  color: #aaa;
  font-size: 12px;
  padding: 2px 10px;
  border-radius: 20px;
  font-weight: 500;
}

.estado-box {
  background: #1a1a1a;
  border: 1px solid #2a2a2a;
  border-radius: 12px;
  padding: 3rem;
  text-align: center;
  color: #aaa;
}
.estado-box--error { color: #f87171; }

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

.td-orden { width: 80px; }
.orden-btns {
  display: flex;
  align-items: center;
  gap: 6px;
  color: #666;
  font-size: 13px;
}
.orden-btns button {
  background: #2a2a2a;
  border: none;
  color: #aaa;
  border-radius: 6px;
  width: 24px;
  height: 24px;
  cursor: pointer;
  font-size: 13px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.15s;
}
.orden-btns button:hover { background: #ff0050; color: #fff; }

.td-emoji { font-size: 24px; text-align: center; width: 50px; }
.td-id code {
  background: #2a2a2a;
  padding: 2px 8px;
  border-radius: 6px;
  font-size: 12px;
  color: #aaa;
}
.td-nombre { font-weight: 600; color: #fff; }
.td-desc { color: #666; font-size: 12px; max-width: 280px; }
.td-count { text-align: center; }
.td-acciones { white-space: nowrap; }

.btn-sm { padding: 5px 10px; font-size: 12px; margin-right: 4px; }

.empty-state { text-align: center; padding: 3rem; color: #555; }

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
  width: 480px;
  max-width: 95vw;
}

.modal h3 { font-size: 18px; color: #fff; margin-bottom: 1.25rem; }
.modal p   { color: #aaa; margin-bottom: 8px; line-height: 1.5; }
.modal p strong { color: #fff; }
.aviso { color: #fbbf24 !important; font-size: 13px; }

.modal-form { display: flex; flex-direction: column; gap: 1rem; }

.field { display: flex; flex-direction: column; gap: 6px; }
.field label {
  font-size: 12px;
  font-weight: 700;
  color: #888;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  display: flex;
  align-items: center;
  gap: 6px;
}
.field-hint { font-size: 11px; color: #555; font-weight: 400; text-transform: none; letter-spacing: 0; }

.field input {
  background: #141414;
  border: 1px solid #333;
  border-radius: 8px;
  color: #e0e0e0;
  padding: 8px 12px;
  font-size: 13px;
  outline: none;
  transition: border-color 0.15s;
}
.field input:focus { border-color: #ff0050; }
.input-disabled { opacity: 0.4; cursor: not-allowed; }

.field-row { display: flex; gap: 1rem; }
.field-row .field { flex: 1; }

.modal-actions { display: flex; justify-content: flex-end; gap: 10px; margin-top: 0.5rem; }
.btn:disabled { opacity: 0.5; cursor: not-allowed; }

/* Modal ancho para el picker */
.modal-wide { width: 580px; max-width: 96vw; }

/* Emoji seleccionado badge */
.emoji-seleccionado {
  font-size: 11px;
  background: rgba(255,0,80,0.15);
  color: #ff0050;
  border-radius: 20px;
  padding: 1px 8px;
  margin-left: 6px;
  font-weight: 600;
  text-transform: none;
  letter-spacing: 0;
}

/* Buscador de emojis */
.emoji-search {
  width: 100%;
  background: #141414;
  border: 1px solid #333;
  border-radius: 8px;
  color: #e0e0e0;
  padding: 8px 12px;
  font-size: 13px;
  outline: none;
  transition: border-color 0.15s;
  margin-bottom: 8px;
}
.emoji-search:focus { border-color: #ff0050; }

/* Contenedor scrolleable del picker */
.picker-wrapper {
  max-height: 260px;
  overflow-y: auto;
  border: 1px solid #2a2a2a;
  border-radius: 10px;
  padding: 8px;
  background: #111;
  scrollbar-width: thin;
  scrollbar-color: #333 transparent;
}

.emoji-grupo { margin-bottom: 10px; }
.emoji-grupo:last-child { margin-bottom: 0; }

.grupo-titulo {
  font-size: 11px;
  font-weight: 700;
  color: #555;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  margin-bottom: 6px;
  padding-left: 2px;
}

.emoji-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 3px;
}

.emoji-btn {
  width: 36px;
  height: 36px;
  font-size: 20px;
  border: 2px solid transparent;
  border-radius: 8px;
  background: transparent;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.1s;
  line-height: 1;
}

.emoji-btn:hover {
  background: #2a2a2a;
  transform: scale(1.2);
}

.emoji-btn.selected {
  background: rgba(255, 0, 80, 0.2);
  border-color: #ff0050;
  transform: scale(1.15);
}

.sin-resultados {
  color: #555;
  font-size: 13px;
  padding: 8px;
}
</style>
