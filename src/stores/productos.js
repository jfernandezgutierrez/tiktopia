import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { supabase } from '../supabase'

// ============================================================
// STORE DE PRODUCTOS - TIKTOPIA
// ============================================================
// Los productos y categorias se cargan desde Supabase.
// Para añadir productos usa el panel admin local (tiktopia-admin).
// ============================================================

export const useProductosStore = defineStore('productos', () => {

  // -- ESTADO --------------------------------------------------
  const productos   = ref([])
  const categorias  = ref([])
  const cargando    = ref(false)
  const error       = ref(null)

  // -- FILTROS ACTIVOS -----------------------------------------
  const filtroCategoria = ref(null)
  const filtroBadge     = ref(null)
  const busqueda        = ref('')
  const ordenPor        = ref('viral_score') // viral_score | precio-asc | precio-desc | nombre

  // -- CARGA DE DATOS ------------------------------------------
  async function cargarCategorias() {
    const { data, error: err } = await supabase
      .from('categorias')
      .select('*')
      .order('orden', { ascending: true })

    if (err) {
      console.error('Error cargando categorias:', err)
      return
    }
    categorias.value = data
  }

  async function cargarProductos() {
    cargando.value = true
    error.value    = null

    const { data, error: err } = await supabase
      .from('productos')
      .select('*')
      .eq('activo', true)
      .order('viral_score', { ascending: false })

    if (err) {
      console.error('Error cargando productos:', err)
      error.value = err.message
      cargando.value = false
      return
    }

    // Normalizar campos para compatibilidad con el resto de la app
    // (Supabase usa snake_case, la app usaba camelCase)
    productos.value = data.map(normalizar)
    cargando.value  = false
  }

  async function inicializar() {
    await Promise.all([cargarCategorias(), cargarProductos()])
  }

  // -- NORMALIZAR snake_case → camelCase -----------------------
  function normalizar(p) {
    return {
      ...p,
      precioAntes:      p.precio_antes,
      descripcionLarga: p.descripcion_larga,
      viralScore:       p.viral_score,
      tiktokUrl:        p.tiktok_url,
    }
  }

  // -- GETTERS -------------------------------------------------
  const productosActivos = computed(() => productos.value)

  const productosDestacados = computed(() =>
    productos.value.filter(p => p.destacado)
  )

  const productosFiltrados = computed(() => {
    let lista = productos.value

    if (filtroCategoria.value) {
      lista = lista.filter(p => p.categoria === filtroCategoria.value)
    }

    if (filtroBadge.value) {
      lista = lista.filter(p => p.badges && p.badges.includes(filtroBadge.value))
    }

    if (busqueda.value.trim()) {
      const q = busqueda.value.toLowerCase()
      lista = lista.filter(p =>
        p.nombre.toLowerCase().includes(q) ||
        p.descripcion.toLowerCase().includes(q) ||
        (p.tags && p.tags.some(t => t.toLowerCase().includes(q)))
      )
    }

    return [...lista].sort((a, b) => {
      if (ordenPor.value === 'viral_score') return b.viral_score - a.viral_score
      if (ordenPor.value === 'precio-asc')  return a.precio - b.precio
      if (ordenPor.value === 'precio-desc') return b.precio - a.precio
      if (ordenPor.value === 'nombre')      return a.nombre.localeCompare(b.nombre)
      return 0
    })
  })

  const productosPorCategoria = computed(() => {
    const agrupados = {}
    categorias.value.forEach(cat => {
      agrupados[cat.id] = productos.value.filter(p => p.categoria === cat.id)
    })
    return agrupados
  })

  // -- ACCIONES ------------------------------------------------
  function getProductoPorSlug(slug) {
    return productos.value.find(p => p.slug === slug) || null
  }

  function getCategoriaPorSlug(slug) {
    return categorias.value.find(c => c.slug === slug) || null
  }

  function getProductosPorCategoria(categoriaId) {
    return productos.value.filter(p => p.categoria === categoriaId)
  }

  function setFiltroCategoria(cat) { filtroCategoria.value = cat }
  function setFiltroBadge(badge)   { filtroBadge.value = badge }
  function setBusqueda(texto)      { busqueda.value = texto }
  function setOrdenPor(orden)      { ordenPor.value = orden }

  function resetFiltros() {
    filtroCategoria.value = null
    filtroBadge.value     = null
    busqueda.value        = ''
    ordenPor.value        = 'viral_score'
  }

  return {
    productos,
    categorias,
    cargando,
    error,
    filtroCategoria,
    filtroBadge,
    busqueda,
    ordenPor,
    productosActivos,
    productosDestacados,
    productosFiltrados,
    productosPorCategoria,
    inicializar,
    cargarProductos,
    getProductoPorSlug,
    getCategoriaPorSlug,
    getProductosPorCategoria,
    setFiltroCategoria,
    setFiltroBadge,
    setBusqueda,
    setOrdenPor,
    resetFiltros
  }
})
